#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "In the beginning was the Word" — John 1:1; and the
# dial's own banner, of record since v1: "1 DIAL · 2 USES — SAME
# TUNING · NOT SAME DOING." The upgrade adds; it does not repaint.
#
# BUILD_DIAL_V2.PY — THE CLEOPATRA DIAL, UPGRADED (v2): the dial of
# record (PLATE-CLEO-DIAL.jpg, goals/pentest-sovereign-enclave/files/
# plates/) re-struck as a program plate carrying the Changes of
# 2026-12-08: (1) THE VOWEL CIRCLES — rings 6–13 seated around the
# five vowel petals, drawn from the tables of record
# (vowel_circles.json, this folder; commit 7b683b4) and NEVER
# re-derived here; (2) the ḹ GHOST SEAT, hollow, outside ring 13;
# (3) THE 12 CLEO frame as the Possibility Map seats it
# (research/arabic-scriptures-audit/counter-intuitive-arms/
# POSSIBILITY-MAP.md §I): twelve drawn tongue stations, I–XI
# lettered, XII the drawn shell with no numeral of record, station
# XII seating the VOWEL-COUNT AXIS whose tables have now landed.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# VIII day of December, Dies Martis, Sol in 16° 53' Sagittarius,
# Luna in 16° 17' Sagittarius, Moon 10 / Day 12 of 28,
# Anno V:xii e.n. (2026 e.v.) — the face as struck by the sibling
# batteries for the commission instant, 2026-12-08 18:47 EST.
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
#
# MECHANISM: one data seat (vowel_circles.json) deals every vowel
# seat on this plate — glyph, class, ring radius, ring label — so
# the dial can never part from the Circles' tables. The twelve
# stations and their path families are transcribed from the
# Possibility Map's printed §I table (a document seat, cited on the
# plate's face). Every v1 seat is carried by construction: the
# furniture list below is the roster derivation of record (Tongue
# stations · cardinals 4 · intercardinals 4 · vowel petals 5 ·
# Heart 1 · Uses 2 = the dial the teams count 27 from, with the
# twelfth shell at DRAWN tier as the Map seats it).
# DOCTRINE: counts by construction; the prior plate is not touched
# by this strike — PLATE-CLEO-DIAL.jpg stands as Dial v1, marked,
# never vanished. A seat whose data has not landed is printed
# PENDING, never invented; here every change's data seat HAS
# landed, and the plate says from where.
# =====================================================================

import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE / "vowel_circles.json"
OUT = HERE / "PLATE-CLEO-DIAL-V2-UPGRADED.png"
FONTS = Path.home() / "workspace/pontifex/fonts/lex-stellarrvm-family-66"

INK = "#2b1054"        # the house purple-black of the sibling plates
GOLD = "#b8860b"       # mother seats / dial furniture of record
PURPLE = "#5b2a86"     # extension seats (Vowel Circles convention)
GREEN = "#1a7a3c"      # hybrid seats (Vowel Circles convention)
GRAY = "#888888"       # the ghost seat — unseated, hollow
CLASS_COLORS = {"MOTHER": GOLD, "LENGTH": PURPLE, "QUALITY": PURPLE,
                "EXTENSION": PURPLE, "HYBRID": GREEN, "LIQUID": PURPLE,
                "CENTRAL": PURPLE, "GHOST": GRAY}

# ---------------------------------------------------------------------
# The twelve stations, transcribed from POSSIBILITY-MAP.md §I (the
# Map's own table: station · rim seat · path family). Marks: station
# I TAKEN by the native-tongue program; II–XI RUN by the Counter-
# Intuitive Arms strike; XII's axis was PENDING in the Map because
# the Circles' tables had not landed — they have (this folder), so
# the dial prints the axis SEATED and names the discharge.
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


def load_rungs():
    """The plate draws FROM the tables of record — never re-derives."""
    data = json.loads(DATA.read_text(encoding="utf-8"))
    assert data["heart"]["mothers"] == MOTHERS, "heart of record parts"
    return data["rungs"]


def pick_font(chars):
    """MECHANISM: the Familia ABC face is spent where it holds every
    character this plate draws (the sibling strike's font audit,
    repeated here for this plate's full character set); any gap
    falls back to DejaVu Sans entire — no glyph dropped, no token
    substituted, and the choice is printed in the strike log."""
    from fontTools.ttLib import TTFont
    face = FONTS / "LexStellarrvm-ABC.ttf"
    cmap = TTFont(str(face)).getBestCmap()
    missing = sorted({c for c in chars if ord(c) not in cmap})
    return face, missing


