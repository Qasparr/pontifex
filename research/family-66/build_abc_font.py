#!/usr/bin/env python3
# =============================================================================
# 93 — build_abc_font.py
#
#   "Prove all things; hold fast that which is good."
#   — 1 Thessalonians 5:21
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Built I day of December, dies Martis, Sol in 9° 24' Sagittarius
# (249° 24' ecliptical), Luna in 13° 35' Virgo (163° 35' ecliptical),
# Moon 10 / Day 5 of 28, Anno V:xii e.n. (2026 e.v.)
# Method of Science, Aim of Religion.
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
#
# MECHANISM: builds the Familia's ABC notation seat — LexStellarrvm-ABC
#   .ttf — on the Familia master base (DejaVu Serif, the same stock the
#   master LexStellarrvm.ttf rides), renamed under the family precedent,
#   with eight purpose-drawn glyphs replacing the base outlines in the
#   master face's serif idiom: the three accidental operators ^ _ =,
#   the three music signs U+266D/U+266E/U+266F, the octave tick ', and
#   the barline |. Every other outline rides the base stock unchanged,
#   and the build says so in the font's own name ID 10 and in
#   ABC-BUILD-DATA.json. The gate then reopens the delivered bytes and
#   cmap-verifies the full ABC charset of the design brief (the 95
#   printable ASCII characters the abc standard v2.2 writes with, plus
#   the three music signs), verifies each drawn seat's outline differs
#   from the base stock it replaced, and raster-checks the flat sign's
#   counter.
# DOCTRINE: this is the ABC face's second striking. The first — v1,
#   hand-drawn entire in FontForge, 2026-11-15 — stands unaltered on
#   the house font shelf (~/workspace/templates/LexStellarrvm-ABC.ttf);
#   nothing here overwrites or retires it. What this seat adds is the
#   Familia seating itself (the Family-66 directory, the family gate
#   regime, the build record), a text register harmonised with the
#   master (v1 is a display face), a charset enumerated from the abc
#   standard itself, and notation signs drawn for this seat. A glyph
#   that must ride the base stock says STOCK in the record — never a
#   silent substitution.
#
# CONTENT TEST: Inputs — DejaVu Serif (the Familia master base, DejaVu
#   Fonts License); the charset table below, enumerated from the abc
#   standard v2.2 (abcnotation.com/wiki/abc:standard:v2.2). Processes —
#   rename, draw, gate. Outputs — LexStellarrvm-ABC.ttf seated in
#   fonts/lex-stellarrvm-family-66/, ABC-BUILD-DATA.json with the
#   charset table and the gate's verdicts. Tolerances — zero at the
#   gate: every charset codepoint present in the delivered cmap or
#   the build FAILS in print, codepoint named.
#
# 93 — Live, Love, and let Love, Live.
# =============================================================================

import hashlib
import json
import re
import site
import sys
from pathlib import Path

sys.path.insert(0, site.getusersitepackages())

from fontTools.ttLib import TTFont
from fontTools.pens.ttGlyphPen import TTGlyphPen

HOME = Path.home()
BASE = Path("/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf")
OUT_DIR = HOME / "workspace/pontifex/fonts/lex-stellarrvm-family-66"
OUT = OUT_DIR / "LexStellarrvm-ABC.ttf"
DATA_OUT = OUT_DIR / "ABC-BUILD-DATA.json"
V1 = HOME / "workspace/templates/LexStellarrvm-ABC.ttf"

FAMILY = "Lex Stellarrvm ABC"
BASE_LABEL = "DejaVu Serif"
LICENSE_LABEL = ("DejaVu Fonts License (Bitstream Vera terms; DejaVu "
                 "changes in the public domain)")
SAMPLE = "X:1 T:ABC C D E F G A B |: ^F _B =C c' C, z Z |]"

ABC_STANDARD = "The abc standard v2.2 (draft), abcnotation.com/wiki/abc:standard:v2.2"

