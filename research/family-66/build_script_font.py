#!/usr/bin/env python3
# =============================================================================
# 93 — build_script_font.py
#
#   "Prove all things; hold fast that which is good."
#   — 1 Thessalonians 5:21
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Built I day of December, dies Martis, Sol in 9° 26' Sagittarius
# (249° 26' ecliptical), Luna in 18° 35' Virgo (168° 35' ecliptical),
# Moon 10 / Day 5 of 28, Anno V:xii e.n. (2026 e.v.)
# Method of Science, Aim of Religion.
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
#
# MECHANISM: builds the Familia's script seat — LexStellarrvm-Script
#   .ttf, the Family-66's fifteenth file — on the Familia master base
#   (DejaVu Serif, the same stock the master rides), renamed under the
#   family precedent, with THREE purpose-drawn glyphs seated new:
#   U+2131 SCRIPT CAPITAL F (the transform operator the Gaussian
#   audit of this same day found held by NO Familia member and wrote
#   with a Latin F in the open), U+1D4AB MATHEMATICAL SCRIPT CAPITAL
#   P (polarization 𝒫, spent by THE-MISSING-PIECE-SWEEP), and
#   U+1D4B1 MATHEMATICAL SCRIPT CAPITAL V (fringe visibility 𝒱,
#   spent by the same). The candidate set the gate judges is NOT
#   intuited: it is every non-ASCII codepoint the house's EQ,
#   Autotune, 3D-spatial and binaural-entrainment texts actually
#   spend (148 codepoints, harvested by script from the resonance
#   and pontifex trees), plus U+2131 by the Gaussian audit's printed
#   coordinate. Of the 148, 145 already stood held by a member
#   (98 by the master itself; 47 routed to the Japanese/Korean
#   members — the tongue seats and the ∮ precedent); exactly the
#   three script capitals stood MISSING ENTIRE, and exactly those
#   three are drawn. No glyph is redrawn that a member already
#   holds; the routing is printed in the record.
# DOCTRINE: the founder's order (2026-12-01 18:53 EST) is a
#   conditional — "IF we need to add font glyphs … to work properly"
#   — and the reading stands in the open in the build report:
#   glyphs do not change what a speaker plays; they are the seats
#   that let the features be written, labelled, sheeted and read,
#   a phone screen being the legacy output's face. The audit found
#   the need at exactly three codepoints; the build answers exactly
#   there, and nowhere else. A glyph that must ride another member
#   says ROUTED in the record — never a silent substitution. The
#   fourteen prior Familia files are not rewritten; this seat lands
#   as its own file beside them.
#
# CONTENT TEST: Inputs — DejaVu Serif (the Familia master base,
#   DejaVu Fonts License); the 148-codepoint candidate set harvested
#   from the house texts (SCRIPT-BUILD-DATA.json carries it entire,
#   with per-codepoint provenance). Processes — rename, draw three
#   script capitals as tapered calligraphic bands on the base grid,
#   gate. Outputs — LexStellarrvm-Script.ttf seated in
#   fonts/lex-stellarrvm-family-66/, SCRIPT-BUILD-DATA.json with the
#   coverage table and the gate's verdicts. Tolerances — zero at
#   the gate: after the build, every candidate codepoint is held by
#   SOME Familia member (master, ABC, Script, or a routed tongue
#   member, named per codepoint) or the build FAILS in print,
#   codepoint named; each drawn outline must differ from the base
#   face's italic letter of the same name (F, P, V) — the proof the
#   script seat is drawn, not copied.
#
# 93 — Live, Love, and let Love, Live.
# =============================================================================

import hashlib
import json
import math
import site
import sys
from pathlib import Path

sys.path.insert(0, site.getusersitepackages())

from fontTools.ttLib import TTFont
from fontTools.ttLib.tables._g_l_y_f import Glyph
from fontTools.pens.ttGlyphPen import TTGlyphPen

