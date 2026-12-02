#!/usr/bin/env python3
# =============================================================================
# 93 — build_manus_font.py
#
#   "Prove all things; hold fast that which is good."
#   — 1 Thessalonians 5:21
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Built I day of December, dies Martis, Sol in 9° 28' Sagittarius
# (249° 28' ecliptical), Luna in 19° 06' Virgo (169° 06' ecliptical),
# Moon 10 / Day 5 of 28, Anno V:xii e.n. (2026 e.v.)
# Method of Science, Aim of Religion.
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
#
# MECHANISM: builds the Familia's hand-glyph seat — LexStellarrvm-
#   Manus.ttf, the Family-66's sixteenth file — on the Familia
#   master base (DejaVu Serif), renamed under the family precedent,
#   with SIXTY purpose-drawn hand pictograms seated new in the
#   Private Use Area (U+E000..U+E03B): the ASL manual alphabet's 26
#   handshapes, the six yoga/dhyana mudra seals of the 66-Seam
#   Scan's mudra map, and the 28 asamyuta hastas of the Abhinaya
#   Darpana in the scan's order. Every gesture's defining
#   configuration is taken from the scan's own sourced record
#   (research/66-seam-scan/check5-sources-A.md, check5-sources-B.md,
#   sign_carrier.json, check5_results.json) — no gesture enters
#   without that record behind it, and none is invented at the desk.
#   Semaphore is REFUSED, in print: its letters are paired-arm body
#   positions, not hand configurations, and a font of hand glyphs
#   does not seat them by reduction.
# DOCTRINE: the founder's order (2026-12-01 19:47 EST): "Then add
#   those to the hand glyph Lex Stellarrvm Familia. ttf develop the
#   files with the plates." The font carries the SIGNS; the
#   attestation stays where it lives — the scan's sourced map. The
#   Da Vinci-manner plates struck the same day are the build's
#   DESIGN plates (art, labelled art); the font's glyphs are drawn
#   at the desk from the sourced configurations, and the specimen
#   sets the glyphs themselves. The two kinds are never confused.
#   The PUA is chosen because these signs hold no Unicode seats:
#   the Familia does not squat on unassigned standard codepoints,
#   and the map is published entire in the build report so any
#   reader can lift it. Drawing convention, printed not hidden:
#   the right hand, palm to the reader as the signer sees their
#   own palm — thumb at the reader's left.
#
# CONTENT TEST: Inputs — DejaVu Serif (the Familia master base,
#   DejaVu Fonts License); the gesture register of record in
#   research/66-seam-scan/ (sources A/B, sign_carrier.json,
#   check5_results.json). Processes — rename; sixty hand
#   pictograms drawn as ink tubes on the base grid from a parametric
#   hand kit whose every configuration traces to a sourced gloss;
#   gate. Outputs — LexStellarrvm-Manus.ttf seated in
#   fonts/lex-stellarrvm-family-66/, MANUS-BUILD-DATA.json with the
#   full register, codepoint map, fingerprints and gate verdicts.
#   Tolerances — zero at the gate: every register entry ends
#   SEATED in the delivered cmap with a unique outline fingerprint
#   and real raster ink, REFUSED with its reason printed, or
#   COLLIDED with its coordinate — or the build FAILS in print.
#   The fifteen prior Familia files are not rewritten.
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
from fontTools.pens.ttGlyphPen import TTGlyphPen

HOME = Path.home()
BASE = Path("/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf")
OUT_DIR = HOME / "workspace/pontifex/fonts/lex-stellarrvm-family-66"
OUT = OUT_DIR / "LexStellarrvm-Manus.ttf"
DATA_OUT = OUT_DIR / "MANUS-BUILD-DATA.json"

FAMILY = "Lex Stellarrvm Manvs"
FILE_LABEL = "LexStellarrvm-Manus.ttf"
BASE_LABEL = "DejaVu Serif"
LICENSE_LABEL = ("DejaVu Fonts License (Bitstream Vera terms; DejaVu "
                 "changes in the public domain)")
ADVANCE = 1900

# ---------------------------------------------------------------------
# THE REGISTER — sixty gestures, each with its source coordinate in
#   the scan's record and its tier. Order IS the codepoint map:
#   U+E000.. in register order (ASL A-Z; the six seals; the 28
#   hastas in Abhinaya Darpana order).
# ---------------------------------------------------------------------
ASL_SRC = ("check5-sources-B.md Part 1 + sign_carrier.json — the "
           "alphabet attested entire as a system (Padden & Gunsauls "
           "2003; Borstell 2024)")
ASL_ICON = {  # picturing attestation per letter, from sources-B 1(a)
    "C": "picturing ATTESTED — all sources",
    "I": "picturing ATTESTED — >=2 sources",
    "O": "picturing ATTESTED — >=2 sources",
    "V": "picturing ATTESTED — >=2 sources",
    "W": "picturing ATTESTED — >=2 sources",
    "L": "picturing ATTESTED — >=2 sources",
    "J": "tracing icon ATTESTED — >=2 sources",
    "Z": "tracing icon ATTESTED — >=2 sources",
    "Y": "picturing rated — 1 source (weak)",
}
SEAL_SRC = "check5-sources-A.md §2.2 [Y1][Y2][Y3]"
HASTA_SRC = "check5-sources-A.md §2.1 (the Abhinaya Darpana verse [H1])"

REGISTER = []  # (slug, gesture, set, source, tier, gloss, builder key)


def _asl(letter):
    tier = ("ATTESTED as a letter of the system; " +
            ASL_ICON.get(letter,
                         "handshape arbitrary per the scholarly "
                         "consensus (Padden & Gunsauls 2003)"))
    REGISTER.append((f"asl{letter}", f"ASL {letter}", "ASL manual "
                     "alphabet", ASL_SRC, tier,
                     "the letter's handshape in the attested system",
                     f"asl_{letter}"))


for _L in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
    _asl(_L)