# ---------------------------------------------------------------------
# THE CHARSET — enumerated from the abc standard v2.2 itself.
# MECHANISM: one row per character of the brief's charset: the 95
# printable ASCII characters (the standard, §1: abc "is written using
# characters — letters, digits and punctuation marks") plus the three
# music signs the notation names. Each row carries the character's ABC
# function with its standard section, the house note (the ABC bank's
# weighing, pontifex/pontifex/music.py), and the drawing decision.
# DOCTRINE: a character with no code role is printed as text-only —
# the table hides no passenger.
# ---------------------------------------------------------------------
NOTE_W = {"A": 1, "B": 2, "C": 3, "D": 4, "E": 5, "F": 6, "G": 7}
FIELDS = {
    "A": "A: area (deprecated in the standard; origin rides O:)",
    "B": "B: book", "C": "C: composer", "D": "D: discography",
    "F": "F: file URL", "G": "G: group", "H": "H: history",
    "I": "I: instruction (header, body, and inline)",
    "K": "K: key — last header field; carries the clef and "
         "transposition modifiers",
    "L": "L: unit note length", "M": "M: meter", "N": "N: notes",
    "O": "O: origin", "P": "P: parts", "Q": "Q: tempo",
    "R": "R: rhythm", "S": "S: source",
    "T": "T: tune title — second header field",
    "U": "U: user defined — assigns the redefinable symbols",
    "V": "V: voice", "W": "W: words (printed after the tune)",
    "X": "X: reference number — first header field",
    "Z": "Z: transcription",
    "m": "m: macro", "r": "r: remark", "s": "s: symbol line",
    "w": "w: words (lyrics aligned to the notes)",
}
REDEF = {"H": "!fermata!", "L": "!accent!", "M": "!lowermordent!",
         "O": "!coda!", "P": "!uppermordent!", "S": "!segno!",
         "T": "!trill!", "u": "!upbow!", "v": "!downbow!"}
STOCK = "STOCK — rides the base face's outline unchanged (stated, not hidden)"
STOCK_LETTER = ("STOCK — the master's letterform stands; this seat's work "
                "on the letters is the gate, not a redraw")
DRAWN = "DRAWN — purpose-cut at the desk for this seat (see build report §III)"


def row(ch, fn, ref, house, drawing):
    return {"char": ch, "codepoint": f"U+{ord(ch):04X}", "function": fn,
            "standard": ref, "house": house, "drawing": drawing}


