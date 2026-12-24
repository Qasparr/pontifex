#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
UNCROWLEY: THE OCCULT? — TWELVE TONGUES PLATES
XXIV day of December, Dies Iovis, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2
MECHANISM: house policy 2026-12-24 — Deep Dive plates in all Twelve
Tongues, Lex Stellarrvm Familia v4 faces via the twelve-tongues
engine, RAQM shaping, RTL for Hebrew/Arabic, cmap guard on every
drawn run. Order asserted byte-for-byte: Greek, Hebrew, Arabic,
Latin, Japanese, Korean, English, Spanish, French, German,
Russian, Mandarin. Counted diagram drawn by code and asserted:
ring labels 1-12 + anchor 13. Translations tier CONSTRUCTED;
invariants UNCROWLEY 136, OCCULT 74, PEDIGREE 69, PROOF 70
(English ordinal bank) unchanged on every face.
DOCTRINE: Pedigree is not proof. Test the work. The scales draw
it: the PEDIGREE pan rides high and light, the WORK pan low and
heavy. A label proves nothing about the thing labelled.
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
EXPECTED_ORDER = ["Greek", "Hebrew", "Arabic", "Latin", "Japanese",
                  "Korean", "English", "Spanish", "French", "German",
                  "Russian", "Mandarin"]
assert [t["name"] for t in E.TONGUES] == EXPECTED_ORDER
FACES = {t["name"]: (t["face"], t["rtl"], t["native"]) for t in E.TONGUES}
# MECHANISM: RTL verified at the seat, not assumed — exactly the
# Hebrew and Arabic faces run right-to-left.
assert {n for n, (_, rtl, _) in FACES.items() if rtl} == {"Hebrew", "Arabic"}
DATA = json.load(open(os.path.join(HERE, "research",
                                   "SLICE-C-TRANSLATIONS.json")))
assert [t["tongue"] for t in DATA["tongues"]] == EXPECTED_ORDER
assert DATA["tier"] == "CONSTRUCTED"

def base():
    img = Image.new("RGB", (W, H), E.OBSIDIAN)
    neb = Image.new("RGB", (W, H), (0, 0, 0)); nd = ImageDraw.Draw(neb)
    nd.ellipse([-300, H-420, 420, H+200], fill=(40, 8, 66))
    nd.ellipse([W-420, H-420, W+300, H+200], fill=(4, 52, 34))
    nd.ellipse([-260, -260, 380, 300], fill=(26, 10, 52))
    nd.ellipse([W-380, -260, W+260, 300], fill=(6, 40, 30))
    img = Image.blend(img, Image.blend(
        img, neb.filter(ImageFilter.GaussianBlur(120)), 0.6), 0.85)
    d = ImageDraw.Draw(img)
    d.rectangle([26, 26, W-26, H-26], outline=E.GOLD, width=3)
    d.rectangle([42, 42, W-42, H-42], outline=E.GOLD, width=1)
    for cx, cy in [(42,42),(W-42,42),(42,H-42),(W-42,H-42)]:
        E.star(d, cx, cy, 20, E.GOLD_BRIGHT, points=4)
    return img, d