_SEALS = [
    ("jnana", "Jñāna mudrā", "jnana",
     "Tip of index on tip of thumb, other fingers relaxed, palms "
     "DOWN on the knees [Y1] — drawn inverted, its circle at the "
     "foot, against cin's upright seat"),
    ("cin", "Cin mudrā", "cin",
     "The same thumb-index circle, palms UP [Y1] — drawn upright"),
    ("anjali", "Añjali mudrā", "anjali",
     "Palms pressed together in front of the chest [Y1][Y3][H4] — "
     "drawn as two joined palms with the centre seam"),
    ("dhyana", "Dhyāna mudrā", "dhyana",
     "Both hands palms-up in the lap, one resting on the other, "
     "thumb tips lightly touching, the hands forming a triangle "
     "[Y2][Y3] — drawn as the lap bowl with the thumb triangle"),
    ("bhumisparsa", "Bhūmisparśa mudrā", "bhumisparsa",
     "Right fingertips reach down to touch the ground, left hand "
     "in the lap [Y2] — drawn as the descending right hand beside "
     "the lap hand"),
    ("abhaya", "Abhaya mudrā", "abhaya",
     "Raised open palm facing out — fearlessness [Y2] — drawn with "
     "a forearm stub, the compositional mark that parts it from "
     "ardhacandra at the glyph seat"),
]
for _slug, _name, _key, _gloss in _SEALS:
    REGISTER.append((_slug, _name, "Yoga / dhyana mudra seals",
                     SEAL_SRC,
                     "ATTESTED (name and seat) · DESCRIBED "
                     "(configuration gloss)", _gloss, _key))

_HASTAS = [
    ("pataka", "Patāka", "[H1][H2][H3]",
     "Fingers extended and held together, thumb bent to lie "
     "against the fingers"),
    ("tripataka", "Tripatāka", "[H1][H2][H3]",
     "Patāka with the ring finger bent"),
    ("ardhapataka", "Ardhapatāka", "[H1][H2][H3]",
     "Tripatāka with the little finger also bent down"),
    ("kartarimukha", "Kartarīmukha", "[H1][H2][H3]",
     "Ardhapatāka with index and little finger outspread (the "
     "[H2] variant — index split behind the middle — recorded in "
     "the scan, not drawn)"),
    ("mayura", "Mayūra", "[H1][H3][H4]",
     "Ring finger joined to the thumb tip, other fingers extended"),
    ("ardhacandra", "Ardhacandra", "[H1][H3]",
     "Patāka with the thumb stretched out"),
    ("arala", "Arāla", "[H3]",
     "Index finger curved, other fingers raised"),
    ("sukatunda", "Śukatuṇḍa", "[H3]",
     "Arāla with the ring finger bent"),
    ("musti", "Muṣṭi", "[H3]",
     "Closed fist, thumb over the fingers"),
    ("sikhara", "Śikhara", "[H3][H4]",
     "Fist with the thumb raised, pointing up"),
    ("kapittha", "Kapittha", "[H3]",
     "Śikhara with the index finger bent onto the thumb"),
    ("katakamukha", "Kaṭakāmukha", "[H3]",
     "Index and middle fingers meet the thumb"),
    ("suci", "Sūcī", "[H3][H5]",
     "Kaṭakāmukha with the index finger pointing up"),
    ("candrakala", "Candrakalā", "[H3]",
     "Sūcī with the thumb released"),
    ("padmakosa", "Padmakośa", "[H3]",
     "Fingers spread and curved, as if holding a ball"),
    ("sarpasirsa", "Sarpaśīrṣa", "[H3]",
     "Fingers together, palm slightly hollowed"),
    ("mrgasirsa", "Mṛgaśīrṣa", "[H3]",
     "Sarpaśīrṣa with thumb and little finger raised"),
    ("simhamukha", "Siṁhamukha", "[H3]",
     "Middle and ring fingers touch the thumb"),
    ("kangula", "Kāṅgūla", "[H3][H5]",
     "Padmakośa with the ring finger bent"),
    ("alapadma", "Alapadma", "[H3][H4]",
     "All fingers spread and fanned out, each turned a little "
     "more than the last"),
    ("catura", "Catura", "[H3]",
     "Four fingers straight, thumb tucked near their base"),
    ("bhramara", "Bhramara", "[H3]",
     "Middle finger touches the thumb, index bent"),
    ("hamsasya", "Haṁsāsya", "[H3]",
     "Thumb and index tips touch, other fingers straight"),
    ("hamsapaksa", "Haṁsapakṣa", "[H3]",
     "Three fingers straight, little finger raised"),
    ("sandamsa", "Sandaṁśa", "[H1][H3]",
     "Padmakośa fingertips pinching — opening and closing (the "
     "movement's held instant)"),
    ("mukula", "Mukula", "[H3]",
     "All five fingertips touching — the bud"),
    ("tamracuda", "Tāmracūḍa", "[H3]",
     "Fist with the index finger hooked"),
    ("trisula", "Triśūla", "[H3]",
     "Three middle fingers up, thumb and little finger bent"),
]
for _slug, _name, _keys, _gloss in _HASTAS:
    REGISTER.append((_slug, _name, "Asamyuta hastas (Abhinaya "
                     "Darpana)", f"{HASTA_SRC} {_keys}",
                     "ATTESTED (name, order, spelling) · DESCRIBED "
                     "(handshape gloss)", _gloss, _slug))

REFUSALS = [
    {"seat": "Semaphore (the flag alphabet entire)",
     "verdict": "REFUSED",
     "reason": "Its letters are paired-arm BODY positions (check5-"
               "sources-B.md §1(d): letters spelled by the positions "
               "of two hand-held flags). They do not reduce to hand "
               "configurations; a font of hand glyphs does not seat "
               "them by reduction. No codepoint assigned."},
    {"seat": "The martial written registers (kata / poomsae names)",
     "verdict": "NOT A GLYPH SET",
     "reason": "The scan seats them as written NAME registers, not "
               "handshape systems (check5-sources-A.md Part 3, its "
               "own framing). Their plate (Plate IV) rides as a "
               "design plate; no glyphs drawn."},
    {"seat": "The street registers",
     "verdict": "NOT A GLYPH SET",
     "reason": "Documentary register of names and derivations "
               "(check5-sources-B.md Part 2). Where a documented "
               "sign is fingerspelling-derived, the ASL seats "
               "already carry it; the emblem signs carry no sourced "
               "handshape table in the scan's record to draw from. "
               "No glyphs drawn, none invented."},
    {"seat": "BSL two-handed alphabet",
     "verdict": "NOT SEATED",
     "reason": "Attested in the scan's record as a system (sources-B "
               "§1(c)) but as a TWO-handed alphabet unrelated to "
               "ASL's; the commissioned register is the one-handed "
               "field as drawn on Plate II. Recorded here so its "
               "absence is a decision in print, not a drop."},
]

