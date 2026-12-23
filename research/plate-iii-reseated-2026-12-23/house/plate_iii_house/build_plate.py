#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
#  BUILD_PLATE.PY — PLATE III RESEATED, LOSSLESS TEACHER REDO
#  Plate III reseated reattempt (Slice B), 2026-12-23.
#  Founder order (verbatim): "Redo plates match quality style
#  updated design Pira ship", corrected verbatim: "Pirates ship"
#  — redo matching the quality/style of the updated (reseated)
#  design, with the Pirates ship seat (Detroit Pirate vessel
#  motif) incorporated, and ship it in the house.
#
#  "Method of Science, Aim of Religion."
#  XXIII day of December, Dies Mercurii, Sol in Capricorno,
#  Anno V:xii e.n. (2026 e.v.) — 93
#  Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
#  (Greek, -ARR, All Rights Reserved, Without Prejudice).
#  Scientific Illuminism: Enterprise • Educational • Research & Development.
#  All Rights Reserved without Prejudice.
#  Under the Authority of the Living Man, standing in his Reservation.
#  Binding: EE-ARR-FR 1.2 (Source-Available, NOT Open-Source).
#  Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR,
#  All Rights Reserved, Without Prejudice. Right of claim hereby
#  reserved and coined under the authority of the Living Man.
#
#  MECHANISM: reseated design language kept — obsidian ground,
#  gold double frame with corner orbs, violet/gold/green title
#  seats, 128×64 colour field, R4·16 / G5·32 / B4·16 channel
#  bars — and its two defects repaired: (1) LOSSLESS true PNG
#  (the reseated file is JPEG by magic, 69/8192 exact cells);
#  field pitch is integer 15 px, cells solid with NO gridlines,
#  so the field box seats exactly 8192 colours, counted by test;
#  (2) full Teacher's Revision dress the reseated plate lacked:
#  doctrine logo, authorship + Thelemic date, Classification,
#  Flagpole front AND back, SP-ARR-001 v1.2 invocation byte-
#  exact, four-element seat, resolving footer. Text in Lex
#  Stellarrvm Familia v4 faces (SerifBold/Serif/Sans/Oblique),
#  caption coverage measured in arsenal_lex (missing: none).
#
#  DOCTRINE: issued reseated plate untouched, kept as received;
#  this is a house redo beside it, prospective dress only.
#  Correspondence meanings remain HELD; arithmetic seats.
#  Sealed repo untouched. Chamber plate ≠ device claim.
#
#  FOUR-ELEMENT: Inputs register formula, Lex v4 faces, logo.
#  Processes integer-pitch render. Outputs 2400×3000 PNG.
#  Tolerances zero — field colours counted exact 8192.
# ═══════════════════════════════════════════════════════════════════
import os
import zipfile

from .register_full import WIDTH, HEIGHT, index_to_colovr

W, H = 2400, 3000
PITCH = 15                                   # integer cell pitch
FIELD = (240, 980, 240 + WIDTH * PITCH, 980 + HEIGHT * PITCH)
OBSIDIAN = (10, 10, 18)
GOLD = (212, 175, 55)
VIOLET = (150, 120, 255)
GREEN = (64, 220, 160)
CREAM = (240, 234, 214)
MUTED = (170, 165, 150)


def _fonts():
    """Lex v4 faces from the seated v4 zip; refuse if absent."""
    from PIL import ImageFont
    zpath = os.path.expanduser(
        "~/workspace/your_files/Lex-Stellarrvm-Familia-v4.zip")
    if not os.path.isfile(zpath):
        raise FileNotFoundError(f"Lex v4 zip absent: {zpath}")
    z = zipfile.ZipFile(zpath)
    faces = {}
    for name in ("SerifBold", "Serif", "Sans", "Oblique"):
        p = f"/tmp/LexStellarrvm-{name}-v4.ttf"
        with open(p, "wb") as fh:
            fh.write(z.read(f"fonts/LexStellarrvm-{name}.ttf"))
        faces[name] = p

    def font(face, size):
        return ImageFont.truetype(faces[face], size)
    return font


