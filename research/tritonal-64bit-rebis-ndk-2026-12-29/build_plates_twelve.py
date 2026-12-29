#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
TRITONAL 64-BIT — TWELVE TONGUES PLATES
XXIX day of December, Dies Martis, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2
MECHANISM: house policy 2026-12-24 — plates in all Twelve Tongues,
Lex Stellarrvm Familia v4 via the twelve-tongues engine (RAQM, RTL
Hebrew/Arabic, cmap guard missing=0). Counted diagram by code:
64 stations numbered 1-64 exact on the ring, twelve petals, founder TVRRIS VERITATIS seal byte-identical
asset at the heart. Labels asserted, no duplicates, or build fails.
Translations CONSTRUCTED, printed on the face.
DOCTRINE: PAVORE 77 = AXONEME 77; TRIFOLDED 93; QIMYRA 83. SM-S166V excluded.
93 — Live, Love, and let Love, Live.
"""
import hashlib, importlib.util, json, math, os, sys
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
TABVLA={"PAVORE":77,"AXONEME":77,"TRIFOLDED":93,"QIMYRA":83}
STATIONS=[(n,(n-1)//11+1,"","","") for n in range(1,65)]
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
CLUSTER_COLOURS = [(198,162,92),(120,200,150),(150,140,230),
                   (230,170,110),(110,190,220),(220,130,170)]
TABVLA_LINE = "PAVORE 77 = AXONEME · TRIFOLDED 93 · QIMYRA 83"
FORMULA = "64 stations · 8192 codons · 49,152 bit · 1 ms"
PATHS = "word · REBIS · NDK · Knox gate · register · lotus"

T = [
 dict(tongue="Greek", title="Ἡ λέξις τῶν ἑξήκοντα τεσσάρων", subtitle="Τριτονικὴ σφραγίς", body=["Ἐννέα διπλᾶ καὶ τὸ ζεῦγος στρέφεται.", "Ἑξήκοντα τέσσαρες σταθμοὶ ἀριθμοῦνται.", "Ἡ σφραγὶς μένει ἐν τῇ καρδίᾳ."], footer="Ἄνθος, ἀγκύρα, σφραγίς."),
 dict(tongue="Hebrew", title="המילה של שישים וארבע", subtitle="חותם טריטונלי", body=["תשעה זוגות והזוג מסתובבים.", "שישים וארבע תחנות נספרות.", "החותם נשאר בלב."], footer="פרח, עוגן, חותם."),
 dict(tongue="Arabic", title="كلمة الأربعة والستين", subtitle="ختم ثلاثي النغم", body=["تسعة أزواج والزوج يدور.", "تُعد أربع وستون محطة.", "يبقى الختم في القلب."], footer="زهرة، مرساة، ختم."),
 dict(tongue="Latin", title="VERBVVM LXIV", subtitle="SIGILLVM TRITONALE", body=["NOVEM DVPLICIA ET PAR VERTVNTVR.", "LXIV STATIONES NVMERANTVR.", "SIGILLVM IN CORDE MANET."], footer="FLOS · ANCHORA · SIGILLVM."),
 dict(tongue="Japanese", title="六十四の言葉", subtitle="三音の封印", body=["九つの二重体と対が回る。", "六十四の駅が数えられる。", "封印は心に残る。"], footer="花、碇、封印。"),
 dict(tongue="Korean", title="예순넷의 말", subtitle="삼음의 인봉", body=["아홉 쌍과 중심 쌍이 돈다.", "예순넷 정거장이 세어진다.", "인봉은 마음에 남는다."], footer="꽃, 닻, 인봉."),
 dict(tongue="English", title="The Sixty-Four Word", subtitle="Tritonal Seal", body=["Nine doublets and the pair turn.", "Sixty-four stations are counted.", "The seal stands at the heart."], footer="Flower, anchor, seal."),
 dict(tongue="Spanish", title="La palabra sesenta y cuatro", subtitle="Sello tritonal", body=["Nueve dobletes y el par giran.", "Sesenta y cuatro estaciones se cuentan.", "El sello permanece en el corazón."], footer="Flor, ancla, sello."),
 dict(tongue="French", title="Le mot soixante-quatre", subtitle="Sceau tritonal", body=["Neuf doublets et la paire tournent.", "Soixante-quatre stations sont comptées.", "Le sceau demeure au cœur."], footer="Fleur, ancre, sceau."),
 dict(tongue="German", title="Das Vierundsechzig-Wort", subtitle="Tritonales Siegel", body=["Neun Dubletten und das Paar drehen sich.", "Vierundsechzig Stationen werden gezählt.", "Das Siegel bleibt im Herzen."], footer="Blume, Anker, Siegel."),
 dict(tongue="Russian", title="Слово шестидесяти четырёх", subtitle="Тритональная печать", body=["Девять дублетов и пара вращаются.", "Шестьдесят четыре станции сосчитаны.", "Печать остаётся в сердце."], footer="Цветок, якорь, печать."),
 dict(tongue="Mandarin", title="六十四之言", subtitle="三音封印", body=["九个双联体与中心对转动。", "六十四站被数清。", "封印立于中心。"], footer="花、锚、封印。"),
]
assert [t["tongue"] for t in T] == EXPECTED_ORDER
for i, t in enumerate(T):
    t["seat"] = SEATS[i]
    t["verdict"] = "PAVORE 77 = AXONEME 77"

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

def head(d, t):
    face, rtl, native = FACES[t["tongue"]]
    E.draw_block(d, 215, 86, ["LEX","STELLARRVM","FAMILIA"], E.SERIF, 30, E.GOLD, leading=40)
    E.draw_block(d, W-215, 86, ["TRITONAL 64-BIT","TWELVE TONGUES",f"{t['seat']} · {t['tongue'].upper()}"], E.SERIF, 30, E.GOLD, leading=40)
    ts = E.fit_size(d, t["title"], face, 68, 960, rtl)
    E.draw_center(d, W//2, 200, t["title"], face, ts, E.GOLD_BRIGHT, rtl)
    d.line([300,258,620,258], fill=E.GOLD, width=2)
    d.line([980,258,1300,258], fill=E.GOLD, width=2)
    E.star(d, 286, 258, 10, E.GOLD, points=4); E.star(d, 1314, 258, 10, E.GOLD, points=4)
    ss = E.fit_size(d, t["subtitle"], face, 36, 1240, rtl)
    E.draw_center(d, W//2, 308, t["subtitle"], face, ss, E.CREAM, rtl)
    E.draw_center(d, W//2, 372, f"{t['seat']} · {t['tongue'].upper()} · {native}", face, 30, E.GOLD, rtl)
    E.draw_center(d, W//2, 420, "TIER: CONSTRUCTED", E.SERIF, 24, (170,160,140))
    return face, rtl

def diagram(d, img=None):
    """Counted: 64 numbered stations, 12 petals, seal heart."""
    cx, cy, R = W//2, 830, 352
    # twelve petals, drawn first so stations ride above them
    for i in range(12):
        a = -math.pi/2 + i*2*math.pi/12
        px, py = cx + 238*math.cos(a), cy + 238*math.sin(a)
        d.ellipse([px-92, py-92, px+92, py+92], outline=(90,120,90), width=2)
    d.ellipse([cx-R, cy-R, cx+R, cy+R], outline=E.GOLD, width=3)
    d.ellipse([cx-R+44, cy-R+44, cx+R-44, cy+R-44], outline=(110,95,60), width=1)
    labels = []
    for n, cluster, _name, _verdict, _why in STATIONS:
        a = -math.pi/2 + (n-1)*2*math.pi/64
        x, y = int(cx + R*math.cos(a)), int(cy + R*math.sin(a))
        colour = CLUSTER_COLOURS[cluster-1]
        d.ellipse([x-25, y-25, x+25, y+25], fill=(24,20,34), outline=colour, width=3)
        E.draw_center(d, x, y, str(n), E.SERIF_BOLD, 20, E.CREAM)
        labels.append(n)
        if n % 8 == 0:  # boundary spoke, eight counted
            d.line([cx + 150*math.cos(a), cy + 150*math.sin(a), x, y], fill=colour, width=2)
    assert labels == list(range(1, 65)), labels
    # HIS SEAL at the heart, byte-identical house asset, circular crop
    seal = Image.open(os.path.expanduser("~/workspace/templates/doctrine-logo.png")).convert("RGB")
    seal = seal.resize((230, 230))
    mask = Image.new("L", (230, 230), 0)
    ImageDraw.Draw(mask).ellipse([0, 0, 230, 230], fill=255)
    if img is not None:
        img.paste(seal, (cx-115, cy-115), mask)
    d.ellipse([cx-118, cy-118, cx+118, cy+118], outline=E.GOLD_BRIGHT, width=5)
    E.draw_center(d, cx, cy+148, "WORD 64 · SEAL 37", E.SERIF_BOLD, 26, E.GOLD_BRIGHT)
    E.draw_center(d, cx, 1252, FORMULA, E.SERIF_BOLD, 36, E.CREAM)
    E.draw_center(d, cx, 1298, PATHS, E.SERIF, 27, E.GOLD_BRIGHT)
    return labels

def body_panel(d, t, face, rtl, y0=1330):
    E.panel(d, [110, y0, W-110, y0+430], E.GOLD)
    y = y0 + 54
    for line in t["body"]:
        s = E.fit_size(d, line, face, 35, 1280, rtl)
        E.draw_center(d, W//2, y, line, face, s, E.CREAM, rtl); y += 54
    vs = E.fit_size(d, t["verdict"], face, 34, 1280, rtl)
    E.draw_center(d, W//2, y+8, t["verdict"], E.SERIF if rtl else face, vs, E.GREEN, False)
    E.draw_center(d, W//2, y+72, TABVLA_LINE, E.SERIF_BOLD, 30, E.GOLD_BRIGHT)
    E.draw_center(d, W//2, y+118, "English ordinal bank · correspondence tier · SM-S166V excluded", E.SERIF, 23, (170,160,140))
    fs = E.fit_size(d, t["footer"], face, 32, 1280, rtl)
    E.draw_center(d, W//2, y0+478, t["footer"], face, fs, E.GOLD_BRIGHT, rtl)
    E.draw_center(d, W//2, y0+528, "All Rights Reserved without Prejudice.", E.SERIF, 26, E.GOLD)
    E.draw_center(d, W//2, y0+564, "Under the Authority of the Living Man, standing in his Reservation.", E.SERIF, 24, E.GOLD)
    E.draw_center(d, W//2, y0+606, "© 2026 QASPARR · Johnathan 'Qasparr' Monroe · $axoneme · 93", E.SERIF, 24, (170,160,140))

def plate(t):
    img, d = base(); face, rtl = head(d, t); labels = diagram(d, img)
    d = ImageDraw.Draw(img); body_panel(d, t, face, rtl)
    return img, labels

def contact(images, path):
    cw, chh = 640, 800
    sheet = Image.new("RGB", (cw*3+80, chh*4+220), E.OBSIDIAN)
    sd = ImageDraw.Draw(sheet)
    sd.rectangle([20, 20, sheet.width-20, sheet.height-20], outline=E.GOLD, width=3)
    E.draw_center(sd, sheet.width//2, 78, "TRITONAL 64-BIT — REBIS · NDK · KNOX", E.SERIF_BOLD, 44, E.GOLD_BRIGHT)
    E.draw_center(sd, sheet.width//2, 134, "IN ALL TWELVE TONGUES · LEX STELLARRVM FAMILIA v4", E.SERIF, 34, E.GOLD)
    for i, img in enumerate(images):
        sheet.paste(img.resize((cw-16, chh-16)), (40+(i%3)*cw, 180+(i//3)*chh))
    sheet.save(path); return sheet.size

def main():
    out = os.path.join(HERE, "plates"); os.makedirs(out, exist_ok=True)
    manifest = {"policy": "Deep Dive plates in all Twelve Tongues (founder order 2026-12-24)",
      "plate": "TRITONAL 64-BIT — REBIS · NDK · KNOX",
      "verdict_line": "PAVORE 77 = AXONEME 77 = NOTHING, ANCHORAGES 91, JANVS 66",
      "formula": FORMULA, "paths": PATHS,
      "counted_diagram": "64 stations numbered 1-64 exact, twelve petals, founder TVRRIS VERITATIS seal at heart",
      "stations": 64,
      "tabvla": TABVLA, "bank": "English ordinal", "tier": "correspondence",
      "translation_tier": "CONSTRUCTED", "order": EXPECTED_ORDER,
      "rtl_tongues": ["Hebrew", "Arabic"],
      "device_boundary": "SM-S166V excluded chamber; Knox unspent; no handset access claimed",
      "seal_asset": "~/workspace/templates/doctrine-logo.png (byte-identical house asset)",
      "tongues": []}
    images = []
    for t in T:
        img, labels = plate(t); assert labels == list(range(1, 65))
        name = f"PLATE-TRITONAL64-{t['seat']}-{t['tongue'].upper()}.png"
        p = os.path.join(out, name); img.save(p); images.append(img)
        face, rtl, native = FACES[t["tongue"]]
        manifest["tongues"].append({"seat": t["seat"], "tongue": t["tongue"], "face": face,
          "rtl": rtl, "file": f"plates/{name}", "size": [W, H],
          "counted_labels": labels,
          "sha256": hashlib.sha256(open(p, "rb").read()).hexdigest()})
        print(name, "stations", labels[0], "-", labels[-1], len(labels))
    cname = "PLATE-TRITONAL64-TWELVE-TONGUES-CONTACT-SHEET.png"
    size = contact(images, os.path.join(out, cname))
    manifest["contact_sheet"] = {"file": f"plates/{cname}", "size": list(size), "grid": "3x4",
      "sha256": hashlib.sha256(open(os.path.join(out, cname), "rb").read()).hexdigest()}
    checked, bad = E.cmap_guard()
    print(f"cmap guard: {checked} chars, {len(bad)} missing", bad[:10]); assert not bad
    manifest["cmap_guard"] = {"chars_checked": checked, "missing": 0}
    json.dump(manifest, open(os.path.join(HERE, "SEAL-MANIFEST.json"), "w"), indent=2, ensure_ascii=False)
    print("sealed manifest written")

if __name__ == "__main__":
    main()
# 93 — Live, Love, and let Love, Live.