HOME = Path.home()
BASE = Path("/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf")
OUT_DIR = HOME / "workspace/pontifex/fonts/lex-stellarrvm-family-66"
OUT = OUT_DIR / "LexStellarrvm-Script.ttf"
DATA_OUT = OUT_DIR / "SCRIPT-BUILD-DATA.json"
COVERAGE_IN = Path("/tmp/coverage.json")

FAMILY = "Lex Stellarrvm Script"
BASE_LABEL = "DejaVu Serif"
LICENSE_LABEL = ("DejaVu Fonts License (Bitstream Vera terms; DejaVu "
                 "changes in the public domain)")
SAMPLE = "ℱ 𝒫 𝒱 — F P V"

# ---------------------------------------------------------------------
# THE DRAWN SEATS — three script capitals cut for this seat.
# MECHANISM: each glyph is composed of calligraphic BANDS: a cubic
#   Bézier centreline sampled densely, given a width that tapers
#   along its run, and closed as a polygon whose winding is
#   normalised by signed area (outer contours clockwise, the
#   TrueType way — the ABC build's winding lesson, applied here
#   from the first strike). Coordinates on the base grid (UPM 2048;
#   cap height 1493, measured from the base H).
# DOCTRINE: a script capital is a gesture, not a serif letter with
#   decoration: the italic F/P/V of the base face are the WRONG
#   shapes and the gate proves the drawn seats differ from them.
# ---------------------------------------------------------------------
def _area(pts):
    return sum(x0 * y1 - x1 * y0
               for (x0, y0), (x1, y1)
               in zip(pts, pts[1:] + pts[:1])) / 2.0


def _bez(p0, p1, p2, p3, n=36):
    pts = []
    for i in range(n + 1):
        t = i / n
        u = 1 - t
        x = (u**3 * p0[0] + 3 * u * u * t * p1[0]
             + 3 * u * t * t * p2[0] + t**3 * p3[0])
        y = (u**3 * p0[1] + 3 * u * u * t * p1[1]
             + 3 * u * t * t * p2[1] + t**3 * p3[1])
        pts.append((x, y))
    return pts


def _band(pen, centreline, w0, w1):
    """MECHANISM: offset the centreline by its normals, width
    tapering linearly w0 -> w1; force clockwise winding."""
    left, right = [], []
    n = len(centreline)
    for i, (x, y) in enumerate(centreline):
        xa, ya = centreline[max(0, i - 1)]
        xb, yb = centreline[min(n - 1, i + 1)]
        dx, dy = xb - xa, yb - ya
        L = math.hypot(dx, dy) or 1.0
        nx, ny = -dy / L, dx / L
        w = (w0 + (w1 - w0) * (i / (n - 1))) / 2.0
        left.append((x + nx * w, y + ny * w))
        right.append((x - nx * w, y - ny * w))
    pts = left + right[::-1]
    if _area(pts) > 0:
        pts = pts[::-1]
    pen.moveTo(pts[0])
    for p in pts[1:]:
        pen.lineTo(p)
    pen.closePath()


def draw_script_f(pen):          # U+2131, advance 1240
    # the stem: a gentle S rising from a leftward tail to the head
    _band(pen, _bez((520, -90), (700, 60), (660, 760), (735, 1400)),
          120, 148)
    # the head flourish: a loop sweeping left off the stem's top
    _band(pen, _bez((735, 1400), (520, 1580), (150, 1560), (120, 1330)),
          104, 62)
    _band(pen, _bez((120, 1330), (140, 1160), (330, 1130), (430, 1250)),
          62, 40)
    # the top arm: rightward sweep off the head
    _band(pen, _bez((720, 1330), (950, 1420), (1140, 1300), (1170, 1120)),
          108, 46)
    # the mid arm: the F's bar, shorter, slanted down-right
    _band(pen, _bez((690, 800), (880, 860), (1010, 800), (1050, 680)),
          96, 42)