# ---------------------------------------------------------------------
# THE DRAWING KIT — a parametric hand. MECHANISM: every element is
#   an ink TUBE (a capsule outline with its counter) or a FRAME (a
#   rounded-rect ring), composed on the base grid (UPM 2048). A
#   glyph is a list of (points, is_hole) contours; winding is
#   normalised at emission (outer clockwise, holes counter-).
# ---------------------------------------------------------------------


def _area(pts):
    return sum(x0 * y1 - x1 * y0
               for (x0, y0), (x1, y1)
               in zip(pts, pts[1:] + pts[:1])) / 2.0


def _bez(p0, p1, p2, p3, n=28):
    pts = []
    for i in range(n + 1):
        t = i / n
        u = 1 - t
        pts.append((u**3 * p0[0] + 3 * u * u * t * p1[0]
                    + 3 * u * t * t * p2[0] + t**3 * p3[0],
                    u**3 * p0[1] + 3 * u * u * t * p1[1]
                    + 3 * u * t * t * p2[1] + t**3 * p3[1]))
    return pts


def _clean(pts):
    out = []
    for p in pts:
        if not out or abs(p[0] - out[-1][0]) > 0.5 \
                or abs(p[1] - out[-1][1]) > 0.5:
            out.append((float(p[0]), float(p[1])))
    return out


def _arc_angles(a0, amid, a1, n):
    """Angles walking a0 -> amid -> a1 the short way through amid."""
    def unwrap(a, ref):
        while a - ref > math.pi:
            a -= 2 * math.pi
        while a - ref < -math.pi:
            a += 2 * math.pi
        return a
    amid = unwrap(amid, a0)
    a1 = unwrap(a1, amid)
    total = a1 - a0
    return [a0 + total * (i / n) for i in range(n + 1)]


def _capsule(pts, r):
    """The closed outline of a capsule around a centreline."""
    n = len(pts)
    left, right = [], []
    for i, (x, y) in enumerate(pts):
        xa, ya = pts[max(0, i - 1)]
        xb, yb = pts[min(n - 1, i + 1)]
        dx, dy = xb - xa, yb - ya
        L = math.hypot(dx, dy) or 1.0
        nx, ny = -dy / L, dx / L
        left.append((x + nx * r, y + ny * r))
        right.append((x - nx * r, y - ny * r))
    # end cap: around pts[-1], from left normal through travel dir
    dx, dy = pts[-1][0] - pts[-2][0], pts[-1][1] - pts[-2][1]
    L = math.hypot(dx, dy) or 1.0
    a_dir = math.atan2(dy / L, dx / L)
    a_l = math.atan2(left[-1][1] - pts[-1][1], left[-1][0] - pts[-1][0])
    a_r = math.atan2(right[-1][1] - pts[-1][1],
                     right[-1][0] - pts[-1][0])
    cap_e = [(pts[-1][0] + r * math.cos(a), pts[-1][1] + r * math.sin(a))
             for a in _arc_angles(a_l, a_dir, a_r, 8)]
    dx, dy = pts[1][0] - pts[0][0], pts[1][1] - pts[0][1]
    L = math.hypot(dx, dy) or 1.0
    a_back = math.atan2(-dy / L, -dx / L)
    a_l0 = math.atan2(left[0][1] - pts[0][1], left[0][0] - pts[0][0])
    a_r0 = math.atan2(right[0][1] - pts[0][1], right[0][0] - pts[0][0])
    cap_s = [(pts[0][0] + r * math.cos(a), pts[0][1] + r * math.sin(a))
             for a in _arc_angles(a_r0, a_back, a_l0, 8)]
    return _clean(left + cap_e + right[::-1] + cap_s)


def tube(C, pts, r, ink, solid=False):
    pts = _clean(pts)
    C.append((_capsule(pts, r), False))
    if not solid and r - ink >= 16:
        C.append((_capsule(pts, r - ink), True))


def _rrect(cx, cy, w, h, rad, n=6):
    pts = []
    for (ccx, ccy, a0) in ((cx + w / 2 - rad, cy + h / 2 - rad, 0),
                           (cx - w / 2 + rad, cy + h / 2 - rad, 90),
                           (cx - w / 2 + rad, cy - h / 2 + rad, 180),
                           (cx + w / 2 - rad, cy - h / 2 + rad, 270)):
        for i in range(n + 1):
            a = math.radians(a0 + 90 * (i / n))
            pts.append((ccx + rad * math.cos(a),
                        ccy + rad * math.sin(a)))
    return _clean(pts)


def frame(C, cx, cy, w, h, rad, ink):
    C.append((_rrect(cx, cy, w, h, rad), False))
    C.append((_rrect(cx, cy, w - 2 * ink, h - 2 * ink,
                     max(24, rad - ink)), True))


def ring(C, cx, cy, r, ink, n=56):
    C.append(([(cx + r * math.cos(2 * math.pi * i / n),
                cy + r * math.sin(2 * math.pi * i / n))
               for i in range(n)], False))
    ri = r - ink
    C.append(([(cx + ri * math.cos(2 * math.pi * i / n),
                cy + ri * math.sin(2 * math.pi * i / n))
               for i in range(n)], True))


def arc_tube(C, cx, cy, r, a0deg, a1deg, tube_r, ink):
    n = 64
    pts = [(cx + r * math.cos(math.radians(a0deg + (a1deg - a0deg)
                                           * i / n)),
            cy + r * math.sin(math.radians(a0deg + (a1deg - a0deg)
                                           * i / n)))
           for i in range(n + 1)]
    tube(C, pts, tube_r, ink)


def rotate180(C, cx=950, cy=820):
    return [([(2 * cx - x, 2 * cy - y) for (x, y) in pts], hole)
            for (pts, hole) in C]


