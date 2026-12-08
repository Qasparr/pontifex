#!/usr/bin/env python3
# =============================================================================
# 93 — build_plates.py — PICATRIX / GHAYAT AL-HAKIM — STRIKE C PLATES
#
#   "Prove all things; hold fast that which is good."
#   — 1 Thessalonians 5:21
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 16° 37' Sagittarius (256° 37' ecliptical), Luna in 13° 01'
# Sagittarius (253° 01' ecliptical), dies Martis, Moon 10 / Day 12 of 28,
# Anno V:xii e.n. (2026 e.v.)
# Method of Science, Aim of Religion.
#
# MECHANISM: draws the three verdict-independent plates of the Picatrix
#   audit with PIL, in the Familia plate dress of record — purple
#   #4B0082 / gold #FFD700 / green on obsidian — following the road of
#   pontifex/research/axoneme-plate/draw_plates.py (PIL, Lex Stellarrvm
#   Serif faces, framed field, centred title block). Every number on a
#   plate face is copied from TABVLA.md, which cites its public source
#   per cell; no verdict number appears on any plate in this strike.
#
# DOCTRINE: Plate I is the road of the text (transmission). Plate II is
#   the four-books structure (7 + 12 + 12 + 9 = 40 chapters, Latin
#   recension per Pingree 1986). Plate III is the census at a glance,
#   with the NOT REACHED seat printed on its face where the Arabic
#   witness census could not be sourced whole. A plate that would need
#   Strike A/B tallies is NOT drawn here; it stands as a PLATE SEAT in
#   TABVLA.md §5 and VESTIGATOR.md §4.
#
# CONTENT TEST: Inputs — TABVLA.md tables (sourced cells only).
#   Processes — programmatic drawing; faces read back after render.
#   Outputs — three PNG plates in ./plates/. Tolerances — every count
#   printed on a plate equals its TABVLA cell; the NOT REACHED seat
#   prints wherever the census is incomplete.
#
# 93 — Live, Love, and let Love, Live.
# =============================================================================

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).parent
OUT = HERE / "plates"
OUT.mkdir(exist_ok=True)
FDIR = HERE.parents[2] / "fonts" / "lex-stellarrvm"
SERIF = str(FDIR / "LexStellarrvm-Serif.ttf")
BOLD = str(FDIR / "LexStellarrvm-SerifBold.ttf")

OBSIDIAN = (13, 9, 22)        # plate field — obsidian
PURPLE = (75, 0, 130)         # #4B0082 — house purple
PURPLE_HI = (106, 32, 168)    # lifted purple for panels
GOLD = (255, 215, 0)          # #FFD700 — house gold
GOLD_DIM = (201, 162, 39)
GREEN = (64, 190, 110)        # house green
CREAM = (243, 234, 211)
LAV = (203, 184, 232)
MUTE = (168, 156, 196)


def font(path, size):
    return ImageFont.truetype(path, size)


def ctext(d, cx, y, s, fnt, fill=CREAM):
    w = d.textlength(s, font=fnt)
    d.text((cx - w / 2, y), s, font=fnt, fill=fill)
    return y + fnt.size


def frame(d, W, H):
    d.rectangle([0, 0, W - 1, H - 1], fill=OBSIDIAN)
    d.rectangle([18, 18, W - 19, H - 19], outline=GOLD, width=3)
    d.rectangle([30, 30, W - 31, H - 31], outline=PURPLE_HI, width=1)
    for (x, y) in [(18, 18), (W - 19, 18), (18, H - 19), (W - 19, H - 19)]:
        d.ellipse([x - 7, y - 7, x + 7, y + 7], outline=GOLD, width=2)