def build_charset():
    rows = []
    punct = [
        (" ", "Separator — unspaced notes beam together; spacing is "
              "legibility, not sound", "§4.7",
         "No weight; the weighing parser skips it.", STOCK),
        ("!", "Decoration delimiter — !trill!, !fermata!, the dynamics "
              "!pppp!–!ffff!, !crescendo(! and kin", "§4.14",
         "Skipped by the weighing.", STOCK),
        ('"', "Annotation and chord-symbol quotes — \"Gm7\", \"^text\" "
              "above the staff", "§4.19",
         "Skipped by the weighing (the house parser strips inline "
         "fields; quoted text is instruction, not music).", STOCK),
        ("#", "Sharp sign inside key and mode names and text "
              "(K:F#m, K:C#)", "§3.1.14",
         "No weight of its own; the weighing's sharp is the ^ "
         "operator.", STOCK),
        ("%", "Comment to end of line; the %abc file marker", "§2.1, §2.2.5",
         "Comments are dropped before weighing.", STOCK),
        ("&", "Voice overlay operator — a second voice written into "
              "one staff", "§7.4",
         "Skipped by the weighing.", STOCK),
        ("'", "Octave tick — raises the note one octave per tick",
         "§4.1",
         "Octave marks are dropped by the weighing — pitch-class "
         "level, the letter not the frequency (CONSTRUCTED "
         "convention).", DRAWN),
        ("(", "Slur open; tuplet open — (3 is a triplet", "§4.11, §4.13",
         "Skipped by the weighing.", STOCK),
        (")", "Slur close", "§4.11",
         "Skipped by the weighing.", STOCK),
        ("*", "Lyric and symbol-line skip — one note passed with no "
              "syllable or symbol aligned", "§4.15, §5",
         "Skipped by the weighing.", STOCK),
        ("+", "Field continuation prefix (+:); the complex-meter "
              "numerator, M:(2+3+2)/8; legacy +decoration+ dialect "
              "(deprecated)", "§3.3, §3.1.6, §4.14",
         "Skipped by the weighing.", STOCK),
        (",", "Octave tick down — lowers the note one octave per comma",
         "§4.1",
         "Dropped by the weighing, as the raised tick is.",
         "STOCK — the base comma's ink already sits low and tailed: "
         "a comma IS the low tick, and a redraw would only imitate "
         "it. The raised tick is drawn; the low tick's stock form is "
         "kept, with the reasoning printed here."),
        ("-", "Tie — joins two notes of the same pitch", "§4.11",
         "Skipped by the weighing.", STOCK),
        (".", "Staccato mark; dotted bar line (.|); dotted slur and "
              "dotted tie", "§4.14, §4.8, §4.11",
         "Skipped by the weighing.", STOCK),
        ("/", "Note-length division — A/2, A/ (shorthand for A/2); "
              "the fractions of M:, L:, Q:", "§4.3",
         "Durations are ignored by the weighing (CONSTRUCTED "
         "convention).", STOCK),
        (":", "The field colon — every header field is letter + colon; "
              "the repeat dots of :| |: ::", "§3, §4.8",
         "Skipped by the weighing.", STOCK),
        (";", "Separator inside string fields (the O: origin "
              "hierarchy)", "§3.1.4",
         "Skipped by the weighing.", STOCK),
        ("<", "Broken rhythm — the previous note halved, the next "
              "dotted (<< doubles the cut); the diminuendo hairpin "
              "rides !<(!, not this character", "§4.4, §4.14",
         "Skipped by the weighing. Desk note: the founder's brief "
         "named > < as hairpins; in the standard they are "
         "broken-rhythm marks first, and the hairpins proper are "
         "decorations — printed here so the table teaches true.",
         STOCK),
        ("=", "Natural sign — cancels a sharp or flat before the note",
         "§4.2",
         "Accidental convention: natural +0 on the letter value "
         "(CONSTRUCTED).", DRAWN),
        (">", "Broken rhythm — the previous note dotted, the next "
              "halved (>> doubles it); the crescendo hairpin rides "
              "!>(! / !crescendo(!", "§4.4, §4.14",
         "Skipped by the weighing.", STOCK),
        ("?", "Text only — titles, lyrics, free text; no code role",
         "§2.2.3", "Skipped by the weighing.", STOCK),
        ("@", "Text only — e.g. the e-mail addresses of the Z: field",
         "§3.1.10", "Skipped by the weighing.", STOCK),
        ("[", "Chord open; inline-field open ([K:...]); variant-"
              "ending open ([1); thick-thin bar ([|)", "§4.17, §3.2, "
              "§4.9, §4.8",
         "Brackets are transparent to the weighing — chord tones "
         "are weighed in order (CONSTRUCTED convention).", STOCK),
        ("\\", "Continuation — suppresses the typeset line break in "
               "music code", "§2.2.6",
         "Skipped by the weighing.", STOCK),
        ("]", "Chord close; the thin-thick bar |]", "§4.17, §4.8",
         "Transparent to the weighing, as its open bracket is.",
         STOCK),
        ("^", "Sharp sign — raises the note a semitone (^^ double "
              "sharp)", "§4.2",
         "Accidental convention: sharp +1 on the letter value "
         "(CONSTRUCTED).", DRAWN),
        ("_", "Flat sign — lowers the note a semitone (__ double flat)",
         "§4.2",
         "Accidental convention: flat −1 on the letter value "
         "(CONSTRUCTED).", DRAWN),
        ("`", "Beaming legibility mark — ignored by programs, frees "
              "the eye inside a beam", "§4.7",
         "Skipped by the weighing.", STOCK),
        ("{", "Grace notes open — {GdGe}; {/ opens an acciaccatura",
         "§4.12", "Grace letters are weighed as letters by the "
         "house parser; the braces are transparent to it.", STOCK),
        ("|", "Bar line — and the stock of |] || [| |: :| ::",
         "§4.8", "Skipped by the weighing.", DRAWN),
        ("}", "Grace notes close", "§4.12",
         "Transparent to the weighing.", STOCK),
        ("~", "Irish roll (default U: ~ = !roll!); lyric syllable "
              "join in w: lines", "§4.14, §4.16, §5",
         "Skipped by the weighing.", STOCK),
        ("$", "Text and directive use — the I:linebreak $ marker",
         "§2.2.6", "Skipped by the weighing.", STOCK),
    ]
    for ch, fn, ref, house, drawing in punct:
        rows.append(row(ch, fn, ref, house, drawing))
    for d in "0123456789":
        rows.append(row(
            d, "Figures — note-length multipliers (A2, A12), tuplet "
               "counts ((3), measure-rest counts (Z4), header numbers "
               "(X:1, Q:1/4=120)", "§4.3, §4.13, §4.5, §3",
            "No weight — durations are ignored by the weighing "
            "(CONSTRUCTED convention).", STOCK))
    for L in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
        if L in NOTE_W:
            fn = (f"Note {L} — upper register, the ABC pitch letters "
                  f"C–B on the treble staff")
            if L in FIELDS:
                fn += f"; the same letter heads the {FIELDS[L]} field"
            rows.append(row(
                L, fn, "§4.1, §3.1",
                f"House weight {NOTE_W[L]} — Latin ordinal on the "
                f"letter name (ATTESTED values, pontifex/music.py "
                f"NOTE_VALUES); case folds, octave dropped.",
                STOCK_LETTER))
        else:
            if L in FIELDS:
                fn = f"Field letter — {FIELDS[L]}"
            elif "H" <= L <= "W":
                fn = ("Letter — heads no field in the standard's "
                      "table; redefinable symbol letter (H–W "
                      "assignable by U:)")
            else:
                fn = ("Letter — heads no field in the standard's "
                      "table; text role only (titles, lyrics, free "
                      "text)")
            if L in REDEF:
                fn += (f"; redefinable symbol letter, default "
                       f"U: {L} = {REDEF[L]}")
            if L == "X":
                fn += "; also the multi-measure invisible rest (X4)"
            rows.append(row(
                L, fn, "§3.1, §4.16" if (L in REDEF or "H" <= L <= "W")
                else "§3.1",
                "No pitch weight — the ABC bank weighs A–G only; "
                "every other letter weighs 0.", STOCK_LETTER))
    for L in "abcdefghijklmnopqrstuvwxyz":
        u = L.upper()
        if u in NOTE_W:
            rows.append(row(
                L, f"Note {L} — lower register, one octave above the "
                   f"capital {u}", "§4.1",
                f"House weight {NOTE_W[u]} — the letter's value; "
                f"case folds in the weighing.", STOCK_LETTER))
        elif L == "x":
            rows.append(row(
                L, "Invisible rest — silence that prints nothing",
                "§4.5", "Silence — skipped, not zeroed, as every "
                "rest is in the house parser.", STOCK_LETTER))
        elif L == "y":
            rows.append(row(
                L, "Spacer — carries decorations between notes",
                "§4.14", "Skipped by the weighing.", STOCK_LETTER))
        elif L == "z":
            rows.append(row(
                L, "Rest — printed silence, lengthened like a note "
                   "(z2, z4)", "§4.5",
                "Silence — skipped, not zeroed; the standing "
                "doctrine of the house parser.", STOCK_LETTER))
        else:
            if "h" <= L <= "w":
                fn = ("Redefinable symbol letter (h–w assignable "
                      "by U:)")
            else:
                fn = ("Letter — heads no field in the standard's "
                      "table; text role only (lyrics, free text)")
            if L in REDEF:
                fn += f"; default U: {L} = {REDEF[L]}"
            if L in FIELDS:
                fn += f"; also the {FIELDS[L]} field letter"
            rows.append(row(
                L, fn, "§4.16" + (", §3.1" if L in FIELDS else ""),
                "No pitch weight — weighs 0 in the ABC bank.",
                STOCK_LETTER))
    for ch, name, fn in (
            ("♭", "MUSIC FLAT SIGN",
             "The flat sign itself, for key signatures and text "
             "(K:Eb) where the sign, not the _ operator, is wanted"),
            ("♮", "MUSIC NATURAL SIGN",
             "The natural sign itself, for key signatures and text"),
            ("♯", "MUSIC SHARP SIGN",
             "The sharp sign itself, for key signatures and text "
             "(K:F# written with the sign)")):
        rows.append(row(
            ch, f"{name} — {fn}", "§3.1.14, §4.2",
            "No weight of its own; the weighing's accidentals are "
            "the ^ _ = operators.", DRAWN))
    rows.sort(key=lambda r: ord(r["char"]))
    return rows