def rotate90cw(C, cx=950, cy=820):
    """A quarter turn clockwise (in y-up space): a right-pointing
    form comes to point down — the G -> Q relation."""
    return [([(cx + (y - cy), cy - (x - cx)) for (x, y) in pts], hole)
            for (pts, hole) in C]


# --- the hand's fixed seats (base grid) -------------------------------
OPEN_PALM = dict(cx=940, cy=560, w=700, h=780, rad=200)
FIST_PALM = dict(cx=940, cy=520, w=720, h=700, rad=170)
ROOTX = {"I": 722, "M": 892, "R": 1062, "P": 1218}
LENS = {"I": 590, "M": 670, "R": 615, "P": 465}
FAN = {"I": -4, "M": 0, "R": 4, "P": 9}
SPREAD = {"I": -16, "M": -5, "R": 7, "P": 19}
THUMB_ROOT = (612, 430)
FR, FINK = 82, 48      # finger tube radius / ink
TR, TINK = 78, 48      # thumb tube radius / ink


def _dirv(ang):
    a = math.radians(ang)
    return (math.sin(a), math.cos(a))


def finger(C, name, state, root_y=950):
    """state: ('up',) ('up',ang,scale) ('spread',) ('hook',)
    ('bend',) ('fold',) ('curl',) ('curve',(tx,ty))
    ('cup',pull) — drawn from the finger's root on the palm top
    (root_y = the palm variant's top edge)."""
    root = (ROOTX[name], root_y)
    L = LENS[name]
    fan = FAN[name]
    kind = state[0]
    if kind == "up":
        ang = state[1] if len(state) > 1 else fan
        sc = state[2] if len(state) > 2 else 1.0
        d = _dirv(ang)
        pts = [root, (root[0] + d[0] * L * sc, root[1] + d[1] * L * sc)]
    elif kind == "spread":
        d = _dirv(SPREAD[name])
        pts = [root, (root[0] + d[0] * L, root[1] + d[1] * L)]
    elif kind == "hook":
        d = _dirv(fan)
        pts = _bez(root,
                   (root[0] + d[0] * L * 0.62, root[1] + d[1] * L * 0.62),
                   (root[0] + d[0] * L * 0.98, root[1] + d[1] * L * 0.70),
                   (root[0] + d[0] * L * 0.60, root[1] + L * 0.52))
    elif kind == "bend":
        d = _dirv(fan)
        pts = _bez(root,
                   (root[0] + d[0] * L * 0.52, root[1] + d[1] * L * 0.52),
                   (root[0] + d[0] * L * 0.50 + 40, root[1] + L * 0.34),
                   (root[0] + 44, root[1] + 96))
    elif kind == "curl":
        d = _dirv(fan)
        pts = _bez(root,
                   (root[0] + d[0] * L * 0.42, root[1] + d[1] * L * 0.42),
                   (root[0] + d[0] * L * 0.48, root[1] + L * 0.24),
                   (root[0] + d[0] * L * 0.20, root[1] + 150))
    elif kind == "fold":
        pts = [root, (root[0] + 8, root[1] - 330)]
        tube(C, pts, FR, FINK)
        return
    elif kind == "curve":
        t = state[1]
        d = _dirv(fan)
        pts = _bez(root,
                   (root[0] + d[0] * L * 0.66, root[1] + d[1] * L * 0.66),
                   (t[0] - (t[0] - root[0]) * 0.22, t[1] + 66), t)
    elif kind == "point":
        # the beak approach: straighter than 'curve', tips TOUCH at
        # the target rather than closing a loop with the thumb
        t = state[1]
        d = _dirv(fan)
        mid = (root[0] + d[0] * L * 0.78, root[1] + d[1] * L * 0.78)
        mid = (mid[0] + (t[0] - mid[0]) * 0.30,
               mid[1] + (t[1] - mid[1]) * 0.30)
        pts = [root, mid, t]
    elif kind == "cup":
        pull = state[1]
        d = _dirv(fan)
        tip = (root[0] + d[0] * L * 0.92, root[1] + d[1] * L * 0.92)
        tip = (940 + (tip[0] - 940) * (1 - 0.30 * pull),
               tip[1] - 64 * pull)
        pts = _bez(root,
                   (root[0] + d[0] * L * 0.52, root[1] + d[1] * L * 0.52),
                   (root[0] + d[0] * L * 0.94, root[1] + d[1] * L * 0.94),
                   tip)
    else:
        raise ValueError(kind)
    tube(C, pts, FR, FINK)


def thumb(C, state):
    """state: ('out',) ('side',) ('across',y) ('front',) ('meet',T)
    ('tuck',) ('along',ty) ('base',) ('fold',) ('between',)"""
    r0 = THUMB_ROOT
    kind = state[0]
    if kind == "out":
        pts = [r0, (428, 768)]
    elif kind == "side":
        pts = [r0, (560, 852)]
    elif kind == "across":
        y = state[1]
        pts = _bez(r0, (820, y - 66), (1000, y - 20), (1152, y))
    elif kind == "front":
        pts = _bez((596, 596), (860, 622), (1080, 640), (1292, 656))
    elif kind == "meet":
        t = state[1]
        pts = _bez(r0, (520, 930), (560, 1010), t)
    elif kind == "tuck":
        pts = _bez(r0, (640, 700), (706, 838), (772, 908))
    elif kind == "along":
        ty = state[1]
        pts = _bez(r0, (598, 660), (636, ty - 90), (686, ty))
    elif kind == "base":
        pts = [r0, (716, 478)]
    elif kind == "fold":
        pts = _bez(r0, (618, 320), (644, 250), (672, 178))
    elif kind == "between":
        pts = _bez(r0, (676, 742), (792, 928), (888, 1036))
    else:
        raise ValueError(kind)
    tube(C, pts, TR, TINK)


def hand(C, palm="open", fingers=None, thmb=("out",)):
    """The standard one-hand composition: palm frame + four fingers
    + thumb. fingers maps I/M/R/P to finger() states; the fold
    state's top follows the palm variant."""
    P = OPEN_PALM if palm == "open" else FIST_PALM
    frame(C, P["cx"], P["cy"], P["w"], P["h"], P["rad"], 66)
    top = P["cy"] + P["h"] / 2 - 8
    fingers = fingers or {}
    for name in "IMRP":
        finger(C, name, fingers.get(name, ("up",)), root_y=top)
    thumb(C, thmb)


