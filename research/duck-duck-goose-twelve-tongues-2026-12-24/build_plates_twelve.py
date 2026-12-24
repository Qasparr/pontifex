#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
DUCK DUCK GOOSE + SYNERGY AS THE SOVEREIGNTY — TWELVE TONGUES PLATES
XXIV day of December, Dies Iovis, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2
MECHANISM: house policy 2026-12-24 — Deep Dive plates in all Twelve
Tongues. Reuses the proven Plate XIII engine (segmented runs, RAQM,
RTL, cmap guard) seat-for-seat; counted diagrams drawn by code and
asserted: Duck ring seats 0-12 (13) + Walker 13 outside; Synergy
12 medallions + anchor 13, 2 vesica circles neither absorbed.
Text seats are Slice B desk translations, tier CONSTRUCTED, pen seats;
invariant weighings stay English-bank on every face (Slice C ruling:
a translated word beside an English sum would print a false weighing).
DOCTRINE: DUCK bound to DUCK DUCK GOOSE, never standalone; original
intent NOT-SEATED, not backdated. Sovereignty is the seat, synergy
its exercise between sovereigns.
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
                                   "SLICE-B-TRANSLATIONS.json")))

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
        s = E.fit_size(d, line, face, 34, 1280, lrtl)
        E.draw_center(d, W//2, y, line, face, s, E.CREAM, lrtl); y += 50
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

def duck_plate(t):
    img, d = base(); face, rtl = head(d, t, "DUCK · DUCK · GOOSE")
    cx, cy, R = W//2, 880, 330
    labels = []
    for i in range(13):  # seats 0-12 counted
        a = -math.pi/2 + i*2*math.pi/13
        x, y = cx+R*math.cos(a), cy+R*math.sin(a)
        hollow = (i == 7)
        fill = (20,16,36) if hollow else E.lerp((52,16,92),(10,72,44),
                                                 (math.cos(a)+1)/2)
        d.ellipse([x-46,y-46,x+46,y+46], fill=fill,
                  outline=E.GOLD_BRIGHT if hollow else E.GOLD, width=4)
        E.draw_center(d, x, y, str(i), E.SERIF_BOLD, 38, E.CREAM)
        labels.append(i)
    assert labels == list(range(13))
    # Walker 13 outside, tapping
    wx, wy = cx+R+150, cy-R-40
    d.ellipse([wx-58,wy-58,wx+58,wy+58], fill=(40,34,22),
              outline=E.GOLD_BRIGHT, width=4)
    E.draw_center(d, wx, wy-16, "13", E.SERIF_BOLD, 46, E.CREAM)
    E.draw_center(d, wx, wy+30, "WALKER", E.SERIF, 20, E.GOLD_BRIGHT)
    d.arc([cx-R-70, cy-R-70, cx+R+70, cy+R+70], start=-70, end=40,
          fill=E.GREEN, width=5)  # chase direction
    E.star(d, cx, cy, 54, E.GOLD_BRIGHT)
    E.draw_center(d, cx, cy+96, "DUCK 39 = 3×13", E.SERIF_BOLD, 38, E.CREAM)
    E.draw_center(d, cx, cy+142, "TAP 37 = ARR · MAST 53 = PARR",
                  E.SERIF, 27, E.GOLD_BRIGHT)
    body_panel(d, t, face, rtl)
    return img, labels + [13]

def synergy_plate(t):
    img, d = base(); face, rtl = head(d, t, "SYNERGY · SOVEREIGNTY")
    cx, cy, R = W//2, 880, 380
    labels = []
    for i in range(12):
        a = -math.pi/2 + i*2*math.pi/12
        x, y = cx+R*math.cos(a), cy+R*math.sin(a)
        d.ellipse([x-38,y-38,x+38,y+38], fill=(28,24,40),
                  outline=E.GOLD, width=3)
        E.draw_center(d, x, y, str(i+1), E.SERIF_BOLD, 32, E.GOLD_BRIGHT)
        labels.append(i+1)
    assert labels == list(range(1,13))
    r, off = 290, 145  # vesica: neither absorbed
    d.ellipse([cx-off-r,cy-r,cx-off+r,cy+r], outline=E.PURPLE, width=5)
    d.ellipse([cx+off-r,cy-r,cx+off+r,cy+r], outline=E.GREEN, width=5)
    d.ellipse([cx-62,cy-62,cx+62,cy+62], fill=(40,34,22),
              outline=E.GOLD, width=3)
    E.draw_center(d, cx, cy-18, "13", E.SERIF_BOLD, 48, E.GOLD_BRIGHT)
    E.draw_center(d, cx, cy+30, "ANCHOR", E.SERIF, 20, E.CREAM)
    E.draw_center(d, cx, cy+128, "SYNERGY 113", E.SERIF_BOLD, 34, E.CREAM)
    E.draw_center(d, cx, cy+168, "SOVEREIGN 114", E.SERIF_BOLD, 34, E.CREAM)
    E.draw_center(d, cx, cy+210, "CONSENT 90 = QASPARR 90",
                  E.SERIF, 28, E.GOLD_BRIGHT)
    body_panel(d, t, face, rtl)
    return img, labels + [13]

def contact(images, title, path):
    cw, chh = 640, 800
    sheet = Image.new("RGB", (cw*3+80, chh*4+220), E.OBSIDIAN)
    sd = ImageDraw.Draw(sheet)
    sd.rectangle([20,20,sheet.width-20,sheet.height-20], outline=E.GOLD, width=3)
    E.draw_center(sd, sheet.width//2, 78, title, E.SERIF_BOLD, 44, E.GOLD_BRIGHT)
    E.draw_center(sd, sheet.width//2, 134,
                  "IN ALL TWELVE TONGUES · LEX STELLARRVM FAMILIA",
                  E.SERIF, 34, E.GOLD)
    for i, img in enumerate(images):
        sheet.paste(img.resize((cw-16, chh-16)),
                    (40+(i%3)*cw, 180+(i//3)*chh))
    sheet.save(path); return sheet.size

def main():
    out = os.path.join(HERE, "plates"); os.makedirs(out, exist_ok=True)
    syn_out = os.path.expanduser("~/workspace/pontifex/research/"
        "synergy-as-sovereignty-deep-dive-2026-12-24/plates-twelve")
    os.makedirs(syn_out, exist_ok=True)
    manifest = {"policy": "Deep Dive plates in all Twelve Tongues "
                "(founder order 2026-12-24)", "sets": []}
    builders = [(DATA["plates"][0], duck_plate, out, "DUCK"),
                (DATA["plates"][1], synergy_plate, syn_out, "SYNERGY")]
    for plate, builder, dest, tag in builders:
        images, entries = [], []
        for t in plate["tongues"]:
            img, labels = builder(t)
            name = f"PLATE-{tag}-{t['seat']}-{t['tongue'].upper()}.png"
            p = os.path.join(dest, name); img.save(p); images.append(img)
            entries.append({"seat": t["seat"], "tongue": t["tongue"],
                "file": name, "size": [W,H], "counted_labels": labels,
                "sha256": hashlib.sha256(open(p,"rb").read()).hexdigest()})
            print(name, labels)
        cname = f"PLATE-{tag}-TWELVE-TONGUES-CONTACT-SHEET.png"
        size = contact(images, plate["name"].upper(),
                       os.path.join(dest, cname))
        manifest["sets"].append({"plate": plate["name"], "dir": dest,
            "tongues": entries, "contact_sheet": cname,
            "contact_size": list(size)})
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
