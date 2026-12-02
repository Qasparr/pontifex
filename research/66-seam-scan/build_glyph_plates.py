#!/usr/bin/env python3
# =============================================================================
# build_glyph_plates.py — the eye-verification plates for Check 4.
# Each cell: [g] [T(g)] [h] [T(g) over h, red over blue] + label.
# A candidate the eye refuses on these plates is printed PARTED in
# the scan, with its score — the plate is the evidence, struck before
# the verdicts, so the verdicts can be re-read against it by anyone.
# 93. Authorship: Johnathan 'Qasparr' Monroe, ARR, Without Prejudice.
# =============================================================================

"""Strike the Check-4 verification plates (cross-bank + within-bank)."""

import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HOME = Path.home()
sys.path.insert(0, str(HOME / "workspace" / "pontifex"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from glyph_census import FACES, FONT_DIR, raster  # noqa: E402

HERE = Path(__file__).resolve().parent
CELL = 92
LABEL = ImageFont.truetype(
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 17)


def glyph_img(tongue, letter, px=110):
    font = ImageFont.truetype(str(FONT_DIR / FACES[tongue]), px)
    bm = raster(font, letter)
    if bm is None:
        return None
    return bm


def to_img(bm, color):
    h, w = bm.shape
    img = Image.new("RGB", (w, h), "white")
    arr = np.array(img)
    arr[bm] = color
    return Image.fromarray(arr)


def overlay(a, b):
    h = max(a.shape[0], b.shape[0])
    w = max(a.shape[1], b.shape[1])
    ca = np.zeros((h, w), bool)
    cb = np.zeros((h, w), bool)
    for c, g in ((ca, a), (cb, b)):
        y = (h - g.shape[0]) // 2
        x = (w - g.shape[1]) // 2
        c[y:y + g.shape[0], x:x + g.shape[1]] = g
    img = np.ones((h, w, 3), np.uint8) * 255
    img[cb] = (90, 90, 230)
    img[ca] = (230, 60, 60)
    img[ca & cb] = (120, 0, 120)
    return Image.fromarray(img)


def fit(img, box=CELL):
    img = img.copy()
    img.thumbnail((box, box))
    canvas = Image.new("RGB", (box, box), "white")
    canvas.paste(img, ((box - img.width) // 2, (box - img.height) // 2))
    return canvas


def plate(items, path, cols=4):
    rows = (len(items) + cols - 1) // cols
    W = cols * (CELL * 4 + 30)
    H = rows * (CELL + 46)
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)
    for i, (key, x) in enumerate(items):
        (ta, la), (tb, lb) = key
        tname = x["transform"]
        ga = glyph_img(ta, la)
        gb = glyph_img(tb, lb)
        t = np.fliplr(ga) if tname == "flip" else np.rot90(ga, 2)
        cx = (i % cols) * (CELL * 4 + 30) + 10
        cy = (i // cols) * (CELL + 46) + 4
        for j, part in enumerate([to_img(ga, (0, 0, 0)),
                                  to_img(t, (200, 40, 40)),
                                  to_img(gb, (0, 0, 0)),
                                  overlay(t, gb)]):
            img.paste(fit(part), (cx + j * CELL, cy))
        d.text((cx, cy + CELL + 4),
               f"#{i} {ta} {la} {tname} ~ {tb} {lb} {x['score']}",
               fill="black", font=LABEL)
    img.save(path)
    print(path, img.size, len(items), "pairs")


def main():
    pairs = json.loads((HERE / "glyph_pairs_unique.json").read_text(
        encoding="utf-8"))
    for name in ("cross", "within"):
        items = []
        for kstr, x in pairs[name].items():
            a, b = kstr.split("<>")
            ta, la = a.split("|")
            tb, lb = b.split("|")
            items.append((((ta, la), (tb, lb)), x))
        items.sort(key=lambda kv: -kv[1]["score"])
        per = 16 if name == "cross" else 32
        for s in range(0, len(items), per):
            plate(items[s:s + per],
                  HERE / f"plate-{name}-{s // per + 1}.png",
                  cols=4 if name == "cross" else 4)
        # seat the ordered item list beside the plates for verdicts
        (HERE / f"plate-{name}-items.json").write_text(json.dumps(
            [{"a": list(k[0]), "b": list(k[1]), **v}
             for k, v in items], ensure_ascii=False, indent=1),
            encoding="utf-8")


if __name__ == "__main__":
    main()