def fist_folds(C, names="IMRP", top=862):
    for name in names:
        finger(C, name, ("fold",), root_y=top)


def thumb_cup(C, tx=905, ty=1170):
    """The thumb curving in to the cup (padmakośa family)."""
    tube(C, _bez(THUMB_ROOT, (552, 812), (742, 1062), (tx, ty)),
         TR, TINK)


# ---------------------------------------------------------------------
# THE SIXTY BUILDERS — one per register entry, keyed as the register
#   keys them. Each draws into a fresh contour list C.
# ---------------------------------------------------------------------
FOLD = ("fold",)
UP = ("up",)


def _folds(*names):
    return {n: FOLD for n in names}


def b_asl_A(C):
    hand(C, "fist", _folds("I", "M", "R", "P"), ("side",))


def b_asl_B(C):
    hand(C, "open", {}, ("across", 470))


def b_asl_C(C):
    arc_tube(C, 930, 900, 470, 42, 318, 118, 76)
    frame(C, 745, 320, 300, 300, 120, 68)


def b_asl_D(C):
    hand(C, "open", {"M": ("curve", (905, 1075)),
                     "R": ("curve", (905, 1075)),
                     "P": ("curve", (905, 1075))},
         ("meet", (905, 1075)))


def b_asl_E(C):
    frame(C, FIST_PALM["cx"], FIST_PALM["cy"], FIST_PALM["w"],
          FIST_PALM["h"], FIST_PALM["rad"], 66)
    for n in "IMRP":
        finger(C, n, ("curl",), root_y=862)
    thumb(C, ("across", 560))


def b_asl_F(C):
    # F closes a round thumb-index CIRCLE — the loop is the letter's
    # defining shape, against hamsasya's pointed beak-touch
    hand(C, "open", {"I": ("curve", (812, 1128))},
         ("meet", (812, 1128)))


def _asl_G_form(C, two):
    frame(C, 880, 810, 600, 660, 170, 66)
    tube(C, [(1150, 980), (1740, 980)], FR, FINK)
    if two:
        tube(C, [(1150, 836), (1740, 836)], FR, FINK)
        tube(C, [(700, 560), (920, 560)], TR, TINK)
    else:
        tube(C, [(1140, 786), (1664, 786)], TR, TINK)
    for x in (700, 880, 1060):
        tube(C, [(x, 1132), (x + 6, 806)], FR, FINK)


def b_asl_G(C):
    _asl_G_form(C, False)


def b_asl_H(C):
    _asl_G_form(C, True)


def b_asl_I(C):
    hand(C, "fist", _folds("I", "M", "R"), ("across", 560))


def b_asl_J(C):
    b_asl_I(C)
    tube(C, _bez((1308, 1396), (1568, 1352), (1568, 1052),
                 (1348, 982)), 30, 30, solid=True)


def b_asl_K(C):
    hand(C, "open", {"I": ("up", -14), "M": ("up", 14),
                     "R": FOLD, "P": FOLD}, ("between",))


def b_asl_L(C):
    hand(C, "open", _folds("M", "R", "P"), ("out",))


def _fist_tip_arc(C, x0, x1):
    frame(C, FIST_PALM["cx"], FIST_PALM["cy"], FIST_PALM["w"],
          FIST_PALM["h"], FIST_PALM["rad"], 66)
    tube(C, _bez((x0, 706), ((x0 + x1) / 2, 648), ((x0 + x1) / 2, 648),
                 (x1, 706)), 58, 42)


def b_asl_M(C):
    _fist_tip_arc(C, 748, 1132)
    fist_folds(C, "IMR")
    thumb(C, ("base",))


def b_asl_N(C):
    _fist_tip_arc(C, 792, 1148)
    fist_folds(C, "IM")
    thumb(C, ("base",))


def b_asl_O(C):
    ring(C, 940, 980, 400, 84)
    frame(C, 940, 330, 330, 420, 120, 72)


def b_asl_P(C):
    C2 = []
    b_asl_K(C2)
    C.extend(rotate180(C2))


def b_asl_Q(C):
    # Q is G turned to point DOWN — a quarter turn, not a half:
    # the half turn seats the fingers sideways, and the first
    # strike's proof sheet showed it; corrected here, in the open
    C2 = []
    b_asl_G(C2)
    C.extend(rotate90cw(C2))


def b_asl_R(C):
    hand(C, "open", {"I": ("up", 13), "M": ("up", -13),
                     "R": FOLD, "P": FOLD}, ("across", 470))


def b_asl_S(C):
    hand(C, "fist", _folds("I", "M", "R", "P"), ("front",))


def b_asl_T(C):
    hand(C, "fist", _folds("I", "M", "R", "P"), ("base",))
    tube(C, [(807, 928), (807, 1152)], 66, 44)


def b_asl_U(C):
    hand(C, "open", {"I": ("up", -2), "M": ("up", 2),
                     "R": FOLD, "P": FOLD}, ("across", 470))


def b_asl_V(C):
    hand(C, "open", {"I": ("up", -16), "M": ("up", 16),
                     "R": FOLD, "P": FOLD}, ("across", 470))


def b_asl_W(C):
    hand(C, "open", {"I": ("spread",), "M": ("spread",),
                     "R": ("spread",), "P": FOLD}, ("across", 470))


def b_asl_X(C):
    hand(C, "open", {"I": ("hook",), "M": FOLD, "R": FOLD,
                     "P": FOLD}, ("across", 560))


def b_asl_Y(C):
    hand(C, "open", {"I": FOLD, "M": FOLD, "R": FOLD,
                     "P": ("up", 24)}, ("out",))


def b_asl_Z(C):
    hand(C, "open", _folds("M", "R", "P"), ("across", 470))
    tube(C, [(1360, 1560), (1625, 1560), (1360, 1295), (1625, 1295)],
         30, 30, solid=True)


# --- the six seals -----------------------------------------------------
def _cin_form(C):
    hand(C, "open", {"I": ("curve", (798, 1218)),
                     "M": ("up", 0, 0.92), "R": ("up", 4, 0.92),
                     "P": ("up", 9, 0.90)}, ("meet", (798, 1218)))


def b_cin(C):
    _cin_form(C)


