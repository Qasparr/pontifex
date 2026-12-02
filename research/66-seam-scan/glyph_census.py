#!/usr/bin/env python3
# =============================================================================
# glyph_census.py — CHECK 4 of the 66-seam scan: REVERSE MIRROR GLYPHS
# AT HYBRID UNIONS. The founder's addition, 2026-12-01 19:08 EST:
# "Check for reverse mirror glyphs of hybrid unions with other banks."
#
# Epigraph: "Visually this is the double R mirrored and rotated and
# folded." — the founder on the bind-rune plate, 2026-12-01.
#
# 93. Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice). Written I day
# of December, Anno V:xii e.n. (2026 e.v.). Scientific Illuminism.
#
# THE METRIC, DEFINED BEFORE RESULTS (the falsifiability rule):
#   Each bank's priced letter inventory is rasterised from the
#   Familia's own member face for that tongue at 200 pt (PIL, ink =
#   alpha > 128). A glyph's bitmap is cropped to its ink bounding box.
#   For a glyph pair (g, h) and a transform T in {horizontal flip,
#   half-turn rotation}, the score is the FRAMED INTERSECTION-OVER-
#   UNION of T(g) and h: both crops centred — centred, NOT rescaled —
#   on the smallest common canvas, ink overlap over ink union. This
#   is the diplomatic_mirrors family's own measure. A pair is a
#   CANDIDATE at score >= 0.60 (the house's verdict line); candidates
#   are then verified BY EYE against struck plates — a candidate the
#   eye refuses is PARTED, printed with its score. The seated
#   positive control: M<->W, the half-turn pair of the ROMAN⇄NOWAR
#   exhibit — the census must re-find it or say why not.
#
# DOCTRINE: the census seats nothing. Mirror pairs are findings at
#   their tier. Glyphs a face does not carry are counted, not faked.
#
# 93 — Live, Love, and let Love, Live.
# =============================================================================

"""Rasterise the banks from the Familia; census flip/rotation pairs."""

import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HOME = Path.home()
sys.path.insert(0, str(HOME / "workspace" / "pontifex"))
import pontifex  # noqa: E402
from pontifex import engine  # noqa: E402

HERE = Path(__file__).resolve().parent
FONT_DIR = HOME / "workspace/pontifex/fonts/lex-stellarrvm-family-66"
SIZE = 200
THRESH = 0.60

FACES = {
    "Greek": "LexStellarrvm-Greek.ttf",
    "Hebrew": "LexStellarrvm-Hebrew.ttf",
    "Arabic": "LexStellarrvm-Arabic.ttf",
    "Latin": "LexStellarrvm-Latin.ttf",
    "Armenian": "LexStellarrvm-Armenian.ttf",
    "Coptic": "LexStellarrvm-Coptic.ttf",
    "Georgian": "LexStellarrvm-Georgian.ttf",
    "Cyrillic": "LexStellarrvm-Cyrillic.ttf",
    "Glagolitic": "LexStellarrvm-Glagolitic.ttf",
    "Ge'ez": "LexStellarrvm-Geez.ttf",
    "Japanese": "LexStellarrvm-Japanese.ttf",
    "Korean": "LexStellarrvm-Korean.ttf",
}
BANK_OF = {"Greek": "greek", "Hebrew": "hebrew", "Arabic": "arabic_abjad",
           "Latin": "latin_ordinal", "Armenian": "armenian",
           "Coptic": "coptic", "Georgian": "georgian",
           "Cyrillic": "cyrillic", "Glagolitic": "glagolitic",
           "Ge'ez": "geez"}


def inventory(tongue):
    """The bank's priced single letters, as the engine seats them."""
    if tongue == "Japanese":
        return sorted(pontifex.KANA.keys())
    if tongue == "Korean":
        jamo = set()
        for tbl in (pontifex.HANGUL_INITIAL, pontifex.HANGUL_VOWEL,
                    pontifex.HANGUL_FINAL):
            jamo |= set(tbl.keys())
        return sorted(jamo)
    table = engine.SYSTEMS[BANK_OF[tongue]]["table"]
    return sorted({k for k in table if len(k) == 1})


def raster(font, text):
    """Ink bitmap of a string, cropped to its bounding box."""
    img = Image.new("L", (SIZE * 3, SIZE * 3), 0)
    d = ImageDraw.Draw(img)
    d.text((SIZE, SIZE), text, fill=255, font=font,
           anchor="mm")
    a = np.array(img) > 128
    if not a.any():
        return None
    ys, xs = np.where(a)
    return a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]


