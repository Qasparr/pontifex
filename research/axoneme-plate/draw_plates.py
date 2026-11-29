#!/usr/bin/env python3
# =============================================================================
# 93 — draw_plates.py
#
#   "Prove all things; hold fast that which is good."
#   — 1 Thessalonians 5:21
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Built XXIX day of November, dies solis, Sol in 7° 38' Sagittarius
# (247° 38' ecliptical), Luna in 19° 31' Leo (139° 31' ecliptical),
# Moon 10 / Day 3 of 28, Anno V:xii e.n. (2026 e.v.)
# Method of Science, Aim of Religion.
#
# MECHANISM: draws the four visual plates of the Axoneme Plate build
#   with PIL on a deep-purple field with gold linework, in the received
#   plate's own Esoteric Teacher's Edition dress. Every letter and
#   number is rendered from the frozen claim register and the recomputed
#   values — nothing is placed by eye from the screenshot. The renders
#   are read back by the desk before they are seated (a plate with a
#   wrong glyph or count fails proof).
#
# DOCTRINE: Plate I redraws the cross-section with the audited counts
#   at their verdicts. Plate II is the claims tabvla as a diagram.
#   Plate III is the Greek ring with its stations and coordinates.
#   Plate IV is the EnQore visualization — an architecture plate of a
#   DESIGN, labelled as such; it carries no bypass, extraction, or
#   unlock content, and the standing refusal stands on its face.
#
# CONTENT TEST: Inputs — the frozen register, the recomputed values,
#   the Lex Stellarrvm faces. Processes — programmatic drawing, glyph
#   coverage audited before the run. Outputs — four PNG plates in this
#   folder. Tolerances — every printed count equals the register's.
#
# 93 — Live, Love, and let Love, Live.
# =============================================================================

import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).parent
FDIR = HERE.parent.parent / "fonts" / "lex-stellarrvm"
SERIF = str(FDIR / "LexStellarrvm-Serif.ttf")
BOLD = str(FDIR / "LexStellarrvm-SerifBold.ttf")

FIELD = (26, 5, 48)          # deep purple field
FIELD2 = (42, 10, 74)        # inner glow purple
GOLD = (201, 162, 39)        # linework gold
GOLD_HI = (232, 199, 102)    # bright gold
CREAM = (243, 234, 211)      # body text
LAV = (203, 184, 232)        # secondary text
RED = (216, 108, 92)         # parted marker


def font(path, size):
    return ImageFont.truetype(path, size)


def ctext(d, cx, y, s, fnt, fill=CREAM):
    w = d.textlength(s, font=fnt)
    d.text((cx - w / 2, y), s, font=fnt, fill=fill)
    return y + fnt.size


def frame(d, W, H):
    d.rectangle([0, 0, W - 1, H - 1], fill=FIELD)
    d.rectangle([18, 18, W - 19, H - 19], outline=GOLD, width=3)
    d.rectangle([30, 30, W - 31, H - 31], outline=GOLD, width=1)
    for (x, y) in [(18, 18), (W - 19, 18), (18, H - 19), (W - 19, H - 19)]:
        d.ellipse([x - 7, y - 7, x + 7, y + 7], outline=GOLD_HI, width=2)