def b_jnana(C):
    C2 = []
    _cin_form(C2)
    C.extend(rotate180(C2))


def b_anjali(C):
    frame(C, 950, 570, 620, 820, 160, 66)
    tube(C, [(950, 300), (950, 884)], 24, 24, solid=True)
    for x, ang, sc in ((700, -7, 0.82), (800, -4, 0.97),
                       (900, -1, 1.0), (1000, 1, 1.0),
                       (1100, 4, 0.97), (1200, 7, 0.82)):
        d = _dirv(ang)
        tube(C, [(x, 972), (x + d[0] * 520 * sc, 972 + d[1] * 520 * sc)],
             62, 40)
    tube(C, [(640, 420), (598, 762)], TR, TINK)
    tube(C, [(1260, 420), (1302, 762)], TR, TINK)


def b_dhyana(C):
    tube(C, _bez((330, 470), (600, 296), (760, 306), (950, 330)),
         120, 74)
    tube(C, _bez((1570, 470), (1300, 296), (1140, 306), (950, 330)),
         120, 74)
    tube(C, _bez((800, 348), (872, 430), (910, 470), (950, 524)),
         66, 44)
    tube(C, _bez((1100, 348), (1028, 430), (990, 470), (950, 524)),
         66, 44)
    tube(C, _bez((486, 428), (640, 356), (760, 338), (880, 330)),
         38, 38, solid=True)
    tube(C, _bez((1414, 428), (1260, 356), (1140, 338), (1020, 330)),
         38, 38, solid=True)


def b_bhumisparsa(C):
    frame(C, 1180, 830, 540, 560, 150, 66)
    for x, ln in ((992, 384), (1112, 432), (1232, 402), (1342, 322)):
        tube(C, [(x, 556), (x + 4, 556 - ln)], FR, FINK)
    tube(C, [(926, 762), (864, 424)], TR, TINK)
    frame(C, 500, 290, 520, 280, 120, 62)
    tube(C, _bez((392, 424), (440, 516), (560, 516), (608, 424)),
         44, 32)


def b_abhaya(C):
    hand(C, "open", {}, ("out",))
    frame(C, 940, 66, 440, 250, 60, 62)


# --- the 28 hastas -------------------------------------------------------
def b_pataka(C):
    hand(C, "open", {}, ("along", 884))


def b_tripataka(C):
    hand(C, "open", {"R": ("bend",)}, ("along", 884))


def b_ardhapataka(C):
    hand(C, "open", {"R": ("bend",), "P": ("bend",)}, ("along", 884))


def b_kartarimukha(C):
    hand(C, "open", {"I": ("up", -22), "R": ("bend",),
                     "P": ("up", 26)}, ("along", 884))


def b_mayura(C):
    hand(C, "open", {"R": ("curve", (1008, 1128)),
                     "P": ("spread",)}, ("meet", (1008, 1128)))


def b_ardhacandra(C):
    hand(C, "open", {}, ("out",))


def b_arala(C):
    hand(C, "open", {"I": ("hook",)}, ("along", 800))


def b_sukatunda(C):
    hand(C, "open", {"I": ("hook",), "R": ("bend",)}, ("along", 800))


def b_musti(C):
    # musti: the thumb lies OVER the folded fingers at the fist's
    # top front — a high, shorter band, against ASL S's full-width
    # mid-front band
    frame(C, FIST_PALM["cx"], FIST_PALM["cy"], FIST_PALM["w"],
          FIST_PALM["h"], FIST_PALM["rad"], 66)
    fist_folds(C)
    tube(C, _bez((604, 736), (820, 762), (980, 766), (1124, 772)),
         TR, TINK)


def b_sikhara(C):
    frame(C, FIST_PALM["cx"], FIST_PALM["cy"], FIST_PALM["w"],
          FIST_PALM["h"], FIST_PALM["rad"], 66)
    fist_folds(C)
    tube(C, [(612, 430), (566, 1180)], TR, TINK)


def b_kapittha(C):
    frame(C, FIST_PALM["cx"], FIST_PALM["cy"], FIST_PALM["w"],
          FIST_PALM["h"], FIST_PALM["rad"], 66)
    fist_folds(C, "MRP")
    tube(C, [(612, 430), (590, 1022)], TR, TINK)
    finger(C, "I", ("curve", (590, 1022)), root_y=862)


def b_katakamukha(C):
    hand(C, "open", {"I": ("curve", (858, 1148)),
                     "M": ("curve", (858, 1148))},
         ("meet", (858, 1148)))


def b_suci(C):
    hand(C, "open", {"M": ("curve", (818, 1008)), "R": FOLD,
                     "P": FOLD}, ("meet", (818, 1008)))


def b_candrakala(C):
    hand(C, "open", _folds("M", "R", "P"), ("out",))


def b_padmakosa(C):
    hand(C, "open", {n: ("cup", 0.65) for n in "IMRP"}, ("base",))
    thumb_cup(C)


def b_sarpasirsa(C):
    hand(C, "open", {n: ("cup", 0.30) for n in "IMRP"},
         ("along", 748))


def b_mrgasirsa(C):
    hand(C, "open", {"I": ("cup", 0.30), "M": ("cup", 0.30),
                     "R": ("cup", 0.30), "P": ("up", 22)}, ("out",))


def b_simhamukha(C):
    hand(C, "open", {"M": ("curve", (918, 1098)),
                     "R": ("curve", (918, 1098)),
                     "P": ("spread",)}, ("meet", (918, 1098)))


def b_kangula(C):
    hand(C, "open", {"I": ("cup", 0.85), "M": ("cup", 0.85),
                     "R": ("bend",), "P": ("cup", 0.85)}, ("base",))
    thumb_cup(C)


def b_alapadma(C):
    hand(C, "open", {"I": ("up", -24, 0.98), "M": ("up", -8),
                     "R": ("up", 8), "P": ("up", 24, 0.95)},
         ("along", 884))
    tube(C, [(612, 430), (392, 852)], TR, TINK)


def b_catura(C):
    hand(C, "open", {"I": ("up", -7, 0.97), "M": ("up", -2, 0.99),
                     "R": ("up", 3, 0.99), "P": ("up", 8, 0.95)},
         ("tuck",))


