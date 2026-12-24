#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
GOD IS NOT AN ACRONYM — TWELVE TONGUES PLATES
XXIV day of December, Dies Iovis, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2
MECHANISM: house policy 2026-12-24 — Deep Dive plates in all Twelve
Tongues, exact layout seat-for-seat, Lex Stellarrvm Familia v4, RAQM,
RTL, cmap guard. Counted diagram drawn by code and asserted: ring
labels 1-12 + anchor 13. Translations Slice C, tier CONSTRUCTED;
invariants GOD, 6:24, 32, 2:275 and English-bank weighings unchanged
on every face.
DOCTRINE: acronym FAILS with proof; warning HOLDS. Fails without
proof are objections. Literature is read literally.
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
FACES = {t["name"]: (t["face"], t["rtl"], t["native"]) for t in E.TONGUES}
DATA = json.load(open(os.path.join(HERE, "research",
                                   "SLICE-C-TRANSLATIONS.json")))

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
    ts = E.fit_size(d, t["title"], face, 68, 900, rtl)
    E.draw_center(d, W//2, 200, t["title"], face, ts, E.GOLD_BRIGHT, rtl)
    d.line([300, 258, 620, 258], fill=E.GOLD, width=2)
    d.line([980, 258, 1300, 258], fill=E.GOLD, width=2)
    E.star(d, 286, 258, 10, E.GOLD, points=4)
    E.star(d, 1314, 258, 10, E.GOLD, points=4)
    sub = t["subtitle"].replace("«DUCK DUCK GOOSE»", "DUCK–DUCK–GOOSE").replace("«","").replace("»","") if rtl else t["subtitle"]
    for i, line in enumerate(E.wrap(d, sub, face, 34, 1180, rtl)):
        E.draw_center(d, W//2, 300 + i*48, line, face, 34, E.CREAM, rtl)
    E.draw_center(d, W//2, 408, f"{t['seat']} · {t['tongue'].upper()} · {native}",
                  face, 30, E.GOLD, rtl)
    return face, rtl

def body_panel(d, t, face, rtl, y0=1330):
    E.panel(d, [110, y0, W-110, y0+430], E.GOLD)
    y = y0 + 52
    for line in t["body"]:
        # invariant Latin/number lines are LTR islands on RTL faces
        latin = sum(c.isascii() and c.isalpha() for c in line)
        lrtl = rtl and latin < 4
        use_face = E.SERIF if line.startswith(("GOD", "OFFSET")) else face
        s = E.fit_size(d, line, use_face, 34, 1280, lrtl)
        E.draw_center(d, W//2, y, line, use_face, s, E.CREAM, False if use_face == E.SERIF else lrtl); y += 50
    foot = t["footer"].replace("NOT-SEATED", "NOT–SEATED") if rtl else t["footer"]
    fs = E.fit_size(d, foot, face, 30, 1280, rtl)
    E.draw_center(d, W//2, y0+478, foot, face, fs, E.GOLD_BRIGHT, rtl)
    E.draw_center(d, W//2, y0+528,
        "All Rights Reserved without Prejudice.", E.SERIF, 26, E.GOLD)
    E.draw_center(d, W//2, y0+564,
        "Under the Authority of the Living Man, standing in his Reservation.",
        E.SERIF, 24, E.GOLD)
    E.draw_center(d, W//2, y0+606,
        "Authorship attributed exclusively to Johnathan 'Qasparr' Monroe · $axoneme · 93",
        E.SERIF, 24, (170,160,140))


def law_plate(t):
    img, d = base(); face, rtl = head(d, t, "GOD · BANKING")
    cx, cy, R = W//2, 880, 380
    labels = []
    for i in range(12):
        a = -math.pi/2 + i*2*math.pi/12
        x, y = cx+R*math.cos(a), cy+R*math.sin(a)
        d.ellipse([x-38,y-38,x+38,y+38], fill=(28,24,40), outline=E.GOLD, width=3)
        E.draw_center(d, x, y, str(i+1), E.SERIF_BOLD, 32, E.GOLD_BRIGHT)
        labels.append(i+1)
    assert labels == list(range(1,13))
    # scales: beam, two pans counted, anchor 13 centre
    d.line([cx-230, cy-150, cx+230, cy-185], fill=E.GOLD_BRIGHT, width=6)
    d.line([cx, cy-168, cx, cy+90], fill=E.GOLD, width=6)
    for px, py, lab in [(cx-230, cy-20, "MAMMON"), (cx+230, cy-55, "LAW")]:
        d.line([px-90, py, px, py-130], fill=E.GOLD, width=3)
        d.line([px+90, py, px, py-130], fill=E.GOLD, width=3)
        d.arc([px-95, py-40, px+95, py+70], start=15, end=165, fill=E.GOLD_BRIGHT, width=5)
        E.draw_center(d, px, py+86, lab, E.SERIF_BOLD, 28, E.CREAM)
    d.ellipse([cx-62,cy+96,cx+62,cy+220], fill=(40,34,22), outline=E.GOLD, width=3)
    E.draw_center(d, cx, cy+140, "13", E.SERIF_BOLD, 48, E.GOLD_BRIGHT)
    E.draw_center(d, cx, cy+188, "ANCHOR", E.SERIF, 20, E.CREAM)
    E.draw_center(d, cx, cy+252, "GOD 26 · BANKING 58", E.SERIF_BOLD, 32, E.CREAM)
    E.draw_center(d, cx, cy+292, "OFFSET = SETOFF = 71", E.SERIF, 24, E.GOLD_BRIGHT)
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
    manifest = {"policy": "Deep Dive plates in all Twelve Tongues (founder order 2026-12-24)", "sets": []}
    images, entries = [], []
    for t in DATA["tongues"]:
        img, labels = law_plate(t)
        name = f"PLATE-GOD-ACRONYM-{t['seat']}-{t['tongue'].upper()}.png"
        p = os.path.join(out, name); img.save(p); images.append(img)
        entries.append({"seat": t["seat"], "tongue": t["tongue"], "file": name,
            "size": [W,H], "counted_labels": labels,
            "sha256": hashlib.sha256(open(p,"rb").read()).hexdigest()})
        print(name, labels)
    size = contact(images, "GOD IS NOT AN ACRONYM", os.path.join(out, "PLATE-GOD-ACRONYM-TWELVE-TONGUES-CONTACT-SHEET.png"))
    manifest["sets"].append({"plate": "God Is Not an Acronym", "tongues": entries,
        "contact_sheet": "PLATE-GOD-ACRONYM-TWELVE-TONGUES-CONTACT-SHEET.png", "contact_size": list(size)})
    checked, bad = E.cmap_guard()
    print(f"cmap guard: {checked} chars, {len(bad)} missing", bad[:10])
    assert not bad
    manifest["cmap_guard"] = {"chars_checked": checked, "missing": 0}
    json.dump(manifest, open(os.path.join(HERE,"SEAL-MANIFEST.json"),"w"), indent=2, ensure_ascii=False)
    print("sealed manifest written")

if __name__ == "__main__":
    main()
# 93 — Live, Love, and let Love, Live.