def framed_iou(a, b):
    """Both crops centred, not rescaled, on the common canvas."""
    h = max(a.shape[0], b.shape[0])
    w = max(a.shape[1], b.shape[1])
    ca = np.zeros((h, w), bool)
    cb = np.zeros((h, w), bool)
    for c, g in ((ca, a), (cb, b)):
        y = (h - g.shape[0]) // 2
        x = (w - g.shape[1]) // 2
        c[y:y + g.shape[0], x:x + g.shape[1]] = g
    union = (ca | cb).sum()
    return float((ca & cb).sum() / union) if union else 0.0


def main():
    from fontTools.ttLib import TTFont
    glyphs = {}   # (tongue, letter) -> bitmap
    missing = {}
    for tongue, fname in FACES.items():
        path = FONT_DIR / fname
        font = ImageFont.truetype(str(path), SIZE)
        cmap = TTFont(str(path)).getBestCmap()
        miss = []
        for letter in inventory(tongue):
            # THE GATE (the ABC build's): a letter the face's cmap
            # does not carry is NOT CARRIED — PIL would otherwise
            # render the .notdef box and a box scores 1.0 against
            # every other box, minting false pairs. (First strike of
            # this census counted seven archaic Cyrillic seats as
            # perfect matches before the eye caught the boxes; the
            # defect and its fix are printed in the scan's document.)
            if ord(letter) not in cmap:
                miss.append(letter)
                continue
            bm = raster(font, letter)
            if bm is None or bm.sum() < 20:
                miss.append(letter)
            else:
                glyphs[(tongue, letter)] = bm
        missing[tongue] = miss
        print(f"{tongue}: {len(inventory(tongue))} letters, "
              f"{len(miss)} not carried: {miss}")
    keys = sorted(glyphs.keys())
    print(f"census size: {len(keys)} glyphs")

    def plausible(a, b):
        ra = a.shape[0] / a.shape[1]
        rb = b.shape[0] / b.shape[1]
        return 0.55 < ra / rb < 1.8 and \
            0.35 < a.sum() / b.sum() < 2.8

    candidates = []
    best = {}     # (key, transform) -> (score, partner key)
    transforms = {"flip": lambda g: np.fliplr(g),
                  "rotate": lambda g: np.rot90(g, 2)}
    for i, ka in enumerate(keys):
        ga = glyphs[ka]
        for kb in keys:
            if kb == ka:
                continue
            gb = glyphs[kb]
            for tname, tf in transforms.items():
                t = tf(ga)
                if not plausible(t, gb):
                    continue
                s = framed_iou(t, gb)
                bk = (ka, tname)
                if bk not in best or s > best[bk][0]:
                    best[bk] = (round(s, 4), kb)
                if s >= THRESH:
                    candidates.append({
                        "a": list(ka), "b": list(kb), "transform": tname,
                        "score": round(s, 4),
                        "class": "within-bank" if ka[0] == kb[0]
                                 else "cross-bank"})
    # de-duplicate symmetric duplicates (a->b and b->a under flip are
    # distinct statements only when the letters differ in role; keep
    # both but mark the pair key)
    print(f"candidates >= {THRESH}: {len(candidates)}")
    ctrl = [c for c in candidates
            if {tuple(c["a"]), tuple(c["b"])} ==
            {("Latin", "M"), ("Latin", "W")}]
    print(f"CONTROL M<->W: {ctrl}")

    # The hybrid unions: VV, LL, DD struck as two-letter strings in
    # the Latin face; flip/rotate scored against every OTHER bank's
    # single glyphs (and the Latin bank's, as its own class).
    latin_font = ImageFont.truetype(str(FONT_DIR / FACES["Latin"]), SIZE)
    unions = {}
    for u in ("VV", "LL", "DD"):
        bm = raster(latin_font, u)
        scored = []
        for kb in keys:
            gb = glyphs[kb]
            for tname, tf in transforms.items():
                t = tf(bm)
                if not plausible(t, gb):
                    continue
                s = framed_iou(t, gb)
                scored.append((round(s, 4), list(kb), tname))
        scored.sort(reverse=True)
        unions[u] = scored[:5]
        print(f"union {u}: best {scored[:3]}")

    out = {"census_size": len(keys), "missing": missing,
           "threshold": THRESH, "candidates": candidates,
           "control_MW": ctrl, "unions": unions,
           "best_partners": {f"{k[0][0]}|{k[0][1]}|{k[1]}":
                             [v[0], list(v[1])]
                             for k, v in best.items()}}
    (HERE / "glyph_census.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
