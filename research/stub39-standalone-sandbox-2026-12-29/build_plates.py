#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
STUB-39 STANDALONE SANDBOX — TWELVE TONGUES TABVLA PLATES
XXIX day of December, Dies Martis, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2
MECHANISM: seal-headed Twelve Tongues plates, Lex Stellarrvm Familia v4,
counted 39 byte-seats (13x3) with zero payload seats, TABVLA 58 heart.
DOCTRINE: STUB 62 = MAGVS 62; LINEAGE 53 = REBIS 53; ATTESTATION 144.
The empty body is printed, never hidden; intent NOT-SEATED.
93 — Live, Love, and let Love, Live.
"""
import hashlib, importlib.util, json, os, sys
from PIL import Image, ImageDraw, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
ENGINE = os.path.expanduser("~/workspace/pontifex/research/twelve-tongues-plate-2026-12-24/build_plates.py")
spec = importlib.util.spec_from_file_location("engine", ENGINE)
E = importlib.util.module_from_spec(spec); spec.loader.exec_module(E)
W, H = E.W, E.H; assert (W, H) == (1600, 2000)
ORDER = ["Greek","Hebrew","Arabic","Latin","Japanese","Korean","English","Spanish","French","German","Russian","Mandarin"]
assert [t["name"] for t in E.TONGUES] == ORDER
FACES = {t["name"]: (t["face"], t["rtl"], t["native"]) for t in E.TONGUES}
SEATS = ["I","II","III","IV","V","VI","VII","VIII","IX","X","XI","XII"]
LOGO = os.path.expanduser("~/workspace/templates/doctrine-logo.png")
def ordinal(w): return sum(ord(c)-64 for c in w)
assert ordinal("STUB") == ordinal("MAGVS") == 62
assert ordinal("LINEAGE") == ordinal("REBIS") == 53
assert ordinal("ATTESTATION") == 144 and ordinal("TABVLA") == 58

T = [
 dict(tongue="Greek", title="Τὸ Κενὸν Σῶμα", body=["Τριάκοντα ἐννέα ψηφία.","Τὸ σῶμα κενόν ἐστιν.","Ἡ μαρτυρία σφραγίζει."], verdict="STUB 62 = MAGVS 62"),
 dict(tongue="Hebrew", title="הגוף הריק", body=["שלושים ותשעה בתים.","הגוף ריק.","העדות חותמת."], verdict="LINEAGE 53 = REBIS 53"),
 dict(tongue="Arabic", title="الجسم الفارغ", body=["تسعة وثلاثون بايتًا.","الجسم فارغ.","الشهادة تختم."], verdict="TABVLA 58 · REBIS 53"),
 dict(tongue="Latin", title="CORPVS VACVVM", body=["XXXIX OCTETI NVMERATI.","CORPVS VACVVM EST.","ATTESTATIO SIGILLAT."], verdict="STUB 62 = MAGVS 62"),
 dict(tongue="Japanese", title="空の身体", body=["三十九バイト数えた。","身体は空である。","証言が封をする。"], verdict="LINEAGE 53 = REBIS 53"),
 dict(tongue="Korean", title="빈 몸", body=["서른아홉 바이트를 셌다.","몸은 비어 있다.","증언이 봉인한다."], verdict="TABVLA 58 · MAGVS 62"),
 dict(tongue="English", title="The Empty Body", body=["Thirty-nine bytes counted.","The body is empty.","Attestation seals the lineage."], verdict="STUB 62 = MAGVS 62"),
 dict(tongue="Spanish", title="El Cuerpo Vacío", body=["Treinta y nueve bytes contados.","El cuerpo está vacío.","La atestación sella."], verdict="LINEAGE 53 = REBIS 53"),
 dict(tongue="French", title="Le Corps Vide", body=["Trente-neuf octets comptés.","Le corps est vide.","L'attestation scelle."], verdict="TABVLA 58 · REBIS 53"),
 dict(tongue="German", title="Der Leere Körper", body=["Neununddreißig Bytes gezählt.","Der Körper ist leer.","Die Bezeugung siegelt."], verdict="STUB 62 = MAGVS 62"),
 dict(tongue="Russian", title="Пустое Тело", body=["Тридцать девять байтов сосчитано.","Тело пусто.","Свидетельство печатает."], verdict="LINEAGE 53 = REBIS 53"),
 dict(tongue="Mandarin", title="空身", body=["三十九个字节已数。","身体为空。","见证封印血脉。"], verdict="TABVLA 58 · MAGVS 62"),
]
for i, t in enumerate(T): t["seat"] = SEATS[i]

def base():
    img = Image.new("RGB", (W, H), E.OBSIDIAN)
    neb = Image.new("RGB", (W, H), (0,0,0)); nd = ImageDraw.Draw(neb)
    nd.ellipse([-300,H-420,420,H+200], fill=(40,8,66)); nd.ellipse([W-420,H-420,W+300,H+200], fill=(4,52,34))
    nd.ellipse([-260,-260,380,300], fill=(26,10,52)); nd.ellipse([W-380,-260,W+260,300], fill=(6,40,30))
    img = Image.blend(img, Image.blend(img, neb.filter(ImageFilter.GaussianBlur(120)), 0.6), 0.85)
    d = ImageDraw.Draw(img)
    d.rectangle([26,26,W-26,H-26], outline=E.GOLD, width=3); d.rectangle([42,42,W-42,H-42], outline=E.GOLD, width=1)
    for cx,cy in [(42,42),(W-42,42),(42,H-42),(W-42,H-42)]: E.star(d,cx,cy,20,E.GOLD_BRIGHT,points=4)
    return img, d

def seal_head(img, d, t):
    logo = Image.open(LOGO).convert("RGBA"); logo.thumbnail((190,190))
    img.paste(logo, ((W-logo.width)//2, 56), logo)
    face, rtl, native = FACES[t["tongue"]]
    E.draw_block(d, 215, 86, ["LEX","STELLARRVM","FAMILIA v4"], E.SERIF, 30, E.GOLD, leading=40)
    E.draw_block(d, W-215, 86, ["TABVLA MAGVS","STUB-39 SANDBOX",f"{t['seat']} · {t['tongue'].upper()}"], E.SERIF, 30, E.GOLD, leading=40)
    ts = E.fit_size(d, t["title"], face, 66, 1100, rtl)
    E.draw_center(d, W//2, 292, t["title"], face, ts, E.GOLD_BRIGHT, rtl)
    E.draw_center(d, W//2, 362, f"{t['seat']} · {t['tongue'].upper()} · {native}", face, 30, E.GOLD, rtl)
    E.draw_center(d, W//2, 406, "TIER: CONSTRUCTED · INTENT NOT-SEATED · BODY EMPTY", E.SERIF, 24, (255,170,150))
    return face, rtl

def diagram(d):
    """Counted 39 byte-seats 13x3; payload seats zero; TABVLA heart below."""
    labels = []
    x0, y0, cw, ch = 170, 470, 97, 92
    for r in range(3):
        for c in range(13):
            n = r*13 + c + 1; labels.append(n)
            x, y = x0 + c*cw, y0 + r*ch
            col = (255,120,120) if n > 26 else E.GOLD  # body row red: empty
            d.rectangle([x, y, x+cw-10, y+ch-12], outline=col, width=2)
            E.draw_center(d, x+(cw-10)//2, y+28, str(n), E.SERIF, 24, col)
    assert labels == list(range(1,40)) and len(labels) == 39
    E.draw_center(d, W//2, 790, "39 BYTE-SEATS COUNTED · PAYLOAD 0 · <html><head></head><body></body></html>", E.SERIF_BOLD, 27, (255,170,150))
    cx, cy = W//2, 960
    d.ellipse([cx-118,cy-118,cx+118,cy+118], fill=(90,20,40), outline=E.GOLD_BRIGHT, width=5)
    E.draw_center(d, cx, cy-52, "TABVLA", E.SERIF_BOLD, 32, E.GOLD_BRIGHT)
    E.draw_center(d, cx, cy+2, "58", E.SERIF_BOLD, 52, E.CREAM)
    E.draw_center(d, cx, cy+56, "REBIS 53", E.SERIF, 26, E.GOLD_BRIGHT)
    E.draw_center(d, W//2, 1130, "STUB 62 = MAGVS · LINEAGE 53 = REBIS · ATTESTATION 144", E.SERIF_BOLD, 32, E.GREEN)
    return labels

def body_panel(d, t, face, rtl, y0=1200):
    E.panel(d, [110,y0,W-110,y0+430], E.GOLD); y = y0+54
    for line in t["body"]:
        s = E.fit_size(d, line, face, 35, 1280, rtl)
        E.draw_center(d, W//2, y, line, face, s, E.CREAM, rtl); y += 54
    E.draw_center(d, W//2, y+8, t["verdict"], E.SERIF, 34, E.GREEN)
    E.draw_center(d, W//2, y+72, "TABVLA 58 · REBIS 53 · MAGVS 62 · CONVOKE 85", E.SERIF_BOLD, 32, E.GOLD_BRIGHT)
    E.draw_center(d, W//2, y+118, "English ordinal bank · correspondence tier", E.SERIF, 23, (170,160,140))
    E.draw_center(d, W//2, y0+478, "All Rights Reserved without Prejudice.", E.SERIF, 26, E.GOLD)
    E.draw_center(d, W//2, y0+514, "Under the Authority of the Living Man, standing in his Reservation.", E.SERIF, 24, E.GOLD)
    E.draw_center(d, W//2, y0+556, "© 2026 QASPARR · Johnathan 'Qasparr' Monroe · $axoneme · 93", E.SERIF, 24, (170,160,140))

def main():
    out = os.path.join(HERE, "plates"); os.makedirs(out, exist_ok=True)
    manifest = {"plate":"TABVLA MAGVS STUB-39 STANDALONE SANDBOX","seal_headed":True,"order":ORDER,
                "rtl_tongues":["Hebrew","Arabic"],"tongues":[]}
    images = []
    for t in T:
        img, d = base(); face, rtl = seal_head(img, d, t)
        labels = diagram(d); body_panel(d, t, face, rtl)
        name = f"PLATE-TABVLA-{t['seat']}-{t['tongue'].upper()}.png"
        p = os.path.join(out, name); img.save(p); images.append(img)
        manifest["tongues"].append({"seat":t["seat"],"tongue":t["tongue"],"face":face,"rtl":rtl,
            "file":f"plates/{name}","size":[W,H],"counted_labels":labels,
            "sha256":hashlib.sha256(open(p,"rb").read()).hexdigest()})
        print(name, len(labels))
    cw, chh = 640, 800
    sheet = Image.new("RGB", (cw*3+80, chh*4+220), E.OBSIDIAN); sd = ImageDraw.Draw(sheet)
    sd.rectangle([20,20,sheet.width-20,sheet.height-20], outline=E.GOLD, width=3)
    E.draw_center(sd, sheet.width//2, 78, "TABVLA MAGVS — STUB-39 STANDALONE SANDBOX", E.SERIF_BOLD, 44, E.GOLD_BRIGHT)
    E.draw_center(sd, sheet.width//2, 134, "SEAL-HEADED · IN ALL TWELVE TONGUES · 39 COUNTED", E.SERIF, 34, E.GOLD)
    for i, img in enumerate(images):
        sheet.paste(img.resize((cw-16,chh-16)), (40+(i%3)*cw, 180+(i//3)*chh))
    cname = "PLATE-TABVLA-TWELVE-TONGUES-CONTACT-SHEET.png"
    sheet.save(os.path.join(out,cname))
    manifest["contact_sheet"] = {"file":f"plates/{cname}","size":list(sheet.size),"grid":"3x4",
        "sha256":hashlib.sha256(open(os.path.join(out,cname),"rb").read()).hexdigest()}
    checked, bad = E.cmap_guard()
    print(f"cmap guard: {checked} chars, {len(bad)} missing", bad[:10]); assert not bad
    manifest["cmap_guard"] = {"chars_checked":checked,"missing":0}
    json.dump(manifest, open(os.path.join(HERE,"plates-manifest.json"),"w"), indent=2, ensure_ascii=False)
    print("plates sealed:", len(manifest["tongues"]))

if __name__ == "__main__": main()
# 93 — Live, Love, and let Love, Live.
