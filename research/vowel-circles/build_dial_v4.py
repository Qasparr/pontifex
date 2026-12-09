#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "In the beginning was the Word" — John 1:1; and the
# dial's own banner, of record since v1: "1 DIAL · 2 USES — SAME
# TUNING · NOT SAME DOING." The extension adds courses; it does
# not move one seat already dealt.
#
# BUILD_DIAL_V4.PY — THE CLEOPATRA DIAL, v4: THE PETALS EXTENDED.
# The founder's order, 2026-12-08 19:55 EST: "if we need to go out
# further to find more try that?" Dial v3 (build_dial_v3.py, this
# folder) seated the Vowel Circles' courses 6–13 as petal courses;
# v4 carries the flower outward through THE VOWEL COURSES
# EXTENDED (build_vowel_courses_extended.py, this folder): courses
# 14–31 struck under the counting law printed there — eleven
# seated courses, seven GAP courses drawn HOLLOW (an empty course
# drawn empty: the dial's honesty in its own dress), and course 26
# PARTED as its study prints it.
#
# SAME LAW, LONGER ROAD: every seat is drawn from the two data
# seats (vowel_circles.json for 6–13; vowel_courses_extended.json
# for 14–31) and NEVER re-derived here. The course radius law is
# v2/v3's, unchanged: r = 1.70 + (n−6)·0.66. The dial's outer
# furniture (cross-hairs rings, cardinals, station shells and
# labels, rim circles) keeps its own relative order and spacing
# and is carried outward by exactly the added courses' span —
# 18 courses × 0.66 = 11.88 — so the old dial stands entire
# inside the new one's rim. The ḹ GHOST PETAL keeps its v2
# coordinate (the 50° ray, centre at course 13 + 0.52): course 14
# now grows past it, and the ghost stands inside the flower at
# the seat where v2 left it, unmoved — the coordinate is printed
# on the plate's face.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# VIII day of December, Dies Martis, Sol in 16° 57' Sagittarius,
# Luna in 16° 58' Sagittarius, Moon 10 / Day 12 of 28,
# Anno V:xii e.n. (2026 e.v.) — the face as computed from DE421
# by the canonical mechanism (doctrine_date.py) for the
# commission instant, 2026-12-08 19:55 EST.
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
#
# MECHANISM: as v3 — a petal is one closed path of two cubic
# Bézier sides, placed by rotation on its seat's ray, span
# straddling the course radius. Seats dealt from the TOP,
# counterclockwise, exactly as the Circles, v2 and v3 deal them.
# GAP courses deal the same count of petals in the ghost dress
# (hollow, gray, no glyphs): the count is the course's claim, and
# the emptiness is its verdict.
# DOCTRINE: counts by construction, asserted in the strike —
# seated petals 307 (76 of courses 6–13 + 231 of the seated
# extension courses), hollow gap petals 174, 481 course petals
# in all, + the ḹ ghost. The prior plates are not touched:
# PLATE-CLEO-DIAL-V3-PETALS.png stands as Dial v3, v2 and v1
# beside it, marked, never vanished.
# =====================================================================

import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA_OLD = HERE / "vowel_circles.json"
DATA_EXT = HERE / "vowel_courses_extended.json"
OUT = HERE / "PLATE-CLEO-DIAL-V4-PETALS-EXTENDED.png"
FONTS = Path.home() / "workspace/pontifex/fonts/lex-stellarrvm-family-66"

INK = "#2b1054"        # the house purple-black of the sibling plates
GOLD = "#b8860b"       # mother seats / dial furniture of record
PURPLE = "#5b2a86"     # extension seats (Vowel Circles convention)
GREEN = "#1a7a3c"      # hybrid seats (Vowel Circles convention)
GRAY = "#888888"       # the ghost seat — unseated, hollow
CLASS_EDGE = {"MOTHER": GOLD, "LENGTH": PURPLE, "QUALITY": PURPLE,
              "EXTENSION": PURPLE, "HYBRID": GREEN, "LIQUID": PURPLE,
              "CENTRAL": PURPLE, "NASALIZATION": PURPLE,
              "PHONATION": PURPLE, "MARGINAL": "#9a8fb0",
              "GHOST": GRAY}