def head(d, t, plate_label):
    face, rtl, native = FACES[t["tongue"]]
    E.draw_block(d, 215, 86, ["LEX", "STELLARRVM", "FAMILIA"],
                 E.SERIF, 30, E.GOLD, leading=40)
    E.draw_block(d, W-215, 86, [plate_label, "TWELVE TONGUES",
                 f"{t['seat']} · {t['tongue'].upper()}"], E.SERIF, 30,
                 E.GOLD, leading=40)
    ts = E.fit_size(d, t["title"], face, 68, 1240, rtl)
    E.draw_center(d, W//2, 200, t["title"], face, ts, E.GOLD_BRIGHT, rtl)
    d.line([300, 258, 620, 258], fill=E.GOLD, width=2)
    d.line([980, 258, 1300, 258], fill=E.GOLD, width=2)
    E.star(d, 286, 258, 10, E.GOLD, points=4)
    E.star(d, 1314, 258, 10, E.GOLD, points=4)
    for i, line in enumerate(E.wrap(d, t["subtitle"], face, 34, 1180, rtl)):
        E.draw_center(d, W//2, 300 + i*48, line, face, 34, E.CREAM, rtl)
    E.draw_center(d, W//2, 408, f"{t['seat']} · {t['tongue'].upper()} · {native}",
                  face, 30, E.GOLD, rtl)
    return face, rtl

def body_panel(d, t, face, rtl, y0=1330):
    E.panel(d, [110, y0, W-110, y0+430], E.GOLD)
    y = y0 + 52
    for line in t["body"]:
        latin = sum(c.isascii() and c.isalpha() for c in line)
        lrtl = rtl and latin < 4
        s = E.fit_size(d, line, face, 34, 1280, lrtl)
        E.draw_center(d, W//2, y, line, face, s, E.CREAM, lrtl); y += 50
    fs = E.fit_size(d, t["footer"], face, 30, 1280, rtl)
    E.draw_center(d, W//2, y0+478, t["footer"], face, fs, E.GOLD_BRIGHT, rtl)
    E.draw_center(d, W//2, y0+528,
        "All Rights Reserved without Prejudice.", E.SERIF, 26, E.GOLD)
    E.draw_center(d, W//2, y0+564,
        "Under the Authority of the Living Man, standing in his Reservation.",
        E.SERIF, 24, E.GOLD)
    E.draw_center(d, W//2, y0+606,
        "Authorship attributed exclusively to Johnathan 'Qasparr' Monroe · $axoneme · 93",
        E.SERIF, 24, (170,160,140))

def scales_plate(t):
    img, d = base(); face, rtl = head(d, t, "UNCROWLEY")
    cx, cy, R = W//2, 880, 380
    labels = []
    for i in range(12):
        a = -math.pi/2 + i*2*math.pi/12
        x, y = cx+R*math.cos(a), cy+R*math.sin(a)
        d.ellipse([x-38,y-38,x+38,y+38], fill=(28,24,40), outline=E.GOLD, width=3)
        E.draw_center(d, x, y, str(i+1), E.SERIF_BOLD, 32, E.GOLD_BRIGHT)
        labels.append(i+1)
    assert labels == list(range(1,13))
    # DOCTRINE drawn: beam tips toward the WORK pan — pedigree rides
    # high and light (left), the tested work low and heavy (right).
    d.line([cx-230, cy-190, cx+230, cy-130], fill=E.GOLD_BRIGHT, width=6)
    d.line([cx, cy-160, cx, cy+90], fill=E.GOLD, width=6)
    for px, py, lab in [(cx-230, cy-60, "PEDIGREE"), (cx+230, cy+0, "WORK")]:
        d.line([px-90, py, px, py-130], fill=E.GOLD, width=3)
        d.line([px+90, py, px, py-130], fill=E.GOLD, width=3)
        d.arc([px-95, py-40, px+95, py+70], start=15, end=165, fill=E.GOLD_BRIGHT, width=5)
        E.draw_center(d, px, py+86, lab, E.SERIF_BOLD, 28, E.CREAM)
    d.ellipse([cx-62,cy+96,cx+62,cy+220], fill=(40,34,22), outline=E.GOLD, width=3)
    E.draw_center(d, cx, cy+140, "13", E.SERIF_BOLD, 48, E.GOLD_BRIGHT)
    E.draw_center(d, cx, cy+188, "ANCHOR", E.SERIF, 20, E.CREAM)
    E.draw_center(d, cx, cy+252, "UNCROWLEY 136 · OCCULT 74", E.SERIF_BOLD, 32, E.CREAM)
    E.draw_center(d, cx, cy+292, "PEDIGREE 69 · PROOF 70", E.SERIF, 24, E.GOLD_BRIGHT)
    body_panel(d, t, face, rtl)
    return img, labels + [13]

def contact(images, title, path):
    cw, chh = 640, 800
    sheet = Image.new("RGB", (cw*3+80, chh*4+220), E.OBSIDIAN)
    sd = ImageDraw.Draw(sheet)
    sd.rectangle([20,20,sheet.width-20,sheet.height-20], outline=E.GOLD, width=3)
    E.draw_center(sd, sheet.width//2, 78, title, E.SERIF_BOLD, 44, E.GOLD_BRIGHT)
    E.draw_center(sd, sheet.width//2, 134, "IN ALL TWELVE TONGUES · LEX STELLARRVM FAMILIA", E.SERIF, 34, E.GOLD)
    for i, img in enumerate(images):
        sheet.paste(img.resize((cw-16, chh-16)), (40+(i%3)*cw, 180+(i//3)*chh))
    sheet.save(path); return sheet.size

def main():
    out = os.path.join(HERE, "plates"); os.makedirs(out, exist_ok=True)
    manifest = {"policy": "Deep Dive plates in all Twelve Tongues (founder order 2026-12-24)",
                "plate": "UNCROWLEY: THE OCCULT?",
                "verdict_line": "Pedigree is not proof / Test the work",
                "translation_tier": "CONSTRUCTED",
                "order": EXPECTED_ORDER,
                "rtl_tongues": ["Hebrew", "Arabic"], "sets": []}
    images, entries = [], []
    for t in DATA["tongues"]:
        img, labels = scales_plate(t)
        assert labels == list(range(1, 14)), labels
        name = f"PLATE-UNCROWLEY-{t['seat']}-{t['tongue'].upper()}.png"
        p = os.path.join(out, name); img.save(p); images.append(img)
        face, rtl, native = FACES[t["tongue"]]
        entries.append({"seat": t["seat"], "tongue": t["tongue"],
            "face": face, "rtl": rtl, "file": name, "size": [W,H],
            "counted_labels": labels,
            "sha256": hashlib.sha256(open(p,"rb").read()).hexdigest()})
        print(name, labels)
    cname = "PLATE-UNCROWLEY-TWELVE-TONGUES-CONTACT-SHEET.png"
    size = contact(images, "UNCROWLEY: THE OCCULT?", os.path.join(out, cname))
    manifest["sets"].append({"plate": "Uncrowley: The Occult?",
        "tongues": entries, "contact_sheet": cname,
        "contact_size": list(size),
        "contact_sha256": hashlib.sha256(
            open(os.path.join(out, cname),"rb").read()).hexdigest()})
    checked, bad = E.cmap_guard()
    print(f"cmap guard: {checked} chars, {len(bad)} missing", bad[:10])
    assert not bad
    manifest["cmap_guard"] = {"chars_checked": checked, "missing": 0}
    json.dump(manifest, open(os.path.join(HERE,"SEAL-MANIFEST.json"),"w"),
              indent=2, ensure_ascii=False)
    print("sealed manifest written")

if __name__ == "__main__":
    main()
# 93 — Live, Love, and let Love, Live.