CHARSET = build_charset()

# ---------------------------------------------------------------------
# THE DRAWN SEATS — eight glyphs cut for this seat.
# MECHANISM: coordinates on the base grid (UPM 2048; cap height 1493,
#   x-height 1063, measured from the base H and x). Each drawing is a
#   set of contours through a TTGlyphPen; rects and polygons, stems
#   matched to the master face's serif weight (~150 units). Advances
#   are set per seat and printed in the record.
# DOCTRINE: the drawn set is exactly the furniture ABC reads as
#   notation rather than text — the accidental operators and signs,
#   the raised octave tick, the barline. Everything else rides stock
#   and says so.
# ---------------------------------------------------------------------
def _area(pts):
    """MECHANISM: signed area of a polygon. DOCTRINE: TrueType outer
    contours wind clockwise (negative area, y-up); a contour wound
    the other way cancels the ink where it crosses a clockwise
    neighbour — the first proof strip showed the natural sign's
    bars notched out at its stems for exactly this reason. Every
    contour below is normalised by this measure, not by eye."""
    return sum(x0 * y1 - x1 * y0
               for (x0, y0), (x1, y1)
               in zip(pts, pts[1:] + pts[:1])) / 2.0


def _rect(pen, x0, y0, x1, y1):
    # MECHANISM: wound clockwise — up the left side, right along
    # the top, down the right side, left along the bottom.
    pen.moveTo((x0, y0)); pen.lineTo((x0, y1)); pen.lineTo((x1, y1))
    pen.lineTo((x1, y0)); pen.closePath()