CLASS_FACE = {"MOTHER": "#fdf6dd", "LENGTH": "#eadff7",
              "QUALITY": "#eadff7", "EXTENSION": "#eadff7",
              "HYBRID": "#dcf0e2", "LIQUID": "#eadff7",
              "CENTRAL": "#eadff7", "NASALIZATION": "#eadff7",
              "PHONATION": "#eadff7", "MARGINAL": "#e8e4ee",
              "GHOST": "none"}

# ---------------------------------------------------------------------
# The twelve stations, transcribed from POSSIBILITY-MAP.md §I —
# carried from Dial v2/v3 unchanged.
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
SHIFT = 18 * 0.66      # the added courses' span: furniture rides
                       # outward by 11.88, its own order kept

SHORT = {6: "ARABIC", 7: "GREEK", 8: "TURKISH", 9: "DIVINE NINE",
         10: "LATIN", 11: "FRENCH", 12: "ENGLISH (RP)",
         13: "SANSKRIT", 14: "GERMAN", 15: "GERMAN (WIDER SEAT)",
         16: "FRENCH (TRADITIONAL)", 17: "SWEDISH (MERGED)",
         18: "SWEDISH", 19: "NORWEGIAN", 21: "ZURICH GERMAN",
         24: "SEDANG", 26: "DANISH", 30: "JALAPA MAZATEC",
         31: "!XÓÕ (TAA)"}


def load_courses():
    """The plate draws FROM the tables of record — never re-derives.
    Courses 6–13 from the Circles' seat; 14–31 from the extension's
    seat (GAP courses carry coordinates, not seats)."""
    old = json.loads(DATA_OLD.read_text(encoding="utf-8"))
    assert old["heart"]["mothers"] == MOTHERS, "heart of record parts"
    ext = json.loads(DATA_EXT.read_text(encoding="utf-8"))
    courses = []
    for r in old["rungs"]:
        courses.append({"n": r["n"], "tier": r["tier"],
                        "seats": r["seats"], "gap": False})
    for c in ext["courses"]:
        courses.append({"n": c["n"], "tier": c["tier"],
                        "seats": c.get("seats"),
                        "gap": c["verdict"] == "GAP"})
    courses.sort(key=lambda c: c["n"])
    return courses


def pick_font(chars):
    """MECHANISM: the Familia ABC face is spent where it holds every
    character this plate draws; any gap falls back to DejaVu Sans
    entire — no glyph dropped, no token substituted, and the choice
    is printed in the strike log. The extension's phonation courses
    spend combining diacritics the ABC face was never cut for; the
    audit decides, and its verdict prints."""
    from fontTools.ttLib import TTFont
    face = FONTS / "LexStellarrvm-ABC.ttf"
    cmap = TTFont(str(face)).getBestCmap()
    missing = sorted({c for c in chars if ord(c) not in cmap})
    return face, missing


