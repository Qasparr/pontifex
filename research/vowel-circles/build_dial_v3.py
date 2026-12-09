#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "In the beginning was the Word" — John 1:1; and the
# dial's own banner, of record since v1: "1 DIAL · 2 USES — SAME
# TUNING · NOT SAME DOING." The upgrade adds; it does not repaint —
# and a correction of FORM re-dresses the seats; it does not move
# one of them.
#
# BUILD_DIAL_V3.PY — THE CLEOPATRA DIAL, v3: THE PETALS. The founder's
# correction, 2026-12-08 19:26 EST, byte-exact: "Also i meant on the
# dial as petals." Dial v2 (build_dial_v2.py, this folder) seated the
# Vowel Circles as RINGS of dots around the five petals; the founder
# corrects the FORM: the vowel architecture on the dial is PETALS —
# the flower form of HIS OWN PLATE, uploaded the same hour and filed
# at ~/workspace/user/files/4391_17_8wu8.jpg (the CLEOPATRA plate:
# tongue stations as petal-teeth around the rim, the five vowels
# A·E·I·O·U as the flower's petals around the jeweled heart). That
# plate is the design exhibit of record for this strike.
#
# SAME DATA, NEW FORM: every vowel seat is drawn from the one data
# seat (vowel_circles.json, this folder; commit 7b683b4) and NEVER
# re-derived here. Courses 6–13 are re-rendered as PETAL courses —
# the flower grows one course of petals per ring: n petals in course
# n, counts by construction (6+7+8+9+10+11+12+13 = 76 petal seats),
# mothers gold · extensions purple · hybrids green, exactly the
# Circles' color convention, and the ḹ GHOST PETAL stands hollow
# outside course 13. The five mother petals at the heart are drawn
# in the same petal form, as the exhibit seats them. Every other
# v2 seat carries over unchanged: the twelve stations with XII's
# vowel-axis shell (TABLES LANDED), cardinals + intercardinals, the
# cross-hairs rings, the jeweled Heart, the 2 Uses.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# VIII day of December, Dies Martis, Sol in 16° 56' Sagittarius,
# Luna in 16° 44' Sagittarius, Moon 10 / Day 12 of 28,
# Anno V:xii e.n. (2026 e.v.) — the face as computed from DE421 by
# the canonical mechanism (doctrine_date.py) for the correction
# instant, 2026-12-08 19:26 EST.
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
#
# MECHANISM: a petal is one closed path — two cubic Bézier sides
# from a pinched base to a pointed tip — built in a local frame
# (base at origin, tip at (0, 1)) and placed by rotation so its
# axis lies on the seat's ray, its span straddling the course
# radius. The course radius law is v2's, unchanged:
# r = 1.70 + (n−6)·0.66. Petal length 0.46 (span ±0.23 about the
# course radius, inside the 0.66 course pitch), petal half-width
# 0.33. Seats are dealt from the TOP, counterclockwise, exactly as
# the Vowel Circles plate and Dial v2 deal them — same data seat,
# same dealing, new dress.
# DOCTRINE: counts by construction; the prior plates are not
# touched by this strike — PLATE-CLEO-DIAL-V2-UPGRADED.png stands
# as Dial v2 and PLATE-CLEO-DIAL.jpg as Dial v1, both marked,
# never vanished. The exhibit's own seats (the 31-Node Pyramid,
# THE HYVE, the folding print) are the founder's design seats:
# they are DESCRIBED in the v3 note from his exhibit and are NOT
# imported into this dial's geometry — the petal form is what
# carries over, and it is the founder's correction that carries it.
# =====================================================================

import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE / "vowel_circles.json"
OUT = HERE / "PLATE-CLEO-DIAL-V3-PETALS.png"
FONTS = Path.home() / "workspace/pontifex/fonts/lex-stellarrvm-family-66"

INK = "#2b1054"        # the house purple-black of the sibling plates
GOLD = "#b8860b"       # mother seats / dial furniture of record
PURPLE = "#5b2a86"     # extension seats (Vowel Circles convention)
GREEN = "#1a7a3c"      # hybrid seats (Vowel Circles convention)
GRAY = "#888888"       # the ghost seat — unseated, hollow
CLASS_EDGE = {"MOTHER": GOLD, "LENGTH": PURPLE, "QUALITY": PURPLE,
              "EXTENSION": PURPLE, "HYBRID": GREEN, "LIQUID": PURPLE,
              "CENTRAL": PURPLE, "GHOST": GRAY}