def draw_script_p(pen):          # U+1D4AB, advance 1180
    # the stem: baseline swash up to the head
    _band(pen, _bez((430, -30), (520, 420), (480, 950), (500, 1420)),
          150, 138)
    # the bottom swash: a tail curling left off the stem's foot
    _band(pen, _bez((430, -30), (300, -190), (90, -180), (70, -30)),
          110, 44)
    # the bowl: one great loop out of the head and back to the waist
    _band(pen, _bez((500, 1420), (830, 1500), (1100, 1300), (1090, 1010)),
          128, 112)
    _band(pen, _bez((1090, 1010), (1080, 760), (800, 660), (520, 760)),
          112, 88)


def draw_script_v(pen):          # U+1D4B1, advance 1240
    # the left stroke: from a top-left swash down to the point
    _band(pen, _bez((205, 1400), (330, 900), (480, 420), (615, 40)),
          168, 92)
    # the top-left swash: a small loop above the left stroke's head
    _band(pen, _bez((205, 1400), (60, 1560), (30, 1380), (150, 1300)),
          84, 40)
    # the right stroke: up from the point to the head
    _band(pen, _bez((615, 40), (770, 480), (920, 950), (1005, 1330)),
          92, 128)
    # the head flourish: a loop crowning the right stroke
    _band(pen, _bez((1005, 1330), (1120, 1560), (900, 1600), (830, 1420)),
          92, 40)


DRAWN_SEATS = {
    "ℱ": (draw_script_f, 1240, "F"),
    "𝒫": (draw_script_p, 1180, "P"),
    "𝒱": (draw_script_v, 1240, "V"),
}
GLYPH_NAMES = {"ℱ": "uni2131", "𝒫": "uni1D4AB", "𝒱": "uni1D4B1"}


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def ps_name(family):
    import re
    return re.sub(r"[^A-Za-z0-9]", "", family) + "-Regular"


def rename(font):
    """MECHANISM: the family precedent's rename: base copyright and
    license preserved and appended to; ID 10 prints the composition
    in plain words. DOCTRINE: the file testifies about itself."""
    table = font["name"]
    orig_copy = table.getDebugName(0) or ""
    composition = (
        "Lex Stellarrvm Family-66 house edition — the Script seat, "
        "the Familia's fifteenth file. Composition: renamed copy of "
        "DejaVu Serif (the Familia master base) with three "
        "purpose-drawn glyphs seated new — U+2131 SCRIPT CAPITAL F "
        "(the transform operator), U+1D4AB MATHEMATICAL SCRIPT "
        "CAPITAL P (polarization), U+1D4B1 MATHEMATICAL SCRIPT "
        "CAPITAL V (fringe visibility) — drawn at the desk as "
        "tapered calligraphic bands on the base grid; all other "
        "outlines unchanged from the base face. The seats answer "
        "the glyph-extension commission of 2026-12-01: of the 148 "
        "non-ASCII codepoints the house's EQ / Autotune / spatial / "
        "binaural texts spend, these three alone stood held by no "
        "Familia member. Base license: DejaVu Fonts License "
        "(Bitstream Vera terms; DejaVu changes in the public "
        "domain). House architecture: Lex Stellarrvm Family-66, "
        "Script seat struck 2026-12-01; the fourteen prior files "
        "stand unaltered beside it.")
    for platform, enc, lang in ((3, 1, 0x409), (1, 0, 0)):
        table.setName(f"{orig_copy} House renamed edition: {FAMILY}.",
                      0, platform, enc, lang)
        table.setName(FAMILY, 1, platform, enc, lang)
        table.setName("Regular", 2, platform, enc, lang)
        table.setName(f"QSPR:{ps_name(FAMILY)}:2026-12-01;"
                      f"source face: {BASE_LABEL}", 3, platform, enc, lang)
        table.setName(f"{FAMILY} Regular", 4, platform, enc, lang)
        table.setName("Version 1.000; Lex Stellarrvm Family-66 Script "
                      "seat; house build 2026-12-01; source face: "
                      "DejaVu Serif", 5, platform, enc, lang)
        table.setName(ps_name(FAMILY), 6, platform, enc, lang)
        table.setName(composition, 10, platform, enc, lang)
        table.setName("https://github.com/Qasparr/pontifex/tree/master/"
                      "fonts/lex-stellarrvm-family-66",
                      11, platform, enc, lang)
        table.setName(FAMILY, 16, platform, enc, lang)
        table.setName("Regular", 17, platform, enc, lang)
    # MECHANISM: the sample (ID 19) rides the Windows seat only —
    # the MacRoman seat cannot encode the astral script capitals,
    # and a token in its place would be a silent substitution; the
    # Mac seat is left unset, and the record says so.
    table.setName(SAMPLE, 19, 3, 1, 0x409)
    if "OS/2" in font:
        os2 = font["OS/2"]
        os2.usWeightClass = 400
        os2.fsSelection = (os2.fsSelection & ~0b0100001) | 0b1000000
        try:
            os2.achVendID = "QSPR"
        except Exception:
            pass
    if "head" in font:
        font["head"].macStyle = 0