def petal_patch(th, r_base, length, half_w, **kw):
    """One petal on the ray at angle th — v3's mechanism entire."""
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

    courses = load_courses()

    # -- font audit over every character the plate will draw --------
    chars = set("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
                "0123456789·—–.,()♥ ")
    for c in courses:
        if c["seats"]:
            for s in c["seats"]:
                chars.update(s["glyph"])
    chars.update("ḹ")
    chars.update("".join(SHORT.values()))
    face, missing = pick_font(chars)
    if missing:
        print(f"FONT: Familia ABC lacks {len(missing)} characters "
              f"of the extension's dress — DejaVu Sans entire")
        font = fm.FontProperties(family="DejaVu Sans")
    else:
        fm.fontManager.addfont(str(face))
        print("FONT: Lex Stellarrvm ABC holds every character drawn")
        font = fm.FontProperties(family="Lex Stellarrvm ABC")

    def T(x, y, s, **kw):
        kw.setdefault("fontproperties", font)
        ax.text(x, y, s, **kw)

    fig, ax = plt.subplots(figsize=(26, 31))
    fig.subplots_adjust(left=0.03, right=0.97, top=0.865, bottom=0.155)
    ax.set_aspect("equal")
    ax.axis("off")

    # ================= THE VOWEL ARCHITECTURE =====================
    # Courses 6–31 as petal courses. Radius law unchanged from
    # v2/v3: r = 1.70 + (n−6)·0.66. Seated courses deal their seats
    # from the TOP, counterclockwise; GAP courses deal the same
    # count of HOLLOW petals with no glyphs — the count is the
    # claim, the emptiness the verdict.
    ring_r = {}
    seated_petals = 0
    gap_petals = 0
    for c in courses:
        n = c["n"]
        rad = 1.70 + (n - 6) * 0.66
        ring_r[n] = rad
        ax.add_patch(Circle((0, 0), rad, fill=False, lw=0.5,
                            color="#c4c4c4"))
        if c["gap"]:
            for i in range(n):
                th = math.pi / 2 + i * 2 * math.pi / n
                ax.add_patch(petal_patch(
                    th, rad - PETAL_LEN / 2, PETAL_LEN, PETAL_HALF_W,
                    facecolor="none", edgecolor="#aaaaaa", lw=0.7,
                    zorder=3))
                gap_petals += 1
            T(0, rad + 0.335, f"{n} · GAP — NO ATTESTED CARRIER",
              ha="center", va="center", fontsize=7.2, color=GRAY,
              fontweight="bold",
              bbox=dict(facecolor="white", edgecolor="none", pad=1.0))
            continue
        assert len(c["seats"]) == n, f"course {n} count parts"
        for i, s in enumerate(c["seats"]):
            th = math.pi / 2 + i * 2 * math.pi / n
            cls = s["class"]
            ax.add_patch(petal_patch(
                th, rad - PETAL_LEN / 2, PETAL_LEN, PETAL_HALF_W,
                facecolor=CLASS_FACE.get(cls, "#eadff7"),
                edgecolor=CLASS_EDGE.get(cls, PURPLE), lw=1.0,
                zorder=3))
            seated_petals += 1
            T(rad * math.cos(th), rad * math.sin(th), s["glyph"],
              ha="center", va="center",
              fontsize=6.4 if len(s["glyph"]) > 1 else 7,
              color=INK, zorder=4)
        tier = ("ATTESTED + HYBRID" if "HYBRID" in c["tier"]
                else c["tier"])
        T(0, rad + 0.335, f"{n} · {SHORT[n]} · {tier}",
          ha="center", va="center", fontsize=7.2, color=INK,
          fontweight="bold",
          bbox=dict(facecolor="white", edgecolor="none", pad=1.0))
    assert seated_petals == 307, f"seated petals {seated_petals}"
    assert gap_petals == 174, f"gap petals {gap_petals}"

    # -- the ghost petal: ḹ, hollow, at its v2 coordinate ----------
    # Course 14 now grows past this seat; the ghost does not move.
    gth = math.radians(50)
    grad = ring_r[13] + 0.52
    ax.add_patch(petal_patch(gth, grad - PETAL_LEN / 2, PETAL_LEN,
                             PETAL_HALF_W, facecolor="none",
                             edgecolor=GRAY, lw=1.3, zorder=3))
    gx, gy = grad * math.cos(gth), grad * math.sin(gth)
    T(gx, gy, "ḹ", ha="center", va="center", fontsize=8,
      color="#666666", zorder=4)
    T(gx - 0.42, gy - 0.78, "ḹ — GHOST SEAT · outside course 13",
      ha="right", va="center", fontsize=7.5, color="#666666",
      zorder=6,
      bbox=dict(facecolor="white", edgecolor="none", pad=1.0))

    # ================= THE FIVE PETALS + HEART ====================
    for k, m in enumerate(MOTHERS):
        th = math.pi / 2 - k * 2 * math.pi / 5
        ax.add_patch(petal_patch(th, 0.16, 1.02, 0.50,
                                 facecolor="#fdf6dd", edgecolor=GOLD,
                                 lw=1.2, zorder=3))
        lx, ly = 0.70 * math.cos(th), 0.70 * math.sin(th)
        T(lx, ly, m, ha="center", va="center", fontsize=15,
          color=INK, fontweight="bold", zorder=4)
    for k in range(8):
        th = k * 2 * math.pi / 8
        ax.plot(0.30 * math.cos(th), 0.30 * math.sin(th), "o", ms=5.5,
                color=GREEN, zorder=4)
    ax.add_patch(Circle((0, 0), 0.20, facecolor=PURPLE,
                        edgecolor=GOLD, lw=1.2, zorder=5))
    T(0, 0, "♥", ha="center", va="center", fontsize=10, color="white",
      zorder=6)

    # ============ CROSS-HAIRS RINGS (v1 furniture, carried out) ====
    for rad in (7.18 + SHIFT, 7.52 + SHIFT):
        ax.add_patch(Circle((0, 0), rad, fill=False, lw=0.9,
                            color=GOLD))
    T(0, 7.35 + SHIFT, "PARA — PRECESSIONAL · STAR · CROSS-HAIRS",
      ha="center", va="center", fontsize=7.5, color=INK,
      bbox=dict(facecolor="white", edgecolor="none", pad=1.2))
    T(0, -7.35 - SHIFT, "PATRA — PRECESSIONAL AXIAL TIDAL RESONANT "
      "ALIGNMENT", ha="center", va="center", fontsize=7.5, color=INK,
      bbox=dict(facecolor="white", edgecolor="none", pad=1.2))

    # ================= CARDINALS + INTERCARDINALS =================
    for ang, lab, big in ((90, "N", True), (0, "E", True),
                          (270, "S", True), (180, "W", True),
                          (45, "NE", False), (315, "SE", False),
                          (225, "SW", False), (135, "NW", False)):
        th = math.radians(ang)
        rr = 8.02 + SHIFT
        T(rr * math.cos(th), rr * math.sin(th), lab,
          ha="center", va="center", fontsize=17 if big else 9,
          color=GOLD, fontweight="bold")

    # ================= THE TWELVE STATIONS ========================
    for k, (num, family, mark) in enumerate(STATIONS):
        th = math.pi / 2 - k * 2 * math.pi / 12
        ux, uy = math.cos(th), math.sin(th)
        shell = Ellipse(((9.45 + SHIFT) * ux, (9.45 + SHIFT) * uy),
                        width=0.52, height=0.95,
                        angle=math.degrees(th) - 90,
                        facecolor="#fdf6dd", edgecolor=INK, lw=1.0)
        ax.add_patch(shell)
        ax.plot((9.98 + SHIFT) * ux, (9.98 + SHIFT) * uy, "o", ms=6,
                color=PURPLE)
        lab = f"{num} · TONGUE" + (" — DRAWN SHELL" if num == "XII"
                                   else "")
        lab_r = (11.25 if abs(uy) < 0.01 else 10.62) + SHIFT
        T(lab_r * ux, lab_r * uy, lab, ha="center", va="center",
          fontsize=9.5, color=INK, fontweight="bold")
        rot = math.degrees(th) - 90
        while rot > 90:
            rot -= 180
        while rot <= -90:
            rot += 180
        T((8.66 + SHIFT) * ux, (8.66 + SHIFT) * uy,
          f"{family} · {mark}", ha="center", va="center",
          fontsize=6.3, color=INK, rotation=rot,
          rotation_mode="anchor")

    for rad in (9.05 + SHIFT, 10.15 + SHIFT):
        ax.add_patch(Circle((0, 0), rad, fill=False, lw=1.1,
                            color=GOLD))

    ax.set_xlim(-12.7 - SHIFT, 12.7 + SHIFT)
    ax.set_ylim(-11.9 - SHIFT, 11.9 + SHIFT)

    # ================= TITLE + VERSION FACE =======================
    fig.text(0.5, 0.965, "CLEOPATRA", ha="center", fontsize=30,
             color=INK, fontweight="bold", fontproperties=font)
    fig.text(0.5, 0.938, "LEX STELLARRVM · FAMILIA", ha="center",
             fontsize=13, color=INK, fontproperties=font)
    fig.text(0.5, 0.918,
             "CLEO — CELESTIAL LUNISOLAR ECLIPTICAL OSCILLATIONS",
             ha="center", fontsize=11, color=INK, fontproperties=font)
    fig.text(0.5, 0.898, "THE DIAL · v4 — PETALS EXTENDED · "
             "2026-12-08", ha="center", fontsize=11, color=PURPLE,
             fontweight="bold", fontproperties=font)

    fig.text(0.5, 0.118,
             "1 DIAL · 2 USES — SAME TUNING · NOT SAME DOING",
             ha="center", fontsize=12.5, color=INK,
             fontweight="bold", fontproperties=font)
    changes = (
        "CHANGES CARRIED BY v4 — THE FOUNDER'S ORDER (2026-12-08 19:55 EST): \"go out further to find more.\" "
        "(1) THE FLOWER GROWS OUTWARD: petal courses 14–31 struck from THE VOWEL COURSES EXTENDED (the counting law printed there) — "
        "eleven seated courses (14 GERMAN · 15 GERMAN, WIDER SEAT · 16 FRENCH, TRADITIONAL · 17 SWEDISH, MERGED · 18 SWEDISH — Khmer's co-seat of the same count stands in the study · "
        "19 NORWEGIAN · 21 ZURICH GERMAN · 24 SEDANG · 26 DANISH, PARTED · 30 JALAPA MAZATEC · 31 !XÓÕ, the highest seated course, a floor) "
        "and SEVEN GAP COURSES (20 · 22 · 23 · 25 · 27 · 28 · 29) drawn HOLLOW with no glyphs — no attested carrier seats there, and the dial draws the emptiness rather than filling it. "
        "307 seated petals + 174 hollow gap petals = 481 course petals by construction. gold = mother seats · purple = extensions (length, quality, nasalization, phonation) · green = hybrids · pale = marginal seats. "
        "(2) THE RADIUS LAW IS UNCHANGED (r = 1.70 + (n−6)·0.66, courses dealt from the top, counterclockwise); the dial's outer furniture — cross-hairs rings, cardinals, the twelve stations, the rim — "
        "keeps its own order and is carried outward by the added courses' span (11.88), so the v3 dial stands entire inside the new rim. "
        "(3) ḹ GHOST PETAL keeps its v2 coordinate outside course 13 — course 14 now grows past it; the ghost stands inside the flower, unmoved. "
        "PRIOR PLATES: PLATE-CLEO-DIAL-V3-PETALS.png (Dial v3), PLATE-CLEO-DIAL-V2-UPGRADED.png (Dial v2) and PLATE-CLEO-DIAL.jpg (Dial v1) — stand as the dial's previous states, MARKED, NEVER VANISHED.")
    fig.text(0.5, 0.098, changes, ha="center", va="top", fontsize=7.6,
             color=INK, fontproperties=font, wrap=True,
             linespacing=1.5)

    fig.savefig(OUT, dpi=160, facecolor="white")
    print(f"PLATE: {OUT.name} struck — courses 6–31, seated petals "
          f"{seated_petals}, hollow gap petals {gap_petals}, "
          f"stations {len(STATIONS)}, heart petals {len(MOTHERS)}")


if __name__ == "__main__":
    main()

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