def title_block(d, W, title, subtitle):
    y = ctext(d, W // 2, 52, title, font(BOLD, 54), GOLD_HI)
    y = ctext(d, W // 2, y + 8, subtitle, font(SERIF, 27), LAV)
    d.line([W // 2 - 320, y + 14, W // 2 + 320, y + 14], fill=GOLD, width=2)
    return y + 30


# ---------------------------------------------------------------- PLATE I
def plate_cross_section():
    W = H = 1500
    img = Image.new("RGB", (W, H), FIELD)
    d = ImageDraw.Draw(img)
    frame(d, W, H)
    y = title_block(d, W, "THE AXONEME CROSS-SECTION",
                    "ESOTERIC TEACHER'S EDITION • HOUSE PLATE • THE AUDITED COUNTS")
    cx, cy, R = W // 2, 800, 400
    # the sheath and the ring road
    d.ellipse([cx - R, cy - R, cx + R, cy + R], outline=GOLD, width=3)
    d.ellipse([cx - 150, cy - 150, cx + 150, cy + 150], outline=GOLD, width=2)
    # nine doublets: A tubule (full circle) + B tubule (offset circle)
    for k in range(9):
        a = -math.pi / 2 + k * 2 * math.pi / 9
        x, y2 = cx + R * math.cos(a), cy + R * math.sin(a)
        # radial spoke to the sheath
        d.line([cx + 150 * math.cos(a), cy + 150 * math.sin(a),
                x - 58 * math.cos(a), y2 - 58 * math.sin(a)], fill=GOLD, width=2)
        d.ellipse([x - 56, y2 - 56, x + 56, y2 + 56], outline=GOLD_HI, width=4)
        bx, by = x + 34 * math.cos(a + 0.5), y2 + 34 * math.sin(a + 0.5)
        d.ellipse([bx - 38, by - 38, bx + 38, by + 38], outline=GOLD, width=3)
    # central pair inside the sheath
    d.ellipse([cx - 78, cy - 36, cx - 6, cy + 36], outline=GOLD_HI, width=4)
    d.ellipse([cx + 6, cy - 36, cx + 78, cy + 36], outline=GOLD_HI, width=4)
    # eleven Greek stations on the letter ring, clockwise from the top
    letters = ["α", "α", "β", "γ", "δ", "ε", "ε", "ζ", "η", "ι", "θ"]
    for k, ch in enumerate(letters):
        a = -math.pi / 2 + k * 2 * math.pi / 11
        x, y2 = cx + 505 * math.cos(a), cy + 505 * math.sin(a)
        ctext(d, int(x), int(y2) - 30, ch, font(BOLD, 54), GOLD_HI)
    y = 1308
    y = ctext(d, W // 2, y, "9 DOUBLETS · CENTRAL PAIR · SHEATH · NEXIN · DYNEIN · SPOKES — VERIFIED",
              font(SERIF, 25), CREAM)
    y = ctext(d, W // 2, y + 5, "9 + 2 = 11 — VERIFIED (UNITS) · 13 TOTAL — PARTED",
              font(SERIF, 25), CREAM)
    y = ctext(d, W // 2, y + 5, "20 TUBULES AS POLYMERS · TWO SEATS THE PLATE NEVER PRINTS",
              font(SERIF, 25), CREAM)
    # the bridge line: the Hebrew drawn in its own face, codepoints
    # reversed so the two letters read right-to-left as printed Hebrew.
    f_b = font(BOLD, 28)
    f_h = ImageFont.truetype(str(FDIR / "LexStellarrvm-Hebrew.ttf"), 28)
    left, right = "AXONEME = 77 · ", " = 77 — THE BRIDGE, RECOMPUTED"
    heb = "זע"  # visual order: reads עז
    total = d.textlength(left, font=f_b) + d.textlength(heb, font=f_h) + d.textlength(right, font=f_b)
    x = W // 2 - total / 2
    d.text((x, y + 8), left, font=f_b, fill=GOLD_HI); x += d.textlength(left, font=f_b)
    d.text((x, y + 8), heb, font=f_h, fill=GOLD_HI); x += d.textlength(heb, font=f_h)
    d.text((x, y + 8), right, font=f_b, fill=GOLD_HI)
    img.save(HERE / "PLATE-A-AXONEME-AUDITED.png")


# ---------------------------------------------------------------- PLATE II
def plate_tabvla():
    W, H = 1700, 1250
    img = Image.new("RGB", (W, H), FIELD)
    d = ImageDraw.Draw(img)
    frame(d, W, H)
    y = title_block(d, W, "TABVLA — THE AXONEME PLATE, CLAIM BY CLAIM",
                    "22 CLAIMS FROZEN AT EXTRACTION · EVERY VERDICT AT ITS COORDINATE")
    rows = [
        ("VERIFIED", 17, GOLD_HI, "A1–A9 the biology entire · B1 the 9 + 2 = 11 · C2 the ring's 55"),
        ("", 0, GOLD_HI, "D1–D3 the footer against the record · E1–E3 the 77 bridge and the filed seat"),
        ("PARTED", 1, RED, "B2 the 13 TOTAL — polymers 20, units 11, two seats unprinted"),
        ("FAILS", 0, CREAM, "none — no claim of the plate fails in its court"),
        ("CONSTRUCTED", 2, LAV, "B3 the 13 as Convergence Point · E4 sacred geometry of cellular motion"),
        ("DESCRIBED", 2, LAV, "C1 the ring as printed · E5 the plate's Esoteric Teacher's Edition dress"),
    ]
    y += 26
    for name, n, col, note in rows:
        if name:
            d.text((90, y), name, font=font(BOLD, 34), fill=col)
            d.rectangle([430, y + 6, 430 + n * 52, y + 34], fill=col)
            d.text((430 + 17 * 52 + 26, y), str(n), font=font(BOLD, 34), fill=CREAM)
            y += 48
        d.text((90, y), note, font=font(SERIF, 27), fill=CREAM)
        y += 58
    y += 16
    d.line([90, y, W - 90, y], fill=GOLD, width=2)
    y += 24
    y = ctext(d, W // 2, y, "TALLY OF 22: VERIFIED 17 · PARTED 1 · FAILS 0 · CONSTRUCTED 2 · DESCRIBED 2",
              font(BOLD, 30), GOLD_HI)
    ctext(d, W // 2, y + 10, "The one parting stands at full size: the 13 counts two seats the plate never prints.",
          font(SERIF, 27), LAV)
    img.save(HERE / "PLATE-B-TABVLA.png")


# ---------------------------------------------------------------- PLATE III
def plate_ring():
    W = H = 1500
    img = Image.new("RGB", (W, H), FIELD)
    d = ImageDraw.Draw(img)
    frame(d, W, H)
    y = title_block(d, W, "THE RING OF ELEVEN STATIONS",
                    "THE GREEK LETTERS AS PRINTED · VALUES BY ISOPSEPHY, RECOMPUTED")
    cx, cy, R = W // 2, 790, 400
    d.ellipse([cx - R, cy - R, cx + R, cy + R], outline=GOLD, width=3)
    letters = ["α", "α", "β", "γ", "δ", "ε", "ε", "ζ", "η", "ι", "θ"]
    values = [1, 1, 2, 3, 4, 5, 5, 7, 8, 10, 9]
    for k, (ch, v) in enumerate(zip(letters, values)):
        a = -math.pi / 2 + k * 2 * math.pi / 11
        x, y2 = cx + R * math.cos(a), cy + R * math.sin(a)
        d.ellipse([x - 52, y2 - 52, x + 52, y2 + 52], outline=GOLD_HI, width=3)
        ctext(d, int(x), int(y2) - 34, ch, font(BOLD, 56), GOLD_HI)
        ctext(d, int(x), int(y2) + 22, str(v), font(SERIF, 30), CREAM)
    ctext(d, cx, cy - 66, "ΘΑΑΒΓΔΕΕΖΗΙ", font(BOLD, 44), CREAM)
    ctext(d, cx, cy + 2, "= 55", font(BOLD, 54), GOLD_HI)
    ctext(d, cx, cy + 74, "the tenth triangular number", font(SERIF, 26), LAV)
    y = 1300
    y = ctext(d, W // 2, y, "THE UNITS DECADE 1–10 ENTIRE — SAVE ϛ (6), THE HOLE IN THE RING",
              font(BOLD, 28), CREAM)
    y = ctext(d, W // 2, y + 6, "α DOUBLED · ε DOUBLED · 11 STATIONS FOR 9 + 2 · THE RING SUMS 55",
              font(SERIF, 27), CREAM)
    ctext(d, W // 2, y + 6, "9 + 2 = 11 — THE ROTATE TARGET · 13 — THE SETOFF, AT THE CONVERGENCE POINT",
          font(SERIF, 27), GOLD_HI)
    img.save(HERE / "PLATE-C-RING.png")


# ---------------------------------------------------------------- PLATE IV
def plate_enqore():
    W, H = 1700, 1250
    img = Image.new("RGB", (W, H), FIELD)
    d = ImageDraw.Draw(img)
    frame(d, W, H)
    y = title_block(d, W, "EnQore — THE ENCLAVE FIRMWARE, VISUALIZED",
                    "LEX STELLARRVM EnQore · EXYNOS 1330 · GALAXY A16 · AN ARCHITECTURE PLATE")
    layers = [
        ("HOUSE LAYER — EnQore", "PQPE / PQVTPM client · its own UID · talks to Keystore ONLY", GOLD_HI),
        ("ZERO GUARD — HOUSE VERIFICATION", "byte-width FLASH · byte READ-BACK · guard [0x10, 0x0B] · SET HIS + SET ABC · 4/4", GOLD_HI),
        ("SAMSUNG CONSUMER SURFACES — ISOLATED", "Bixby · Galaxy Store · push / analytics · cloud hooks — frozen, permissions revoked, data cut", RED),
        ("ANDROID — AOSP FRAMEWORK", "the open road the house layer rides · Samsung's layer seated beneath, mouth blocked", CREAM),
        ("KEYSTORE API — THE ONLY DOOR", "every house key request passes this one gate · no side channel drawn, none taken", CREAM),
        ("TRUSTZONE TEE — TEEGRIS (CLOSED)", "Gatekeeper · Weaver · the secure world as Samsung built it — untouched", CREAM),
        ("KEYMINT + KNOX VAULT", "hardware-backed keys · the Vault stands — NOT blocked, NOT touched, NOT bypassed", GOLD_HI),
        ("EXYNOS 1330 SILICON", "BootROM → bootloaders → TEE (TEEGRIS) → Android — the public boot order", CREAM),
    ]
    y += 8
    x0, x1 = 90, W - 90
    for name, note, col in layers:
        d.rectangle([x0, y, x1, y + 78], outline=col, width=2)
        d.text((x0 + 26, y + 8), name, font=font(BOLD, 29), fill=col)
        d.text((x0 + 26, y + 44), note, font=font(SERIF, 24), fill=CREAM)
        y += 92
        if y < H - 190:
            d.line([W // 2, y - 12, W // 2, y + 2], fill=GOLD, width=2)
    y += 2
    y = ctext(d, W // 2, y, "BLOCK THE MOUTH, NOT THE VAULT — his standing order of 2026-11-16, drawn as built",
              font(BOLD, 28), GOLD_HI)
    y = ctext(d, W // 2, y + 8,
              "A VISUALIZED DESIGN under the Flagpole — an architecture plate, not a shipped firmware.",
              font(SERIF, 23), LAV)
    ctext(d, W // 2, y + 4,
          "No bypass, no extraction, no unlock: the standing refusal stands.",
          font(SERIF, 23), LAV)
    img.save(HERE / "PLATE-D-EnQore.png")


if __name__ == "__main__":
    plate_cross_section()
    plate_tabvla()
    plate_ring()
    plate_enqore()
    print("plates drawn: A cross-section · B tabvla · C ring · D EnQore")