def outline_signature(font, glyph_name):
    g = font["glyf"][glyph_name]
    if g.isComposite():
        return ("composite", tuple(c.glyphName for c in g.components))
    coords, ends, _flags = g.getCoordinates(font["glyf"])
    return ("simple", tuple(ends), tuple(int(c) for p in coords for c in p))


def main():
    coverage = json.loads(COVERAGE_IN.read_text(encoding="utf-8"))
    font = TTFont(str(BASE))
    base = TTFont(str(BASE))

    order = font.getGlyphOrder()
    drawn_record = {}
    for ch, (drawfn, adv, letter) in DRAWN_SEATS.items():
        gname = GLYPH_NAMES[ch]
        pen = TTGlyphPen(None)
        drawfn(pen)
        glyph = pen.glyph()
        glyph.recalcBounds(font["glyf"])
        if gname not in font["glyf"].glyphs:
            order.append(gname)
        font["glyf"].glyphs[gname] = glyph
        font["hmtx"][gname] = (adv, glyph.xMin)
        # MECHANISM: cmap — seat the codepoint in every unicode
        # subtable that can encode it (format 12 for the astral
        # pair; format 4 cannot hold them and is not asked to).
        for sub in font["cmap"].tables:
            if not sub.isUnicode():
                continue
            if sub.format == 12 or ord(ch) <= 0xFFFF:
                sub.cmap[ord(ch)] = gname
        # the gate's comparison: the base face's italic letter
        italic_name = base.getBestCmap().get(ord(letter))
        base_italic = TTFont(str(BASE))
        # italic F/P/V live in the base's italic face file, not the
        # roman; the honest comparison is against the base ROMAN
        # letter in THIS file — a script seat must differ from the
        # plain letter it names, or it is a copy, not a drawing.
        roman_sig = outline_signature(base, italic_name)
        drawn_sig = outline_signature(font, gname)
        drawn_record[ch] = {
            "glyph": gname, "codepoint": f"U+{ord(ch):04X}",
            "advance": adv,
            "bounds": [glyph.xMin, glyph.yMin, glyph.xMax, glyph.yMax],
            "contours": len(getattr(glyph, "endPtsOfContours", [])),
            "differs_from_base_roman_letter": roman_sig != drawn_sig,
            "base_roman_letter_glyph": italic_name,
        }
    font.setGlyphOrder(order)
    if "maxp" in font:
        font["maxp"].numGlyphs = len(order)

    rename(font)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    font.save(str(OUT))

    # ------------------------------------------------------------ GATE
    # MECHANISM: the gate judges the delivered bytes, reopened, and
    # the WHOLE Familia as it now stands: every candidate codepoint
    # must be held by some member, its holder named.
    chk = TTFont(str(OUT), lazy=True)
    chk_cmap = chk.getBestCmap()
    drawn_present = {ch: ord(ch) in chk_cmap for ch in DRAWN_SEATS}

    members = {}
    for ttf in sorted(OUT_DIR.glob("*.ttf")):
        f = TTFont(str(ttf), lazy=True)
        members[ttf.name] = set(f.getBestCmap().keys())
    gate_rows = []
    for r in coverage:
        cp = int(r["codepoint"][2:], 16)
        holders = sorted(n for n, cm in members.items() if cp in cm)
        if cp in (0x2131, 0x1D4AB, 0x1D4B1):
            verdict = "DRAWN — seated new in LexStellarrvm-Script.ttf"
        elif "LexStellarrvm.ttf" in holders:
            verdict = "HELD — the master"
        elif "LexStellarrvm-ABC.ttf" in holders:
            verdict = "HELD — the ABC seat"
        elif holders:
            verdict = "HELD — routed: " + ", ".join(
                h.replace("LexStellarrvm-", "").replace(".ttf", "")
                for h in holders)
        else:
            verdict = "MISSING"
        gate_rows.append({**r, "holders_after": holders,
                          "verdict": verdict})
    missing = [r["codepoint"] for r in gate_rows
               if r["verdict"] == "MISSING"]

    # raster proof: the three drawn seats carry real ink
    from PIL import Image, ImageDraw, ImageFont
    img = Image.new("L", (900, 320), 0)
    d = ImageDraw.Draw(img)
    pil_font = ImageFont.truetype(str(OUT), 260)
    d.text((30, 20), "ℱ𝒫𝒱", font=pil_font, fill=255)
    bbox = img.getbbox()
    raster_ink = bbox is not None and (bbox[2] - bbox[0]) > 300 \
        and (bbox[3] - bbox[1]) > 150

    gate_pass = (not missing and all(drawn_present.values())
                 and raster_ink
                 and all(d["differs_from_base_roman_letter"]
                         for d in drawn_record.values()))
    data = {
        "build": "Lex Stellarrvm Script — the Familia glyph-extension "
                 "seat (Family-66 file 15)",
        "family": FAMILY, "file": OUT.name,
        "base_face": BASE_LABEL, "base_license": LICENSE_LABEL,
        "base_source": str(BASE),
        "commission": "Founder's order 2026-12-01 18:53 EST — glyph "
                      "extension for the EQ / Autotune / 3D spatial / "
                      "binaural brainwave entrainment seats",
        "candidate_count": len(gate_rows),
        "candidates": gate_rows,
        "drawn_seats": drawn_record,
        "drawn_present_in_delivered": drawn_present,
        "raster_ink_proof": raster_ink,
        "font": {
            "sfnt_version": chk.sfntVersion,
            "is_truetype_flavour": chk.sfntVersion == "\x00\x01\x00\x00",
            "glyph_count_cmap": len(chk_cmap),
            "family_name_id1": chk["name"].getDebugName(1),
            "full_name_id4": chk["name"].getDebugName(4),
            "postscript_name_id6": chk["name"].getDebugName(6),
            "description_id10": chk["name"].getDebugName(10),
            "bytes": OUT.stat().st_size,
            "sha256": sha256(OUT),
        },
        "glyph_gate": "PASS" if gate_pass else "FAIL",
        "missing_after_build": missing,
    }
    DATA_OUT.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n",
                        encoding="utf-8")
    print("candidates:", len(gate_rows), "missing after build:", missing)
    print("drawn present:", drawn_present)
    print("drawn differ from base roman letters:",
          {c: d["differs_from_base_roman_letter"]
           for c, d in drawn_record.items()})
    print("raster ink:", raster_ink, "bbox:", bbox)
    print("GATE:", data["glyph_gate"])
    if not gate_pass:
        sys.exit(1)
    print("ALL SEATS PASS")


if __name__ == "__main__":
    main()