def title_block(d, W, title, subtitle):
    y = ctext(d, W // 2, 54, title, font(BOLD, 56), GOLD)
    y = ctext(d, W // 2, y + 10, subtitle, font(SERIF, 27), LAV)
    d.line([W // 2 - 340, y + 16, W // 2 + 340, y + 16], fill=PURPLE_HI, width=2)
    return y + 36


def footer(d, W, H, s):
    ctext(d, W // 2, H - 78, s, font(SERIF, 23), MUTE)


# ------------------------------------------------------------ PLATE I
def plate_transmission():
    # Serpentine road: three stations on the upper rail, three on the
    # lower, so no caption ever shares a column with its neighbour.
    W, H = 2000, 1250
    img = Image.new("RGB", (W, H), OBSIDIAN)
    d = ImageDraw.Draw(img)
    frame(d, W, H)
    y = title_block(d, W, "PLATE I — THE TRANSMISSION",
                    "THE ROAD OF THE TEXT · GHAYAT AL-HAKIM → PICATRIX")
    nodes = [
        ("I", "AL-ANDALUS", "Arabic Ghaya composed\nfinished c. 348 AH / 959 CE\nMaslama al-Qurtubi\n(Fierro 1996)"),
        ("II", "CORDOBA → TOLEDO", "Alfonsine workshop\nArabic → Castilian, 1256\nprologue date\n(Pingree 1986)"),
        ("III", "CASTILE", "Castilian version — lost\nexcept fragments:\nVatican, Reg. lat. 1283a"),
        ("IV", "LATIN EUROPE", "Latin Picatrix from\nthe Castilian · 20+ MSS\nXIV–XVII c. · Ficino\nPico · Agrippa"),
        ("V", "THE WARBURG", "Ritter — Arabic text 1933\nRitter & Plessner —\nGerman 1962"),
        ("VI", "MODERN EDITIONS", "Pingree, Latin 1986\nAtallah, English 2002–08\nAttrell & Porreca 2019"),
    ]
    cols = [330, 1000, 1670]
    rows = [430, 800]
    pos = [(cols[0], rows[0]), (cols[1], rows[0]), (cols[2], rows[0]),
           (cols[2], rows[1]), (cols[1], rows[1]), (cols[0], rows[1])]
    # the road itself: across the top rail, down, back across the lower
    d.line([cols[0], rows[0], cols[2], rows[0]], fill=GOLD_DIM, width=4)
    d.line([cols[2], rows[0], cols[2], rows[1]], fill=GOLD_DIM, width=4)
    d.line([cols[2], rows[1], cols[0], rows[1]], fill=GOLD_DIM, width=4)
    for (cx, cy), (num, head, body) in zip(pos, nodes):
        yy = cy - 118
        yy = ctext(d, cx, yy, head, font(BOLD, 28), GREEN if num in ("I", "VI") else CREAM) + 10
        d.ellipse([cx - 46, yy, cx + 46, yy + 92], fill=PURPLE, outline=GOLD, width=3)
        ctext(d, cx, yy + 22, num, font(BOLD, 40), GOLD)
        yy += 108
        for line in body.split("\n"):
            yy = ctext(d, cx, yy, line, font(SERIF, 23), LAV) + 4
    ctext(d, W // 2, 1064,
          "TRANSLATION CHAIN: ARABIC → CASTILIAN → LATIN — THE LATIN IS TWO REMOVES FROM THE ARABIC",
          font(SERIF, 25), CREAM)
    ctext(d, W // 2, 1104,
          "TRANSLATOR NAMES PRINT WITH PINGREE'S QUESTION MARKS — SEE TABVLA §3",
          font(SERIF, 23), MUTE)
    footer(d, W, H, "PICATRIX AUDIT · STRIKE C · PLATE I — STRUCTURAL; NO VERDICT NUMBERS · SOURCES: TABVLA §3")
    img.save(OUT / "PLATE-I-TRANSMISSION.png")


# ------------------------------------------------------------ PLATE II
def plate_four_books():
    W, H = 2000, 1250
    img = Image.new("RGB", (W, H), OBSIDIAN)
    d = ImageDraw.Draw(img)
    frame(d, W, H)
    y = title_block(d, W, "PLATE II — THE FOUR BOOKS",
                    "THE STRUCTURE OF THE GHAYA · LATIN RECENSION, PINGREE 1986")
    books = [
        ("BOOK I", "7 CHAPTERS", "Of the heavens and the\neffects they cause through\nimages made under them",
         "Ch. 4 — the 28 Mansions\nof the Moon\nCh. 6 — man as microcosm"),
        ("BOOK II", "12 CHAPTERS", "Of the figures of the heavens,\nthe general motion of the\nsphere, and their effects",
         "Ch. 10 — stones & figures\nof the planets\nCh. 11 — figures of the decans"),
        ("BOOK III", "12 CHAPTERS", "Of the properties of planets\n& signs, their figures &\ncolours; speaking with\nthe spirits of the planets",
         "Ch. 1 — planets in plants,\nanimals & metals\nCh. 7 — drawing down power"),
        ("BOOK IV", "9 CHAPTERS", "Of the properties of spirits,\nwhat the art requires, and\nhow images & suffumigations\nhelp it",
         "Ch. 7 — extracts from the\nNabataean Agriculture\n(Ibn Wahshiyya)"),
    ]
    pw, ph, gap, top = 420, 700, 36, 300
    x = (W - (pw * 4 + gap * 3)) // 2
    for head, count, body, note in books:
        d.rectangle([x, top, x + pw, top + ph], fill=PURPLE, outline=GOLD, width=2)
        ctext(d, x + pw // 2, top + 30, head, font(BOLD, 40), GOLD)
        ctext(d, x + pw // 2, top + 92, count, font(BOLD, 32), GREEN)
        d.line([x + 40, top + 150, x + pw - 40, top + 150], fill=GOLD_DIM, width=2)
        yy = top + 180
        for line in body.split("\n"):
            yy = ctext(d, x + pw // 2, yy, line, font(SERIF, 24), CREAM) + 5
        yy += 18
        for line in note.split("\n"):
            yy = ctext(d, x + pw // 2, yy, line, font(SERIF, 22), LAV) + 4
        x += pw + gap
    ctext(d, W // 2, 1060, "7 + 12 + 12 + 9 = 40 CHAPTERS — PROLOGUE PLAN, PINGREE 1986, p. 2",
          font(BOLD, 30), CREAM)
    footer(d, W, H, "PICATRIX AUDIT · STRIKE C · PLATE II — STRUCTURAL; NO VERDICT NUMBERS · SOURCES: TABVLA §2")
    img.save(OUT / "PLATE-II-FOUR-BOOKS.png")


# ------------------------------------------------------------ PLATE III
def plate_census():
    W, H = 2000, 1250
    img = Image.new("RGB", (W, H), OBSIDIAN)
    d = ImageDraw.Draw(img)
    frame(d, W, H)
    y = title_block(d, W, "PLATE III — THE CENSUS AT A GLANCE",
                    "WITNESSES & EDITIONS · WHAT THE OPEN RECORD REACHES — AND WHERE IT STOPS")
    panels = [
        ("ARABIC GHAYA", GOLD, [
            "Named witnesses reached: 2",
            "Istanbul, Hagia Sophia 2443 (1612)",
            "Riyadh, KSU MS 5751 (XVIII c.)",
            "",
            "FULL ARABIC WITNESS CENSUS:",
            "NOT REACHED — printed, not filled",
            "(Ritter 1933 base MSS not",
            "enumerated in reached sources)",
        ]),
        ("LATIN PICATRIX", GREEN, [
            "BPHV headline: 20 manuscripts",
            "Entries enumerated there: 23",
            "(incl. fragments & excerpts)",
            "XIV–XVII c. · Firenze · Paris ·",
            "London · Kraków · Wien · Oxford",
            "",
            "Kraków BJ 793 — Pingree's plate",
            "source for planetary figures",
        ]),
        ("MODERN EDITIONS", GOLD, [
            "Ritter 1933 — Arabic text",
            "Ritter & Plessner 1962 — German",
            "Villegas 1982 — Spanish",
            "Pingree 1986 — Latin, critical",
            "Atallah 2002–08 — English (Ar.)",
            "Bakhouche 2003 — French (Lat.)",
            "Greer & Warnock 2011 — English",
            "Attrell & Porreca 2019 — English",
        ]),
    ]
    pw, ph, gap, top = 560, 640, 40, 300
    x = (W - (pw * 3 + gap * 2)) // 2
    for head, accent, lines in panels:
        d.rectangle([x, top, x + pw, top + ph], outline=accent, width=3)
        d.rectangle([x, top, x + pw, top + 84], fill=PURPLE)
        ctext(d, x + pw // 2, top + 22, head, font(BOLD, 33), GOLD)
        yy = top + 116
        for line in lines:
            col = GREEN if line.startswith("NOT REACHED") else CREAM
            f = font(BOLD, 25) if line.startswith("NOT REACHED") else font(SERIF, 25)
            yy = ctext(d, x + pw // 2, yy, line, f, col) + 8
        x += pw + gap
    ctext(d, W // 2, 1010,
          "CASTILIAN: SURVIVES IN FRAGMENTS ONLY — VATICAN, REG. LAT. 1283a",
          font(SERIF, 26), CREAM)
    ctext(d, W // 2, 1052,
          "HEBREW VERSION: ATTESTED IN SCHOLARSHIP (PLESSNER 1973) — WITNESS CENSUS NOT REACHED",
          font(SERIF, 23), MUTE)
    footer(d, W, H, "PICATRIX AUDIT · STRIKE C · PLATE III — CENSUS STATE AS REACHED 2026-12-08 · SOURCES: TABVLA §1")
    img.save(OUT / "PLATE-III-CENSUS.png")


# ------------------------------------------------------------ PLATE IV
# Assembly strike (2026-12-08): the tally of record from Strike A —
# VERIFIED 15 · PARTED 7 · DESCRIBED 6 · NOT-SEATED 2 · FAILS 2 = 32.
# Five verdict columns in the house five-verdict order (VESTIGATOR §4
# design); one chip per claim beneath its verdict; tally row at the foot.
def plate_tally():
    W, H = 2000, 1250
    img = Image.new("RGB", (W, H), OBSIDIAN)
    d = ImageDraw.Draw(img)
    frame(d, W, H)
    title_block(d, W, "PLATE IV — THE TALLY",
                "STRIKE A VERDICTS OVER CLAIMS C-01 – C-32 · TABVLA TABLE 4")
    cols = [
        ("VERIFIED", "15", GREEN, ["C-01", "C-02", "C-05", "C-06", "C-08",
                                    "C-10", "C-17", "C-18", "C-21", "C-24",
                                    "C-26", "C-27", "C-28", "C-29", "C-30"]),
        ("PARTED", "7", GOLD, ["C-03", "C-07", "C-09", "C-16", "C-22",
                               "C-25", "C-31"]),
        ("DESCRIBED", "6", LAV, ["C-11", "C-12", "C-13", "C-14", "C-15",
                                 "C-32"]),
        ("NOT-SEATED", "2", CREAM, ["C-19", "C-20"]),
        ("FAILS", "2", (232, 120, 120), ["C-04", "C-23"]),
    ]
    pw, gap, top, ph = 344, 26, 300, 660
    x = (W - (pw * 5 + gap * 4)) // 2
    for head, count, accent, chips in cols:
        d.rectangle([x, top, x + pw, top + ph], outline=accent, width=3)
        d.rectangle([x, top, x + pw, top + 150], fill=PURPLE)
        ctext(d, x + pw // 2, top + 24, head, font(BOLD, 31), GOLD)
        ctext(d, x + pw // 2, top + 66, count, font(BOLD, 54), accent)
        yy = top + 176
        for i in range(0, len(chips), 2):
            row = chips[i:i + 2]
            line = "   ".join(row)
            yy = ctext(d, x + pw // 2, yy, line, font(SERIF, 27), CREAM) + 10
        x += pw + gap
    ctext(d, W // 2, 1000,
          "TOTAL 32 — VERIFIED 15 · PARTED 7 · DESCRIBED 6 · NOT-SEATED 2 · FAILS 2",
          font(BOLD, 32), CREAM)
    ctext(d, W // 2, 1046,
          "TRANSLATORS C-19 / C-20 NOT-SEATED: PINGREE'S OWN “(?)” SURVIVES — NO SEAT TAKEN",
          font(SERIF, 24), MUTE)
    footer(d, W, H, "PICATRIX AUDIT · ASSEMBLY · PLATE IV — THE TALLY OF RECORD · SOURCES: THE-PICATRIX-AUDIT.md; TABVLA §4")
    img.save(OUT / "PLATE-IV-TALLY.png")


# ------------------------------------------------------------ PLATE V
# Assembly strike: Strike B's weighing headlines — title sums, the 0/30
# bridge scan, the Buqratis derivation, the ABC verdict with its scope law.
def plate_weighing():
    W, H = 2000, 1250
    img = Image.new("RGB", (W, H), OBSIDIAN)
    d = ImageDraw.Draw(img)
    frame(d, W, H)
    title_block(d, W, "PLATE V — THE WEIGHING",
                "PONTIFEX + ABC · STRIKE B · EACH WORD WEIGHED IN ITS OWN TONGUE")
    panels = [
        ("THE TITLE — ABJAD", GOLD, [
            "Ghayat al-Hakim (short title)",
            "= 1125",
            "Long title entire = 2781",
            "al-Hakim 109 = aḥaqq 109 (echo)",
            "Greek court parts: telos 605,",
            "sophos 1040 — title stays home",
        ]),
        ("THE BRIDGE SCAN", GREEN, [
            "Same-referent cross-bank pairs: 30",
            "BRIDGES: 0 OF 30",
            "najm (star) = 93 — a find,",
            "resonance only, no bridge claimed",
            "Shams (the Sun) = 400 — Arabic",
            "bank alone; no bridge claimed",
        ]),
        ("THE NAME", GOLD, [
            "Picatrix ← Buqrāṭīs (Book II.10)",
            "Buqrāṭīs = 382 — consensus",
            "derivation (Ritter; Thomann 1990)",
            "Hippocrates equation: FAILS",
            "PICATRIX Latin ordinal = 94;",
            "the English 100 refused",
        ]),
    ]
    pw, ph, gap, top = 560, 470, 40, 290
    x = (W - (pw * 3 + gap * 2)) // 2
    for head, accent, lines in panels:
        d.rectangle([x, top, x + pw, top + ph], outline=accent, width=3)
        d.rectangle([x, top, x + pw, top + 84], fill=PURPLE)
        ctext(d, x + pw // 2, top + 22, head, font(BOLD, 32), GOLD)
        yy = top + 112
        for line in lines:
            big = line.startswith(("= 1125", "BRIDGES", "Buqrāṭīs = 382"))
            f = font(BOLD, 27) if big else font(SERIF, 25)
            col = GREEN if big else CREAM
            yy = ctext(d, x + pw // 2, yy, line, f, col) + 8
        x += pw + gap
    yy = 806
    yy = ctext(d, W // 2, yy, "ABC VERDICT: UNBUILT — P1 ATALLAH VOL. I (67,550 NOTES, TVD 0.0415)",
               font(BOLD, 27), CREAM) + 6
    yy = ctext(d, W // 2, yy, "P2 ATTRELL & PORRECA (236,112 NOTES, TVD 0.0189)",
               font(BOLD, 27), CREAM) + 8
    yy = ctext(d, W // 2, yy, "SCOPE LAW: THE VERDICT BINDS ONLY THE TWO ENGLISH-TRANSLATION PORTIONS WEIGHED — ARABIC / LATIN ORIGINALS NOT REACHED",
               font(SERIF, 24), GOLD) + 8
    ctext(d, W // 2, yy, "TEXT'S OWN ARITHMETIC: 360° DIVISION PASS · MANSIONS' ROUNDED ARC DRIFTS 12′ — PRINTED, NOT SMOOTHED",
          font(SERIF, 24), MUTE)
    footer(d, W, H, "PICATRIX AUDIT · ASSEMBLY · PLATE V — STRIKE B HEADLINES · SOURCES: PONTIFEX-WEIGHING.md; ABC-ANALYSIS.md")
    img.save(OUT / "PLATE-V-WEIGHING.png")


if __name__ == "__main__":
    plate_transmission()
    plate_four_books()
    plate_census()
    plate_tally()
    plate_weighing()
    print("plates built:", sorted(p.name for p in OUT.glob("*.png")))