def main():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import matplotlib.font_manager as fm
    from matplotlib.patches import Circle, Ellipse
    import numpy as np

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
    # Rings 6–13 around the petals. Radius law: r = 1.70 + (n−6)·0.66
    # — a construction count, printed here so the plate is auditable.
    # Seats dealt from the TOP, counterclockwise, exactly as the
    # Vowel Circles plate deals them (same data seat, same dealing).
    ring_r = {}
    for r in rungs:
        n = r["n"]
        rad = 1.70 + (n - 6) * 0.66
        ring_r[n] = rad
        ax.add_patch(Circle((0, 0), rad, fill=False, lw=0.7,
                            color="#999999"))
        for i, s in enumerate(r["seats"]):
            th = math.pi / 2 + i * 2 * math.pi / n
            x, y = rad * math.cos(th), rad * math.sin(th)
            ax.plot(x, y, "o", ms=8.5,
                    color=CLASS_COLORS.get(s["class"], PURPLE))
            T(x + 0.17 * math.cos(th), y + 0.17 * math.sin(th),
              s["glyph"], ha="center", va="center", fontsize=7,
              color=INK)
        tier = ("ATTESTED + HYBRID" if "HYBRID" in r["tier"]
                else r["tier"])
        # Plate labels carry the carriers' SHORT forms (legibility at
        # dial scale); the full carrier names stand in the tables of
        # record and in the Upgrade Note — nothing is renamed.
        short = {6: "ARABIC", 7: "GREEK", 8: "TURKISH",
                 9: "DIVINE NINE", 10: "LATIN", 11: "FRENCH",
                 12: "ENGLISH (RP)", 13: "SANSKRIT"}
        T(0, rad + 0.22, f"{n} · {short[n]} · {tier}",
          ha="center", va="center", fontsize=7.5, color=INK,
          fontweight="bold")

    # -- the ghost seat: ḹ, hollow, OUTSIDE ring 13 -----------------
    # Seated on the 55° ray, clear of the top-axis label stack.
    gth = math.radians(50)
    gx, gy = (ring_r[13] + 0.52) * math.cos(gth), \
             (ring_r[13] + 0.52) * math.sin(gth)
    ax.plot(gx, gy, "o", ms=11, mfc="none", mec=GRAY, mew=1.4)
    T(gx + 0.32, gy + 0.10, "ḹ — GHOST SEAT · outside ring 13",
      ha="left", va="center", fontsize=7.5, color="#666666")

    # ================= THE FIVE PETALS + HEART ====================
    # Petal angles as drawn on v1: A top, then clockwise E, I, O, U.
    for k, m in enumerate(MOTHERS):
        th = math.pi / 2 - k * 2 * math.pi / 5
        cx, cy = 0.88 * math.cos(th), 0.88 * math.sin(th)
        petal = Ellipse((cx, cy), width=1.06, height=0.80,
                        angle=math.degrees(th) - 90,
                        facecolor="#fdf6dd", edgecolor=GOLD, lw=1.2)
        ax.add_patch(petal)
        T(cx, cy, m, ha="center", va="center", fontsize=15,
          color=INK, fontweight="bold")
    # the jeweled Heart: purple core, green gem ring — v1's center
    for k in range(8):
        th = k * 2 * math.pi / 8
        ax.plot(0.30 * math.cos(th), 0.30 * math.sin(th), "o", ms=5.5,
                color=GREEN)
    ax.add_patch(Circle((0, 0), 0.20, facecolor=PURPLE,
                        edgecolor=GOLD, lw=1.2))
    T(0, 0, "♥", ha="center", va="center", fontsize=10, color="white")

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
    # Hour seats, I at the top, clockwise — the dial's own dealing.
    # Shell markers: elongated tongue-petals at r 9.45, pointing out.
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
    fig.text(0.5, 0.898, "THE DIAL · v2 — UPGRADED 2026-12-08",
             ha="center", fontsize=11, color=PURPLE,
             fontweight="bold", fontproperties=font)

    fig.text(0.5, 0.118,
             "1 DIAL · 2 USES — SAME TUNING · NOT SAME DOING",
             ha="center", fontsize=12.5, color=INK,
             fontweight="bold", fontproperties=font)
    changes = (
        "CHANGES CARRIED BY v2 — (1) THE VOWEL CIRCLES seated around the five petals: rings 6–13, "
        "each labeled N · CARRIER · TIER, drawn from vowel_circles.json (the tables of record, 7b683b4) — "
        "gold = mother seats · purple = extensions · green = hybrids. "
        "(2) ḹ GHOST SEAT, hollow, outside ring 13 (Sanskrit): paradigm-required, essentially unattested — counting it makes 14, off the ladder. "
        "(3) THE 12 CLEO FRAME as the Possibility Map seats it: twelve drawn tongue stations (I–XI lettered · XII the drawn shell, no numeral of record), "
        "each with its path family and mark; station XII seats the VOWEL-COUNT AXIS — the Map's PENDING discharged, the Circles' tables having landed. "
        "UNCHANGED FROM v1: stations I–XI · cardinals + intercardinals · the five petals A E I O U · the jeweled Heart · the cross-hairs rings · the 2 Uses. "
        "PRIOR PLATE: PLATE-CLEO-DIAL.jpg (Dial v1) — stands as the dial's previous state, MARKED, NEVER VANISHED.")
    fig.text(0.5, 0.098, changes, ha="center", va="top", fontsize=7.6,
             color=INK, fontproperties=font, wrap=True,
             linespacing=1.5)

    fig.savefig(OUT, dpi=200, facecolor="white")
    print(f"PLATE: {OUT.name} struck — rings "
          f"{[r['n'] for r in rungs]}, stations {len(STATIONS)}, "
          f"petals {len(MOTHERS)}, seats drawn "
          f"{sum(len(r['seats']) for r in rungs)} + ghost 1")


if __name__ == "__main__":
    main()

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