def b_bhramara(C):
    # the gloss says the index is BENT — a fold, not a reach: the
    # bent index is what parts bhramara from katakamukha's circle
    hand(C, "open", {"I": ("bend",), "M": ("curve", (878, 1068))},
         ("meet", (878, 1068)))


def b_hamsasya(C):
    # the swan's BEAK: thumb and index tips touch at a point — the
    # 'point' approach, against ASL F's closed round circle
    hand(C, "open", {"I": ("point", (792, 1230))},
         ("meet", (792, 1230)))


def b_hamsapaksa(C):
    hand(C, "open", {"P": ("up", 26)}, ("across", 470))


def b_sandamsa(C):
    hand(C, "open", {n: ("cup", 1.15) for n in "IMRP"}, ("base",))
    thumb_cup(C, 950, 1240)


def b_mukula(C):
    hand(C, "open", {n: ("curve", (950, 1425)) for n in "IMRP"},
         ("meet", (950, 1425)))


def b_tamracuda(C):
    frame(C, FIST_PALM["cx"], FIST_PALM["cy"], FIST_PALM["w"],
          FIST_PALM["h"], FIST_PALM["rad"], 66)
    fist_folds(C, "MRP")
    finger(C, "I", ("hook",), root_y=862)
    thumb(C, ("across", 640))


def b_trisula(C):
    hand(C, "open", {"P": ("bend",)}, ("fold",))


BUILDERS = {}


def _reg(key, fn):
    BUILDERS[key] = fn


for _L in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
    _reg(f"asl_{_L}", globals()[f"b_asl_{_L}"])
for _k in ("jnana", "cin", "anjali", "dhyana", "bhumisparsa",
           "abhaya", "pataka", "tripataka", "ardhapataka",
           "kartarimukha", "mayura", "ardhacandra", "arala",
           "sukatunda", "musti", "sikhara", "kapittha",
           "katakamukha", "suci", "candrakala", "padmakosa",
           "sarpasirsa", "mrgasirsa", "simhamukha", "kangula",
           "alapadma", "catura", "bhramara", "hamsasya",
           "hamsapaksa", "sandamsa", "mukula", "tamracuda",
           "trisula"):
    _reg(_k, globals()[f"b_{_k}"])

GLYPH_NAMES = {}
for _i, _e in enumerate(REGISTER):
    _slug = _e[0]
    if _e[2] == "ASL manual alphabet":
        GLYPH_NAMES[_slug] = f"manus{_slug[3:]}"
    else:
        GLYPH_NAMES[_slug] = "manus" + _slug.capitalize().replace(
            "Candrakala", "Candrakala")
PUA_BASE = 0xE000

# ---------------------------------------------------------------------
# ASSEMBLY + GATE
# ---------------------------------------------------------------------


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
        "Lex Stellarrvm Family-66 house edition — the Manus seat, "
        "the Familia's sixteenth file. Composition: renamed copy of "
        "DejaVu Serif (the Familia master base) with SIXTY "
        "purpose-drawn hand-gesture glyphs seated new in the "
        "Private Use Area (U+E000..U+E03B): the ASL manual "
        "alphabet's 26 handshapes, the six yoga/dhyana mudra seals "
        "of the 66-Seam Scan's mudra map, and the 28 asamyuta "
        "hastas of the Abhinaya Darpana — each drawn at the desk as "
        "ink tubes on the base grid from the defining configuration "
        "in the scan's sourced record (research/66-seam-scan/); all "
        "other outlines unchanged from the base face. These signs "
        "hold no Unicode seats; the PUA map is published entire in "
        "LEX-STELLARRVM-MANUS-BUILD-REPORT beside this file. The "
        "font carries the signs; the attestation stays in the "
        "scan's sourced map. Base license: DejaVu Fonts License "
        "(Bitstream Vera terms; DejaVu changes in the public "
        "domain). House architecture: Lex Stellarrvm Family-66, "
        "Manus seat struck 2026-12-01; the fifteen prior files "
        "stand unaltered beside it.")
    for platform, enc, lang in ((3, 1, 0x409), (1, 0, 0)):
        table.setName(f"{orig_copy} House renamed edition: {FAMILY}.",
                      0, platform, enc, lang)
        table.setName(FAMILY, 1, platform, enc, lang)
        table.setName("Regular", 2, platform, enc, lang)
        table.setName(f"QSPR:{ps_name(FAMILY)}:2026-12-01;"
                      f"source face: {BASE_LABEL}", 3, platform, enc, lang)
        table.setName(f"{FAMILY} Regular", 4, platform, enc, lang)
        table.setName("Version 1.000; Lex Stellarrvm Family-66 Manus "
                      "seat; house build 2026-12-01; source face: "
                      "DejaVu Serif", 5, platform, enc, lang)
        table.setName(ps_name(FAMILY), 6, platform, enc, lang)
        table.setName(composition, 10, platform, enc, lang)
        table.setName("https://github.com/Qasparr/pontifex/tree/master/"
                      "fonts/lex-stellarrvm-family-66",
                      11, platform, enc, lang)
        table.setName("Lex Stellarrvm Manvs", 19, platform, enc, lang)
        table.setName(FAMILY, 16, platform, enc, lang)
        table.setName("Regular", 17, platform, enc, lang)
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


def emit(contours):
    pen = TTGlyphPen(None)
    for pts, hole in contours:
        pts = _clean(pts)
        a = _area(pts)
        if (not hole and a > 0) or (hole and a < 0):
            pts = pts[::-1]
        pen.moveTo(pts[0])
        for p in pts[1:]:
            pen.lineTo(p)
        pen.closePath()
    return pen.glyph()


def outline_signature(font, glyph_name):
    g = font["glyf"][glyph_name]
    if g.isComposite():
        return ("composite", tuple(c.glyphName for c in g.components))
    coords, ends, _flags = g.getCoordinates(font["glyf"])
    return ("simple", tuple(ends),
            tuple(int(c) for p in coords for c in p))


# THE ONE TRUE COLLISION IN THE FIELD, found by the gate's first
# strike and seated here in the open: candrakala (sūcī with the
# thumb released — index up, the rest folded, thumb out) IS the
# ASL letter L's configuration, part for part. Two registers, one
# hand. The build does not force a distinction the sources do not
# carry: both codepoints seat the one outline, and the identity is
# printed as a finding — a bridge between the registers, at the
# coordinate U+E00B / U+E02D.
DECLARED_COLLISIONS = {"candrakala": "aslL"}