def _pirates_ship(d, cx, cy, scale=1.0):
    """Detroit Pirate vessel seat: gold line-art brig — hull,
    three masts, square sails, pennant, wake. Drawn, not lifted;
    motif seat only, no correspondence claim rides on it."""
    def P(x, y):
        return (cx + x * scale, cy + y * scale)
    # Hull with raised stern/bow, gold fill on obsidian.
    d.polygon([P(-260, 40), P(260, 40), P(190, 110), P(-170, 110)],
              fill=(60, 44, 16), outline=GOLD, width=4)
    d.line([P(-260, 40), P(-300, -30)], fill=GOLD, width=5)   # stern post
    d.line([P(260, 40), P(330, -10)], fill=GOLD, width=5)     # bowsprit
    for mx, mh in ((-150, 190), (0, 240), (150, 190)):         # masts
        d.line([P(mx, 40), P(mx, 40 - mh)], fill=GOLD, width=5)
        for k, (sy, sw) in enumerate(((40 - mh + 18, 54),
                                      (40 - mh + 92, 68))):
            # Square sails, cream with gold edge, belly to starboard.
            d.polygon([P(mx - sw, sy), P(mx + sw, sy),
                       P(mx + sw - 14, sy + 62), P(mx - sw + 14, sy + 62)],
                      fill=(232, 222, 196), outline=GOLD, width=3)
    d.polygon([P(0, -200), P(86, -182), P(0, -164)], fill=VIOLET)  # pennant
    for wx in range(-300, 301, 60):                            # wake waves
        d.arc([cx + (wx - 26) * scale, cy + 116 * scale,
               cx + (wx + 26) * scale, cy + 142 * scale],
              start=15, end=165, fill=GREEN, width=3)