CLASS_FACE = {"MOTHER": "#fdf6dd", "LENGTH": "#eadff7",
              "QUALITY": "#eadff7", "EXTENSION": "#eadff7",
              "HYBRID": "#dcf0e2", "LIQUID": "#eadff7",
              "CENTRAL": "#eadff7", "GHOST": "none"}

# ---------------------------------------------------------------------
# The twelve stations, transcribed from POSSIBILITY-MAP.md §I —
# carried from Dial v2 unchanged (the Map's own table: station ·
# rim seat · path family; XII's axis PENDING in the Map, TABLES
# LANDED on the dial since the Circles' tables landed, 7b683b4).
# ---------------------------------------------------------------------
STATIONS = [
    ("I",    "FORWARD PLAIN",      "TAKEN"),
    ("II",   "RETRO",              "RUN"),
    ("III",  "INVERSE",            "RUN"),
    ("IV",   "RETRO-INVERSE",      "RUN"),
    ("V",    "CROSS",              "RUN"),
    ("VI",   "CROSS-RETRO",        "RUN"),
    ("VII",  "JOINTS",             "RUN"),
    ("VIII", "JOINTS-RETRO",       "RUN"),
    ("IX",   "MORE PARTS (12)",    "RUN"),
    ("X",    "MORE PARTS RETRO",   "RUN"),
    ("XI",   "MORE PARTS INVERSE", "RUN"),
    ("XII",  "VOWEL-COUNT AXIS",   "TABLES LANDED"),
]
MOTHERS = ["A", "E", "I", "O", "U"]  # petal order as drawn on v1:
                                     # A top, then clockwise E I O U

PETAL_LEN = 0.46       # radial span of a course petal (pitch 0.66)
PETAL_HALF_W = 0.33    # tangential half-width at the bulge


def load_rungs():
    """The plate draws FROM the tables of record — never re-derives."""
    data = json.loads(DATA.read_text(encoding="utf-8"))
    assert data["heart"]["mothers"] == MOTHERS, "heart of record parts"
    return data["rungs"]


def pick_font(chars):
    """MECHANISM: the Familia ABC face is spent where it holds every
    character this plate draws (the sibling strikes' font audit,
    repeated here for this plate's full character set); any gap
    falls back to DejaVu Sans entire — no glyph dropped, no token
    substituted, and the choice is printed in the strike log."""
    from fontTools.ttLib import TTFont
    face = FONTS / "LexStellarrvm-ABC.ttf"
    cmap = TTFont(str(face)).getBestCmap()
    missing = sorted({c for c in chars if ord(c) not in cmap})
    return face, missing


def petal_patch(th, r_base, length, half_w, **kw):
    """One petal on the ray at angle th: base at radius r_base,
    tip at r_base + length, pointed outward — two cubic Bézier
    sides, pinched at the base, bulging at ~0.3–0.7 of the span,
    meeting at the tip. Local frame: x tangential, y radial."""
    from matplotlib.patches import PathPatch
    from matplotlib.path import Path
    ux, uy = math.cos(th), math.sin(th)      # radial unit
    tx, ty = -math.sin(th), math.cos(th)     # tangential unit

    def P(x, y):
        r = r_base + y * length
        return (r * ux + x * tx, r * uy + x * ty)

    verts = [P(0, 0),
             P(-half_w, 0.30), P(-half_w * 0.92, 0.74), P(0, 1),
             P(half_w * 0.92, 0.74), P(half_w, 0.30), P(0, 0),
             P(0, 0)]
    codes = [Path.MOVETO, Path.CURVE4, Path.CURVE4, Path.CURVE4,
             Path.CURVE4, Path.CURVE4, Path.CURVE4, Path.CLOSEPOLY]
    return PathPatch(Path(verts, codes), **kw)


