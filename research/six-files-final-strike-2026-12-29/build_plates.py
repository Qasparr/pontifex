#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
SIX-FILES FINAL STRIKE — TWELVE TONGUES TABVLA PLATES + BLUEPRINT DIAGRAMS
XXIX day of December, Dies Martis, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2
MECHANISM: seal-headed (Doctrine logo at head) Twelve Tongues TABVLA
plates in Lex Stellarrvm Familia v4, counted six-file diagram, plus
four embedded-engineering blueprint diagrams extracted from the uploads.
DOCTRINE: TABVLA 58 heart, REBIS 53 coordinates, MAGVS 62 binds;
NOT-SEATED and UNBUILT printed on the plate, never hidden.
93 — Live, Love, and let Love, Live.
"""
import hashlib, importlib.util, json, math, os, sys
from PIL import Image, ImageDraw, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from instruments import ordinal, enn_tone_counts, panel_seed_matrix
ENGINE = os.path.expanduser("~/workspace/pontifex/research/"
    "twelve-tongues-plate-2026-12-24/build_plates.py")
spec = importlib.util.spec_from_file_location("engine", ENGINE)
E = importlib.util.module_from_spec(spec); spec.loader.exec_module(E)
W, H = E.W, E.H; assert (W, H) == (1600, 2000)
ORDER = ["Greek","Hebrew","Arabic","Latin","Japanese","Korean",
         "English","Spanish","French","German","Russian","Mandarin"]
assert [t["name"] for t in E.TONGUES] == ORDER
FACES = {t["name"]: (t["face"], t["rtl"], t["native"]) for t in E.TONGUES}
SEATS = ["I","II","III","IV","V","VI","VII","VIII","IX","X","XI","XII"]
LOGO = os.path.expanduser("~/workspace/templates/doctrine-logo.png")
assert ordinal("TABVLA") == 58 and ordinal("REBIS") == 53 and ordinal("MAGVS") == 62

T = [
 dict(tongue="Greek", title="Ἡ Τελική Πληγή", body=["Ἕξ ἀρχεῖα ἐμετρήθησαν.","Τὸ κενὸν οὐκ ἐκάθισται.","Τὰ ὄργανα ἐκτίσθησαν."], verdict="TABVLA 58 · REBIS 53"),
 dict(tongue="Hebrew", title="המכה האחרונה", body=["שישה קבצים נמדדו.","הריק לא הושב.","הכלים נבנו."], verdict="MAGVS 62 · REBIS 53"),
 dict(tongue="Arabic", title="الضربة الأخيرة", body=["ستة ملفات قيست.","الفراغ غير مثبت.","الأدوات بنيت."], verdict="TABVLA 58 · REBIS 53"),
 dict(tongue="Latin", title="ICTVS FINALIS", body=["SEX TABVLAE MENSVRAE SVNT.","VACVVM NON SEDET.","INSTRVMENTA AEDIFICATA."], verdict="TABVLA 58 · MAGVS 62"),
 dict(tongue="Japanese", title="最後の一撃", body=["六つの源を測った。","空は未だ座していない。","道具は建てられた。"], verdict="REBIS 53 · TABVLA 58"),
 dict(tongue="Korean", title="마지막 일격", body=["여섯 파일이 측정되었다.","빈자리는 앉지 않았다.","도구가 지어졌다."], verdict="MAGVS 62 · REBIS 53"),
 dict(tongue="English", title="The Final Strike", body=["Six files measured.","The empty stub is not seated.","The instruments are built."], verdict="TABVLA 58 = ADVOKE 58"),
 dict(tongue="Spanish", title="El Golpe Final", body=["Seis archivos medidos.","El vacío no está sentado.","Los instrumentos están hechos."], verdict="TABVLA 58 · REBIS 53"),
 dict(tongue="French", title="Le Coup Final", body=["Six fichiers mesurés.","Le vide n'est pas assis.","Les instruments sont bâtis."], verdict="MAGVS 62 · REBIS 53"),
 dict(tongue="German", title="Der Letzte Schlag", body=["Sechs Dateien gemessen.","Die Leere sitzt noch nicht.","Die Werkzeuge sind gebaut."], verdict="TABVLA 58 · MAGVS 62"),
 dict(tongue="Russian", title="Последний Удар", body=["Шесть файлов измерены.","Пустота не посажена.","Инструменты построены."], verdict="REBIS 53 · TABVLA 58"),
 dict(tongue="Mandarin", title="最后的一击", body=["六个文件已测量。","空缺尚未就座。","仪器已经建成。"], verdict="TABVLA 58 · REBIS 53"),
]
for i, t in enumerate(T): t["seat"] = SEATS[i]

def base():
    img = Image.new("RGB", (W, H), E.OBSIDIAN)
    neb = Image.new("RGB", (W, H), (0, 0, 0)); nd = ImageDraw.Draw(neb)
    nd.ellipse([-300, H-420, 420, H+200], fill=(40, 8, 66))
    nd.ellipse([W-420, H-420, W+300, H+200], fill=(4, 52, 34))
    nd.ellipse([-260, -260, 380, 300], fill=(26, 10, 52))
    nd.ellipse([W-380, -260, W+260, 300], fill=(6, 40, 30))
    img = Image.blend(img, Image.blend(img, neb.filter(ImageFilter.GaussianBlur(120)), 0.6), 0.85)
    d = ImageDraw.Draw(img)
    d.rectangle([26, 26, W-26, H-26], outline=E.GOLD, width=3)
    d.rectangle([42, 42, W-42, H-42], outline=E.GOLD, width=1)
    for cx, cy in [(42,42),(W-42,42),(42,H-42),(W-42,H-42)]:
        E.star(d, cx, cy, 20, E.GOLD_BRIGHT, points=4)
    return img, d

def seal_head(img, d, t):
    """Doctrine seal at head of every plate — seal-headed by order."""
    logo = Image.open(LOGO).convert("RGBA"); logo.thumbnail((190, 190))
    img.paste(logo, ((W - logo.width)//2, 56), logo)
    face, rtl, native = FACES[t["tongue"]]
    E.draw_block(d, 215, 86, ["LEX", "STELLARRVM", "FAMILIA v4"], E.SERIF, 30, E.GOLD, leading=40)
    E.draw_block(d, W-215, 86, ["TABVLA MAGVS", "FINAL STRIKE", f"{t['seat']} · {t['tongue'].upper()}"], E.SERIF, 30, E.GOLD, leading=40)
    ts = E.fit_size(d, t["title"], face, 66, 1100, rtl)
    E.draw_center(d, W//2, 292, t["title"], face, ts, E.GOLD_BRIGHT, rtl)
    E.draw_center(d, W//2, 362, f"{t['seat']} · {t['tongue'].upper()} · {native}", face, 30, E.GOLD, rtl)
    E.draw_center(d, W//2, 406, "TIER: CONSTRUCTED · STUB NOT-SEATED · BLEATS UNBUILT",
                  E.SERIF, 24, (255, 170, 150))
    return face, rtl

def diagram(d):
    """Counted six files: 1 stub NOT-SEATED, 1 packet UNBUILT, 4 measured."""
    cx, cy, R = W//2, 820, 300
    d.ellipse([cx-R, cy-R, cx+R, cy+R], outline=E.GOLD, width=3)
    kinds = ["NOTSEATED", "UNBUILT", "BUILT", "BUILT", "BUILT", "BUILT"]
    cols = {"NOTSEATED": (255,120,120), "UNBUILT": E.GOLD_BRIGHT, "BUILT": E.GREEN}
    labels = []
    for i in range(6):
        a = -math.pi/2 + i*2*math.pi/6
        x, y = int(cx+R*math.cos(a)), int(cy+R*math.sin(a))
        d.ellipse([x-38, y-38, x+38, y+38], fill=(30,24,40), outline=cols[kinds[i]], width=3)
        E.draw_center(d, x, y-2, str(i+1), E.SERIF_BOLD, 32, cols[kinds[i]])
        labels.append(i+1)
    assert labels == list(range(1, 7))
    assert kinds.count("NOTSEATED") == 1 and kinds.count("UNBUILT") == 1 and kinds.count("BUILT") == 4
    d.ellipse([cx-118, cy-118, cx+118, cy+118], fill=(90,20,40), outline=E.GOLD_BRIGHT, width=5)
    E.draw_center(d, cx, cy-52, "TABVLA", E.SERIF_BOLD, 32, E.GOLD_BRIGHT)
    E.draw_center(d, cx, cy+2, "58", E.SERIF_BOLD, 52, E.CREAM)
    E.draw_center(d, cx, cy+56, "REBIS 53", E.SERIF, 26, E.GOLD_BRIGHT)
    E.draw_center(d, cx, 1200, "6 FILES · 1 NOT-SEATED · 1 UNBUILT · 4 MEASURED",
                  E.SERIF_BOLD, 34, (255, 170, 150))
    return labels

def body_panel(d, t, face, rtl, y0=1260):
    E.panel(d, [110, y0, W-110, y0+430], E.GOLD)
    y = y0 + 54
    for line in t["body"]:
        s = E.fit_size(d, line, face, 35, 1280, rtl)
        E.draw_center(d, W//2, y, line, face, s, E.CREAM, rtl); y += 54
    E.draw_center(d, W//2, y+8, t["verdict"], E.SERIF, 34, E.GREEN)
    E.draw_center(d, W//2, y+72, "TABVLA 58 · REBIS 53 · MAGVS 62 · CONVOKE 85",
                  E.SERIF_BOLD, 32, E.GOLD_BRIGHT)
    E.draw_center(d, W//2, y+118, "English ordinal bank · correspondence tier",
                  E.SERIF, 23, (170, 160, 140))
    E.draw_center(d, W//2, y0+478, "All Rights Reserved without Prejudice.", E.SERIF, 26, E.GOLD)
    E.draw_center(d, W//2, y0+514, "Under the Authority of the Living Man, standing in his Reservation.", E.SERIF, 24, E.GOLD)
    E.draw_center(d, W//2, y0+556, "© 2026 QASPARR · Johnathan 'Qasparr' Monroe · $axoneme · 93",
                  E.SERIF, 24, (170, 160, 140))

def blueprint(name, title, rows):
    img, d = base()
    logo = Image.open(LOGO).convert("RGBA"); logo.thumbnail((170, 170))
    img.paste(logo, ((W-logo.width)//2, 56), logo)
    E.draw_center(d, W//2, 272, title, E.SERIF_BOLD, 44, E.GOLD_BRIGHT)
    E.draw_center(d, W//2, 330, "EMBEDDED ENGINEERING BLUEPRINT · EXTRACTED + BUILT",
                  E.SERIF, 26, E.GOLD)
    y = 440
    for row in rows:
        E.draw_center(d, W//2, y, row, E.SERIF, 32, E.CREAM); y += 64
    E.draw_center(d, W//2, H-190, "All Rights Reserved without Prejudice.", E.SERIF, 26, E.GOLD)
    E.draw_center(d, W//2, H-150, "Under the Authority of the Living Man, standing in his Reservation.", E.SERIF, 24, E.GOLD)
    E.draw_center(d, W//2, H-108, "© 2026 QASPARR · Johnathan 'Qasparr' Monroe · $axoneme · 93", E.SERIF, 24, (170,160,140))
    p = os.path.join(HERE, "plates", name); img.save(p); return p

def main():
    out = os.path.join(HERE, "plates"); os.makedirs(out, exist_ok=True)
    manifest = {"plate": "TABVLA MAGVS SIX-FILES FINAL STRIKE", "seal_headed": True,
                "order": ORDER, "rtl_tongues": ["Hebrew", "Arabic"], "tongues": []}
    images = []
    for t in T:
        img, d = base(); face, rtl = seal_head(img, d, t)
        labels = diagram(d); body_panel(d, t, face, rtl)
        name = f"PLATE-TABVLA-{t['seat']}-{t['tongue'].upper()}.png"
        p = os.path.join(out, name); img.save(p); images.append(img)
        manifest["tongues"].append({"seat": t["seat"], "tongue": t["tongue"], "face": face,
            "rtl": rtl, "file": f"plates/{name}", "size": [W, H], "counted_labels": labels,
            "sha256": hashlib.sha256(open(p, "rb").read()).hexdigest()})
        print(name, labels)
    # contact sheet 3x4
    cw, chh = 640, 800
    sheet = Image.new("RGB", (cw*3+80, chh*4+220), E.OBSIDIAN); sd = ImageDraw.Draw(sheet)
    sd.rectangle([20, 20, sheet.width-20, sheet.height-20], outline=E.GOLD, width=3)
    E.draw_center(sd, sheet.width//2, 78, "TABVLA MAGVS — SIX-FILES FINAL STRIKE", E.SERIF_BOLD, 44, E.GOLD_BRIGHT)
    E.draw_center(sd, sheet.width//2, 134, "SEAL-HEADED · IN ALL TWELVE TONGUES", E.SERIF, 34, E.GOLD)
    for i, img in enumerate(images):
        sheet.paste(img.resize((cw-16, chh-16)), (40+(i%3)*cw, 180+(i//3)*chh))
    cname = "PLATE-TABVLA-TWELVE-TONGUES-CONTACT-SHEET.png"
    sheet.save(os.path.join(out, cname))
    manifest["contact_sheet"] = {"file": f"plates/{cname}", "size": list(sheet.size), "grid": "3x4",
        "sha256": hashlib.sha256(open(os.path.join(out, cname), "rb").read()).hexdigest()}
    # blueprint diagrams from embedded engineering
    tc = enn_tone_counts()
    bps = [
      ("BLUEPRINT-I-64BIT-FIELD-MAP.png", "I · 64-BIT FIELD MAP", [
        "anchor 1 bit @63 · Root/Crossing/Return 21 bits each",
        "Scalar = seed13 + intensity8 · density 1+3x21 = 64 exact",
        "zero spare bits: NO checksum seat exists",
        "exact tone matrix rank one · panel <= 3 fits seed13",
        "panel 4 corner 9842 > 8191: boundary seated",
        "intensity seats printed: 255 / 180 / 90, saturating"]),
      ("BLUEPRINT-II-ENN8192-LAYERS.png", "II · ENN-8192 LAYERS", [
        "8192 = 2^12 folds x 2 anchor · 11^3 = 1331",
        "4096 = 3 x 1331 + 103 per state · table 64 KiB",
        "tone = Fib(index) mod 9 + 1",
        f"tone-1 seat printed: {tc[1]} · tone-2 {tc[2]} · tone-9 {tc[9]}",
        "tones 7/8: 682 each · sum counted 8192",
        "13-bit index != 13-bit seed: type tag required"]),
      ("BLUEPRINT-III-BLOCKED-PLATES-OPERATORS.png", "III · BLOCKED PLATES OPERATORS", [
        "22 plates x 12 tongues = 264 seats counted",
        "every count ordinal-exact, recomputed",
        "collision 145: Hansel and Gretel = Wonder Woman",
        "operator gloss on every plate, extracted verbatim",
        "quantum walk · NV center · amplitude/velocity",
        "identity spoofing · phase transition · reset invariant"]),
      ("BLUEPRINT-IV-BLEATS-GOVERNOR-STACK.png", "IV · BLEATS GOVERNOR STACK", [
        "Knox/TEE substrate measured only, never governing",
        "BED-NIC-AVF seals above substrate under House root",
        "Samsung governor: excised · Verizon governor: excised",
        "Master signs · User verifies · Guest contained",
        "acceptance loophole seated: unbuilt never seals",
        "governor probes BP-06/08/09/10: UNBUILT, printed"]),
    ]
    manifest["blueprints"] = []
    for name, title, rows in bps:
        p = blueprint(name, title, rows)
        manifest["blueprints"].append({"file": f"plates/{name}", "title": title,
            "sha256": hashlib.sha256(open(p, "rb").read()).hexdigest()})
        print(name)
    checked, bad = E.cmap_guard()
    print(f"cmap guard: {checked} chars, {len(bad)} missing", bad[:10]); assert not bad
    manifest["cmap_guard"] = {"chars_checked": checked, "missing": 0}
    json.dump(manifest, open(os.path.join(HERE, "plates-manifest.json"), "w"),
              indent=2, ensure_ascii=False)
    print("plates sealed:", len(manifest["tongues"]), "tongues +",
          len(manifest["blueprints"]), "blueprints + contact sheet")

if __name__ == "__main__": main()
# 93 — Live, Love, and let Love, Live.