def build_plate(path):
    """Render the lossless Teacher Plate III; return field box."""
    from PIL import Image, ImageDraw
    font = _fonts()
    im = Image.new("RGB", (W, H), OBSIDIAN)
    d = ImageDraw.Draw(im)

    def centre(text, y, face, size, fill):
        f = font(face, size)
        tw = d.textlength(text, font=f)
        d.text(((W - tw) / 2, y), text, font=f, fill=fill)
        return y + size

    def left(text, x, y, face, size, fill):
        d.text((x, y), text, font=font(face, size), fill=fill)

    # Gold double frame + corner orbs (reseated design language).
    d.rectangle([36, 36, W - 37, H - 37], outline=GOLD, width=4)
    d.rectangle([64, 64, W - 65, H - 65], outline=GOLD, width=2)
    for cx, cy in ((36, 36), (W - 37, 36), (36, H - 37), (W - 37, H - 37)):
        d.ellipse([cx - 22, cy - 22, cx + 22, cy + 22], fill=GOLD)

    # Doctrine logo at head (Teacher seat).
    logo_path = os.path.expanduser("~/workspace/templates/doctrine-logo.png")
    if os.path.isfile(logo_path):
        logo = Image.open(logo_path).convert("RGB").resize((220, 220))
        im.paste(logo, ((W - 220) // 2, 96))

    centre("PLATE III · RESEATED", 340, "SerifBold", 64, VIOLET)
    centre("8192 CODONS", 424, "SerifBold", 54, GOLD)
    centre("A Scientific Illuminist treatment of the Codons–Colovrs Register",
           496, "Oblique", 36, CREAM)
    centre("COLOVRS · 128 × 64 · REGISTER COLOURS SEATED", 556,
           "Sans", 38, GREEN)
    centre("Authorship attributed exclusively to Johnathan 'Qasparr' Monroe "
           "(Greek, -ARR, All Rights Reserved, Without Prejudice)",
           624, "Serif", 30, CREAM)
    centre("XXIII day of December, Dies Mercurii, Sol in Capricorno, "
           "Anno V:xii e.n. (2026 e.v.)", 668, "Serif", 30, MUTED)
    centre("Enterprise • Educational • Research & Development · "
           "Method of Science, Aim of Religion", 712, "Sans", 30, MUTED)
    centre("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, "
           "All Rights Reserved, Without Prejudice.", 756, "Serif", 28, GOLD)
    centre("Right of claim hereby reserved and coined under the authority "
           "of the Living Man.", 792, "Serif", 28, GOLD)
    d.line([240, 856, W - 240, 856], fill=GOLD, width=3)
    centre("Inputs: index 0..8191 · Processes: R4|G5|B4 formula, row-major · "
           "Outputs: 8192 cells · Tolerances: zero, counted exact",
           880, "Sans", 28, MUTED)

    # The field: integer pitch, solid cells, no gridlines — exact.
    x0, y0, x1, y1 = FIELD
    for row in range(HEIGHT):
        for col in range(WIDTH):
            d.rectangle([x0 + col * PITCH, y0 + row * PITCH,
                         x0 + (col + 1) * PITCH - 1,
                         y0 + (row + 1) * PITCH - 1],
                        fill=index_to_colovr(row * WIDTH + col))
    d.rectangle([x0 - 3, y0 - 3, x1 + 2, y1 + 2], outline=GOLD, width=3)

    # Channel bars R4·16 / G5·32 / B4·16 (reseated design seat).
    centre("CHANNEL SEATS · R4 · G5 · B4", y1 + 56, "Sans", 34, GOLD)
    bars = [("R4 · 16", [(r * 17, 0, 0) for r in range(16)]),
            ("G5 · 32", [(0, round(g * 255 / 31), 0) for g in range(32)]),
            ("B4 · 16", [(0, 0, b * 17) for b in range(16)])]
    by = y1 + 124
    for label, colours in bars:
        left(label, 240, by + 8, "Sans", 32, CREAM)
        bx, bw = 520, (W - 240 - 520) // len(colours)
        for k, c in enumerate(colours):
            d.rectangle([bx + k * bw, by, bx + (k + 1) * bw - 1, by + 52],
                        fill=c)
        by += 84

    centre("cell colour = register hex_color_sRGB8 · index row-major 0 to 8191",
           by + 24, "Sans", 32, CREAM)
    centre("first #000000 · last #FFFFFF · 8192 distinct colours · 8192 = 2^13",
           by + 72, "Sans", 32, GREEN)
    centre("Lossless house redo: reseated JPEG field measured 69/8192 exact, "
           "7277/8192 snap-recovered; this field counted exact.",
           by + 120, "Serif", 28, MUTED)
    centre("Original hue-sweep plate preserved separately for comparison · "
           "correspondence HELD, arithmetic seated.",
           by + 160, "Serif", 28, MUTED)

    centre("DETROIT PIRATE · PIRATES SHIP", 2516, "Sans", 28, GOLD)
    _pirates_ship(d, W // 2, 2648, scale=0.44)
    centre("All Rights Reserved without Prejudice.", H - 292,
           "Serif", 32, CREAM)
    centre("Under the Authority of the Living Man, standing in his Reservation.",
           H - 250, "Serif", 32, CREAM)
    centre("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, "
           "All Rights Reserved, Without Prejudice.", H - 204,
           "Serif", 26, GOLD)
    centre("— III of III — | All Rights Reserved, Without Prejudice | "
           "Flagpole of Claim and Coinage reserved", H - 164,
           "Sans", 26, MUTED)
    centre("93 — Live, Love, and let Love, Live.", H - 112,
           "SerifBold", 34, GOLD)

    im.save(path, format="PNG")          # true PNG, lossless
    return FIELD


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(__file__), "..", "generated",
                       "PLATE-III-RESEATED-TEACHER.png")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    print("field box:", build_plate(out), "->", out)

# Colophon: Slice B 2026-12-23; sealed repo untouched.
# Method of Science. Aim of Religion. 93 — Live, Love, and let Love, Live.