def main():
    font = TTFont(str(BASE))
    order = font.getGlyphOrder()
    drawn = {}
    for i, entry in enumerate(REGISTER):
        slug, gesture, gset, source, tier, gloss, key = entry
        cp = PUA_BASE + i
        gname = GLYPH_NAMES[slug]
        if slug in DECLARED_COLLISIONS:
            glyph = font["glyf"].glyphs[
                GLYPH_NAMES[DECLARED_COLLISIONS[slug]]]
            verdict = ("COLLIDED — configuration identical to ASL L "
                       "(U+E00B); one outline serves both codepoints, "
                       "printed as a finding, not forced apart")
        else:
            C = []
            BUILDERS[key](C)
            glyph = emit(C)
            glyph.recalcBounds(font["glyf"])
            verdict = "SEATED"
            if slug == "aslL":
                verdict = ("SEATED — its outline also serves "
                           "candrakala (U+E02D): see the collision "
                           "record")
        if gname not in font["glyf"].glyphs:
            order.append(gname)
        font["glyf"].glyphs[gname] = glyph
        font["hmtx"][gname] = (ADVANCE, glyph.xMin)
        for sub in font["cmap"].tables:
            if sub.isUnicode():
                sub.cmap[cp] = gname
        drawn[slug] = {
            "codepoint": f"U+{cp:04X}", "glyph": gname,
            "gesture": gesture, "set": gset, "source": source,
            "tier": tier, "gloss": gloss, "verdict": verdict,
            "advance": ADVANCE,
            "bounds": [glyph.xMin, glyph.yMin, glyph.xMax, glyph.yMax],
            "contours": len(getattr(glyph, "endPtsOfContours", [])),
        }
    font.setGlyphOrder(order)
    if "maxp" in font:
        font["maxp"].numGlyphs = len(order)
    rename(font)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    font.save(str(OUT))

    # ------------------------------------------------------------ GATE
    chk = TTFont(str(OUT), lazy=True)
    cmap = chk.getBestCmap()
    full = TTFont(str(OUT))
    present, sigs = {}, {}
    for i, entry in enumerate(REGISTER):
        cp = PUA_BASE + i
        gname = GLYPH_NAMES[entry[0]]
        present[entry[0]] = cmap.get(cp) == gname
        sigs[entry[0]] = outline_signature(full, gname)
    sig_values = list(sigs.values())
    declared = set(DECLARED_COLLISIONS) | set(
        DECLARED_COLLISIONS.values())
    collisions = [REGISTER[i][0] for i, e in enumerate(REGISTER)
                  if sig_values.count(sig_values[i]) > 1
                  and REGISTER[i][0] not in declared]
    unique = not collisions

    # raster ink proof + pairwise raster similarity (the close-pair
    # measure): render each glyph at 96px, ink-mask IoU.
    from PIL import Image, ImageDraw, ImageFont
    pil = ImageFont.truetype(str(OUT), 160)
    masks = {}
    ink_ok = {}
    for i, entry in enumerate(REGISTER):
        ch = chr(PUA_BASE + i)
        img = Image.new("L", (300, 300), 0)
        d = ImageDraw.Draw(img)
        d.text((20, 20), ch, font=pil, fill=255)
        bbox = img.getbbox()
        px = sum(1 for v in img.getdata() if v > 0)
        ink_ok[entry[0]] = bool(bbox and px > 900)
        small = img.resize((48, 48))
        masks[entry[0]] = {j for j, v in enumerate(small.getdata())
                           if v > 40}
    close_pairs = []
    slugs = [e[0] for e in REGISTER]
    for a in range(len(slugs)):
        for b in range(a + 1, len(slugs)):
            A, B = masks[slugs[a]], masks[slugs[b]]
            union = len(A | B)
            iou = (len(A & B) / union) if union else 0.0
            if iou > 0.86:
                close_pairs.append({"a": slugs[a], "b": slugs[b],
                                    "raster_iou": round(iou, 3)})
    close_pairs.sort(key=lambda r: -r["raster_iou"])

    gate_pass = (all(present.values()) and unique
                 and all(ink_ok.values()) and not collisions)
    data = {
        "build": "Lex Stellarrvm Manus — the Familia hand-glyph seat "
                 "(Family-66 file 16)",
        "family": FAMILY, "file": FILE_LABEL,
        "base_face": BASE_LABEL, "base_license": LICENSE_LABEL,
        "base_source": str(BASE),
        "commission": "Founder's order 2026-12-01 19:47 EST — the "
                      "hand glyphs added to the Lex Stellarrvm "
                      "Familia, developed with the plates",
        "register_count": len(REGISTER),
        "register": [drawn[e[0]] for e in REGISTER],
        "declared_collisions": {
            "candrakala": "aslL",
            "finding": "Candrakala (U+E02D) and ASL L (U+E00B) are "
                       "one configuration in two registers — index "
                       "raised, middle/ring/little folded, thumb "
                       "released out. One outline serves both "
                       "codepoints; the identity is a finding of "
                       "the build, printed, not forced apart."},
        "refusals": REFUSALS,
        "present_in_delivered": present,
        "fingerprints_unique": unique,
        "collisions": collisions,
        "raster_ink_ok": ink_ok,
        "close_pairs_raster": close_pairs,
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
        "glyph_gate": "PASS" if gate_pass else "FAIL",
    }
    DATA_OUT.write_text(json.dumps(data, ensure_ascii=False,
                                   indent=2) + "\n", encoding="utf-8")
    print("register:", len(REGISTER))
    print("present:", all(present.values()),
          {k: v for k, v in present.items() if not v})
    print("fingerprints unique:", unique, "collisions:", collisions)
    print("ink ok:", all(ink_ok.values()),
          {k: v for k, v in ink_ok.items() if not v})
    print("close pairs (IoU>0.86):", close_pairs[:8])
    print("GATE:", data["glyph_gate"])
    if not gate_pass:
        sys.exit(1)
    print("ALL SEATS PASS")


if __name__ == "__main__":
    main()