def _poly(pen, pts, ccw=False):
    # MECHANISM: outer contours are forced clockwise; a counter
    # (ccw=True) is forced counter-clockwise, against its outer, so
    # the nonzero fill punches it through.
    if (_area(pts) > 0) != ccw:
        pts = pts[::-1]
    pen.moveTo(pts[0])
    for p in pts[1:]:
        pen.lineTo(p)
    pen.closePath()


def draw_sharp(pen):            # U+266F, advance 1080
    _rect(pen, 290, -60, 430, 1240)
    _rect(pen, 650, -60, 790, 1240)
    _poly(pen, [(40, 820), (1040, 1050), (1040, 880), (40, 650)])
    _poly(pen, [(40, 370), (1040, 600), (1040, 430), (40, 200)])


def draw_flat(pen):             # U+266D, advance 900
    _rect(pen, 90, -30, 230, 1300)
    # MECHANISM: bowl outer wound clockwise by _poly's measure; its
    # counter forced counter-clockwise (ccw=True), against the
    # outer, so the nonzero fill punches the counter through.
    _poly(pen, [(230, -30), (480, -30), (700, 90), (790, 280),
                (770, 470), (620, 640), (400, 660), (230, 560)])
    _poly(pen, [(330, 300), (430, 450), (600, 430), (640, 280),
                (560, 140), (400, 120)], ccw=True)


def draw_natural(pen):          # U+266E, advance 980
    _rect(pen, 70, 180, 210, 1300)
    _rect(pen, 700, -180, 840, 1120)
    _poly(pen, [(70, 880), (840, 1130), (840, 950), (70, 700)])
    _poly(pen, [(70, 330), (840, 580), (840, 400), (70, 150)])


def draw_caret(pen):            # ^ U+005E, advance 720
    _poly(pen, [(60, 300), (420, 1080), (780, 300), (640, 300),
                (420, 760), (200, 300)])


def draw_underscore(pen):       # _ U+005F, advance 720
    _rect(pen, 60, -200, 660, -60)


def draw_equal(pen):            # = U+003D, advance 760
    _rect(pen, 80, 620, 680, 760)
    _rect(pen, 80, 300, 680, 440)


def draw_tick(pen):             # ' U+0027, advance kept 563
    _poly(pen, [(150, 1520), (470, 1520), (330, 900), (120, 900)])


def draw_bar(pen):              # | U+007C, advance kept 690
    _rect(pen, 280, -260, 410, 1560)


DRAWN_SEATS = {
    "^": (draw_caret, 720), "_": (draw_underscore, 720),
    "=": (draw_equal, 760), "'": (draw_tick, None),
    "|": (draw_bar, None),
    "♭": (draw_flat, 900), "♮": (draw_natural, 980),
    "♯": (draw_sharp, 1080),
}


def sha256(path):
    """MECHANISM: stream the file through SHA-256. DOCTRINE: the
    delivered font carries its hash in the record, as the Family-66
    record carries its thirteen."""
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def ps_name(family):
    """MECHANISM: PostScript name — family stripped of spaces,
    suffixed -Regular. DOCTRINE: the PS name is an identifier; house
    orthography tolerates no ornament in it."""
    return re.sub(r"[^A-Za-z0-9]", "", family) + "-Regular"