def main():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import matplotlib.font_manager as fm
    from matplotlib.patches import Circle, Ellipse

    rungs = load_rungs()

    # -- font audit over every character the plate will draw --------
    chars = set("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
                "0123456789·—–.,()♥ ")
    for r in rungs:
        chars.update(r["carrier"])
        for s in r["seats"]:
            chars.update(s["glyph"])
    chars.update("ḹ")
    face, missing = pick_font(chars)
    if missing:
        print(f"FONT: Familia ABC lacks {missing} — DejaVu Sans entire")
        font = fm.FontProperties(family="DejaVu Sans")
    else:
        fm.fontManager.addfont(str(face))
        print("FONT: Lex Stellarrvm ABC holds every character drawn")
        font = fm.FontProperties(family="Lex Stellarrvm ABC")

    def T(x, y, s, **kw):
        kw.setdefault("fontproperties", font)
        ax.text(x, y, s, **kw)

    fig, ax = plt.subplots(figsize=(13.5, 16))
    fig.subplots_adjust(left=0.03, right=0.97, top=0.865, bottom=0.155)
    ax.set_aspect("equal")
    ax.axis("off")

    # ================= THE VOWEL ARCHITECTURE =====================
    # Courses 6–13 around the petals, AS PETALS (the founder's
    # correction). Radius law unchanged from v2:
    # r = 1.70 + (n−6)·0.66 — a construction count, printed here so
    # the plate is auditable. The faint circle at each course radius
    # is the course stem the petals grow from. Seats dealt from the
    # TOP, counterclockwise, exactly as the Vowel Circles plate and
    # Dial v2 deal them (same data seat, same dealing).
    ring_r = {}
    total_petals = 0
    for r in rungs:
        n = r["n"]
        rad = 1.70 + (n - 6) * 0.66
        ring_r[n] = rad
        ax.add_patch(Circle((0, 0), rad, fill=False, lw=0.5,
                            color="#c4c4c4"))
        assert len(r["seats"]) == n, f"course {n} count parts"
        for i, s in enumerate(r["seats"]):
            th = math.pi / 2 + i * 2 * math.pi / n
            cls = s["class"]
            ax.add_patch(petal_patch(
                th, rad - PETAL_LEN / 2, PETAL_LEN, PETAL_HALF_W,
                facecolor=CLASS_FACE.get(cls, "#eadff7"),
                edgecolor=CLASS_EDGE.get(cls, PURPLE), lw=1.0,
                zorder=3))
            total_petals += 1
            T(rad * math.cos(th), rad * math.sin(th), s["glyph"],
              ha="center", va="center",
              fontsize=6.4 if len(s["glyph"]) > 1 else 7,
              color=INK, zorder=4)
        tier = ("ATTESTED + HYBRID" if "HYBRID" in r["tier"]
                else r["tier"])
        # Plate labels carry the carriers' SHORT forms (legibility at
        # dial scale); the full carrier names stand in the tables of
        # record and in the Petals Note — nothing is renamed.
        short = {6: "ARABIC", 7: "GREEK", 8: "TURKISH",
                 9: "DIVINE NINE", 10: "LATIN", 11: "FRENCH",
                 12: "ENGLISH (RP)", 13: "SANSKRIT"}
        T(0, rad + 0.335, f"{n} · {short[n]} · {tier}",
          ha="center", va="center", fontsize=7.2, color=INK,
          fontweight="bold",
          bbox=dict(facecolor="white", edgecolor="none", pad=1.0))
    assert total_petals == 76, f"petal count {total_petals} != 76"

    # -- the ghost petal: ḹ, hollow, OUTSIDE course 13 --------------
    # The same seat v2 printed (the 50° ray, centre at ring 13 +
    # 0.52), in the v3 form: a hollow petal, unseated.
    gth = math.radians(50)
    grad = ring_r[13] + 0.52
    ax.add_patch(petal_patch(gth, grad - PETAL_LEN / 2, PETAL_LEN,
                             PETAL_HALF_W, facecolor="none",
                             edgecolor=GRAY, lw=1.3, zorder=3))
    gx, gy = grad * math.cos(gth), grad * math.sin(gth)
    T(gx, gy, "ḹ", ha="center", va="center", fontsize=8,
      color="#666666", zorder=4)
    # The label rides LEFT-BELOW the ghost petal, on a white seat
    # at the top zorder: rightward it struck the III · TONGUE
    # label (v2's known collision at this seat), level-left it
    # struck the course-11 label, and one step down the course-10
    # label — the third pass seats it clear of the whole stack.
    T(gx - 0.42, gy - 0.78, "ḹ — GHOST SEAT · outside course 13",
      ha="right", va="center", fontsize=7.5, color="#666666",
      zorder=6,
      bbox=dict(facecolor="white", edgecolor="none", pad=1.0))

    # ================= THE FIVE PETALS + HEART ====================
    # The mother petals in the same petal form, as the founder's
    # exhibit seats them: A top, then clockwise E, I, O, U. Their
    # seats, order, and letters are v1's, unchanged; only the drawn
    # form joins the courses' form, per the correction.
    for k, m in enumerate(MOTHERS):
        th = math.pi / 2 - k * 2 * math.pi / 5
        ax.add_patch(petal_patch(th, 0.16, 1.02, 0.50,
                                 facecolor="#fdf6dd", edgecolor=GOLD,
                                 lw=1.2, zorder=3))
        lx, ly = 0.70 * math.cos(th), 0.70 * math.sin(th)
        T(lx, ly, m, ha="center", va="center", fontsize=15,
          color=INK, fontweight="bold", zorder=4)
    # the jeweled Heart: purple core, green gem ring — v1's center
    for k in range(8):
        th = k * 2 * math.pi / 8
        ax.plot(0.30 * math.cos(th), 0.30 * math.sin(th), "o", ms=5.5,
                color=GREEN, zorder=4)
    ax.add_patch(Circle((0, 0), 0.20, facecolor=PURPLE,
                        edgecolor=GOLD, lw=1.2, zorder=5))
    T(0, 0, "♥", ha="center", va="center", fontsize=10, color="white",
      zorder=6)

    # ================= CROSS-HAIRS RINGS (v1, unchanged) ==========
    for rad in (7.18, 7.52):
        ax.add_patch(Circle((0, 0), rad, fill=False, lw=0.9,
                            color=GOLD))
    T(0, 7.35, "PARA — PRECESSIONAL · STAR · CROSS-HAIRS",
      ha="center", va="center", fontsize=7.5, color=INK,
      bbox=dict(facecolor="white", edgecolor="none", pad=1.2))
    T(0, -7.35, "PATRA — PRECESSIONAL AXIAL TIDAL RESONANT ALIGNMENT",
      ha="center", va="center", fontsize=7.5, color=INK,
      bbox=dict(facecolor="white", edgecolor="none", pad=1.2))

    # ================= CARDINALS + INTERCARDINALS =================
    for ang, lab, big in ((90, "N", True), (0, "E", True),
                          (270, "S", True), (180, "W", True),
                          (45, "NE", False), (315, "SE", False),
                          (225, "SW", False), (135, "NW", False)):
        th = math.radians(ang)
        T(8.02 * math.cos(th), 8.02 * math.sin(th), lab,
          ha="center", va="center", fontsize=17 if big else 9,
          color=GOLD, fontweight="bold")

    # ================= THE TWELVE STATIONS ========================
    # Hour seats, I at the top, clockwise — the dial's own dealing,
    # carried from v2 unchanged. Shell markers: elongated
    # tongue-petals at r 9.45, pointing out (the exhibit's own rim
    # dress — v1's furniture of record).
    for k, (num, family, mark) in enumerate(STATIONS):
        th = math.pi / 2 - k * 2 * math.pi / 12
        ux, uy = math.cos(th), math.sin(th)
        shell = Ellipse((9.45 * ux, 9.45 * uy), width=0.52, height=0.95,
                        angle=math.degrees(th) - 90,
                        facecolor="#fdf6dd", edgecolor=INK, lw=1.0)
        ax.add_patch(shell)
        ax.plot(9.98 * ux, 9.98 * uy, "o", ms=6, color=PURPLE)
        lab = f"{num} · TONGUE" + (" — DRAWN SHELL" if num == "XII"
                                   else "")
        # The E/W stations' labels ride further out, clear of their
        # shells and gems on the horizontal ray.
        lab_r = 11.25 if abs(uy) < 0.01 else 10.62
        T(lab_r * ux, lab_r * uy, lab, ha="center", va="center",
          fontsize=9.5, color=INK, fontweight="bold")
        # Family labels run TANGENTIALLY along the rim (the dial's
        # own dress), so they never strike the cardinal letters.
        # The rotation is normalized into (−90, 90] so no label ever
        # prints upside down.
        rot = math.degrees(th) - 90
        while rot > 90:
            rot -= 180
        while rot <= -90:
            rot += 180
        T(8.66 * ux, 8.66 * uy, f"{family} · {mark}", ha="center",
          va="center", fontsize=6.3, color=INK, rotation=rot,
          rotation_mode="anchor")

    # rim circles of record
    for rad in (9.05, 10.15):
        ax.add_patch(Circle((0, 0), rad, fill=False, lw=1.1,
                            color=GOLD))

    ax.set_xlim(-12.7, 12.7)
    ax.set_ylim(-11.9, 11.9)

    # ================= TITLE + VERSION FACE =======================
    fig.text(0.5, 0.965, "CLEOPATRA", ha="center", fontsize=30,
             color=INK, fontweight="bold", fontproperties=font)
    fig.text(0.5, 0.938, "LEX STELLARRVM · FAMILIA", ha="center",
             fontsize=13, color=INK, fontproperties=font)
    fig.text(0.5, 0.918,
             "CLEO — CELESTIAL LUNISOLAR ECLIPTICAL OSCILLATIONS",
             ha="center", fontsize=11, color=INK, fontproperties=font)
    fig.text(0.5, 0.898, "THE DIAL · v3 — PETALS · 2026-12-08",
             ha="center", fontsize=11, color=PURPLE,
             fontweight="bold", fontproperties=font)

    fig.text(0.5, 0.118,
             "1 DIAL · 2 USES — SAME TUNING · NOT SAME DOING",
             ha="center", fontsize=12.5, color=INK,
             fontweight="bold", fontproperties=font)
    changes = (
        "CHANGES CARRIED BY v3 — THE FOUNDER'S CORRECTION (2026-12-08 19:26 EST): \"on the dial as petals.\" "
        "(1) THE VOWEL COURSES ARE PETALS: courses 6–13 re-rendered as petal courses — the flower grows a course of petals per ring, "
        "n petals in course n, 76 petal seats by construction — drawn from vowel_circles.json (the tables of record, 7b683b4), "
        "the same seats Dial v2 drew as rings of dots, in the flower form of the founder's own CLEOPATRA plate (the design exhibit of record). "
        "gold = mother seats · purple = extensions · green = hybrids. "
        "(2) ḹ GHOST PETAL, hollow, outside course 13 (Sanskrit): paradigm-required, essentially unattested — counting it makes 14, off the ladder. "
        "(3) THE FIVE MOTHER PETALS at the heart drawn in the same petal form, as the exhibit seats them; their seats, order, and letters unchanged. "
        "CARRIED FROM v2 UNCHANGED: the 12 CLEO frame (I–XI lettered · XII the drawn shell seating the VOWEL-COUNT AXIS, TABLES LANDED) · "
        "cardinals + intercardinals · the jeweled Heart · the cross-hairs rings · the 2 Uses. "
        "PRIOR PLATES: PLATE-CLEO-DIAL-V2-UPGRADED.png (Dial v2, rings) and PLATE-CLEO-DIAL.jpg (Dial v1) — stand as the dial's previous states, MARKED, NEVER VANISHED.")
    fig.text(0.5, 0.098, changes, ha="center", va="top", fontsize=7.6,
             color=INK, fontproperties=font, wrap=True,
             linespacing=1.5)

    fig.savefig(OUT, dpi=200, facecolor="white")
    print(f"PLATE: {OUT.name} struck — courses "
          f"{[r['n'] for r in rungs]}, stations {len(STATIONS)}, "
          f"heart petals {len(MOTHERS)}, petal seats drawn "
          f"{total_petals} + ghost petal 1")


if __name__ == "__main__":
    main()

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