def rename(font):
    """MECHANISM: the family precedent's rename, adapted to this
    seat: the base copyright and license are preserved and appended
    to, and ID 10 prints the composition in plain words — what this
    file is, what it was, which glyphs were drawn, which ride stock.
    DOCTRINE: the file testifies about itself wherever it travels."""
    table = font["name"]
    orig_copy = table.getDebugName(0) or ""
    composition = (
        "Lex Stellarrvm Family-66 house edition — the ABC notation "
        "seat. Composition: renamed copy of DejaVu Serif (the "
        "Familia master base) with eight purpose-drawn glyphs "
        "replacing the base outlines — U+005E circumflex (the ABC "
        "sharp operator), U+005F underscore (flat operator), U+003D "
        "equals (natural operator), U+266D MUSIC FLAT SIGN, U+266E "
        "MUSIC NATURAL SIGN, U+266F MUSIC SHARP SIGN, U+0027 "
        "apostrophe (octave tick), U+007C vertical line (barline) — "
        "drawn at the desk in the master face's serif idiom; all "
        "other outlines unchanged from the base face. Base license: "
        "DejaVu Fonts License (Bitstream Vera terms; DejaVu changes "
        "in the public domain). House architecture: Lex Stellarrvm "
        "Family-66, ABC seat struck 2026-12-01 as version 2.000 of "
        "the ABC face; the hand-drawn v1 of 2026-11-15 stands "
        "unaltered on the house font shelf (templates/).")
    for platform, enc, lang in ((3, 1, 0x409), (1, 0, 0)):
        table.setName(f"{orig_copy} House renamed edition: {FAMILY}.",
                      0, platform, enc, lang)
        table.setName(FAMILY, 1, platform, enc, lang)
        table.setName("Regular", 2, platform, enc, lang)
        table.setName(f"QSPR:{ps_name(FAMILY)}:2026-12-01;"
                      f"source face: {BASE_LABEL}", 3, platform, enc, lang)
        table.setName(f"{FAMILY} Regular", 4, platform, enc, lang)
        table.setName("Version 2.000; Lex Stellarrvm Family-66 ABC "
                      "seat; house build 2026-12-01; source face: "
                      "DejaVu Serif", 5, platform, enc, lang)
        table.setName(ps_name(FAMILY), 6, platform, enc, lang)
        table.setName(composition, 10, platform, enc, lang)
        table.setName("https://github.com/Qasparr/pontifex/tree/master/"
                      "fonts/lex-stellarrvm-family-66",
                      11, platform, enc, lang)
        table.setName(FAMILY, 16, platform, enc, lang)
        table.setName("Regular", 17, platform, enc, lang)
        table.setName(SAMPLE, 19, platform, enc, lang)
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
    """MECHANISM: a comparable fingerprint of a glyph's outline —
    its contour end-point indices and coordinate stream. DOCTRINE:
    the gate proves a drawn seat differs from the base stock by the
    outline itself, not by the builder's say-so."""
    g = font["glyf"][glyph_name]
    if g.isComposite():
        return ("composite", tuple(c.glyphName for c in g.components))
    coords, ends, _flags = g.getCoordinates(font["glyf"])
    return ("simple", tuple(ends), tuple(int(c) for p in coords for c in p))


def main():
    font = TTFont(str(BASE))
    base = TTFont(str(BASE))
    cmap0 = font.getBestCmap()

    # MECHANISM: component audit first — if another glyph builds on
    # a seat we are about to redraw, the record must name it.
    targets = {}
    for ch, (fn, adv) in DRAWN_SEATS.items():
        targets[ch] = cmap0[ord(ch)]
    component_users = {name: [] for name in targets.values()}
    for gname, g in font["glyf"].glyphs.items():
        for c in getattr(g, "components", []):
            if c.glyphName in component_users:
                component_users[c.glyphName].append(gname)

    drawn_record = {}
    for ch, (drawfn, adv) in DRAWN_SEATS.items():
        gname = targets[ch]
        before = outline_signature(base, gname)
        pen = TTGlyphPen(None)
        drawfn(pen)
        glyph = pen.glyph()
        font["glyf"].glyphs[gname] = glyph
        glyph.recalcBounds(font["glyf"])
        old_adv, old_lsb = font["hmtx"][gname]
        new_adv = adv if adv is not None else old_adv
        font["hmtx"][gname] = (new_adv, glyph.xMin)
        after = outline_signature(font, gname)
        drawn_record[ch] = {
            "glyph": gname, "codepoint": f"U+{ord(ch):04X}",
            "advance_before": old_adv, "advance_after": new_adv,
            "bounds": [glyph.xMin, glyph.yMin, glyph.xMax, glyph.yMax],
            "outline_differs_from_base": before != after,
            "component_users_in_base": component_users[gname],
        }

    rename(font)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    font.save(str(OUT))

    # ------------------------------------------------------------ GATE
    # MECHANISM: the gate judges the delivered bytes, reopened —
    # never the font in memory. Three proofs: cmap presence for the
    # whole charset; drawn outlines differ from base; the flat's
    # counter punched through (raster check).
    chk = TTFont(str(OUT), lazy=True)
    cmap = chk.getBestCmap()
    gate_rows = []
    for r in CHARSET:
        present = ord(r["char"]) in cmap
        gate_rows.append({**r, "present": present})
    missing = [r["codepoint"] + " " + r["char"] for r in gate_rows
               if not r["present"]]

    from PIL import Image, ImageDraw, ImageFont
    img = Image.new("L", (300, 300), 0)
    d = ImageDraw.Draw(img)
    pil_font = ImageFont.truetype(str(OUT), 240)
    d.text((20, 10), "♭", font=pil_font, fill=255)
    px = img.load()
    # MECHANISM: probe the bowl's heart (right-centre of the glyph's
    # ink box). Ink there means the counter filled in — a blob, not
    # a flat sign.
    bbox = img.getbbox()
    cx = bbox[0] + int(0.62 * (bbox[2] - bbox[0]))
    cy = bbox[1] + int(0.78 * (bbox[3] - bbox[1]))
    window = [px[x, y] for x in range(cx - 6, cx + 7)
              for y in range(cy - 6, cy + 7)]
    flat_counter_open = min(window) == 0

    v1_info = {}
    if V1.exists():
        v1f = TTFont(str(V1), lazy=True)
        v1_info = {"file": str(V1), "bytes": V1.stat().st_size,
                   "sha256": sha256(V1),
                   "glyphs_maxp": v1f["maxp"].numGlyphs,
                   "cmap_codepoints": len(v1f.getBestCmap()),
                   "family_id1": v1f["name"].getDebugName(1),
                   "style_id2": v1f["name"].getDebugName(2)}

    data = {
        "build": "Lex Stellarrvm ABC — the Familia notation seat (v2)",
        "family": FAMILY, "file": OUT.name,
        "base_face": BASE_LABEL, "base_license": LICENSE_LABEL,
        "base_source": str(BASE),
        "abc_standard": ABC_STANDARD,
        "charset_count": len(CHARSET),
        "charset": gate_rows,
        "drawn_seats": drawn_record,
        "flat_counter_open": flat_counter_open,
        "v1_of_record": v1_info,
        "font": {
            "sfnt_version": chk.sfntVersion,
            "is_truetype_flavour": chk.sfntVersion == "\x00\x01\x00\x00",
            "glyph_count_cmap": len(cmap),
            "family_name_id1": chk["name"].getDebugName(1),
            "full_name_id4": chk["name"].getDebugName(4),
            "postscript_name_id6": chk["name"].getDebugName(6),
            "description_id10": chk["name"].getDebugName(10),
            "bytes": OUT.stat().st_size,
            "sha256": sha256(OUT),
        },
        "glyph_gate": "PASS" if not missing and flat_counter_open
                      and all(d["outline_differs_from_base"]
                              for d in drawn_record.values())
                      else "FAIL",
        "missing": missing,
    }
    DATA_OUT.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n",
                        encoding="utf-8")
    print("charset:", len(CHARSET), "missing:", missing)
    print("flat counter open:", flat_counter_open)
    print("drawn differ:", {c: d["outline_differs_from_base"]
                            for c, d in drawn_record.items()})
    print("component users:", {c: d["component_users_in_base"]
                               for c, d in drawn_record.items()
                               if d["component_users_in_base"]})
    print("GATE:", data["glyph_gate"])
    if data["glyph_gate"] != "PASS":
        sys.exit(1)
    print("ALL SEATS PASS")


if __name__ == "__main__":
    main()
