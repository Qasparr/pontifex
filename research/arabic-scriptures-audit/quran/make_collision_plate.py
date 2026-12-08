#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "It is a collision, not a composition; the audit
# accounts it, and does not anoint it." — Strand B, §III.6, of the
# specimen this plate exhibits.
#
# MAKE_COLLISION_PLATE.PY — renders PLATE-ABC-COLLISION.png, the
# visual plate of the ABC Collision Deep Dive: both collision
# specimens at full size with their coordinates, the note-by-note
# anatomy of the Surah 91 rhyme frame, and the chance baselines.
# House plate style: purple / gold / green on obsidian, PIL.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in Sagittarius, dies Martis, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
#
# MECHANISM: Latin and note-letter content only. PIL does not
# shape Arabic script (no bidi/joining), so no Arabic glyph is
# rendered on the plate — Arabic spans live in the PDF, set in the
# Familia Arabic face with text shaping; the plate carries the
# specimens' ABC strings, coordinates, and numbers, which are the
# plate's evidentiary content. The limitation is printed here and
# in the instrument, never hidden behind tofu.
# =====================================================================

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
OUT = HERE / "PLATE-ABC-COLLISION.png"

OBSIDIAN = (10, 8, 18)
PURPLE = (123, 62, 196)
PURPLE_DEEP = (75, 0, 130)
GOLD = (255, 215, 0)
GREEN = (64, 200, 120)
CREAM = (238, 232, 216)
DIM = (168, 160, 190)

F66 = Path.home() / "workspace/pontifex/fonts/lex-stellarrvm-family-66"
DEJA = Path("/usr/share/fonts/truetype/dejavu")


def font(path, size):
    return ImageFont.truetype(str(path), size)


W, H = 1680, 1300
img = Image.new("RGB", (W, H), OBSIDIAN)
d = ImageDraw.Draw(img)

# frame
d.rectangle([18, 18, W - 18, H - 18], outline=PURPLE_DEEP, width=4)
d.rectangle([30, 30, W - 30, H - 30], outline=PURPLE, width=2)

f_title = font(F66 / "LexStellarrvm.ttf", 54)
f_sub = font(DEJA / "DejaVuSans.ttf", 27)
f_head = font(F66 / "LexStellarrvm.ttf", 36)
f_spec = font(DEJA / "DejaVuSansMono-Bold.ttf", 64)
f_body = font(DEJA / "DejaVuSans.ttf", 26)
f_small = font(DEJA / "DejaVuSans.ttf", 22)
f_mono = font(DEJA / "DejaVuSansMono.ttf", 24)

y = 58
d.text((W / 2, y), "THE ABC COLLISION — DEEP DIVE PLATE",
       font=f_title, fill=GOLD, anchor="ma")
y += 78
d.text((W / 2, y), "Quran · Tanzil Uthmani v1.1 · abjad-cyclic ABC filter "
       "(CONSTRUCTED) · Strand B finding, weighed",
       font=f_sub, fill=DIM, anchor="ma")

# ---- Specimen 1 ---------------------------------------------------
y += 84
d.text((70, y), "SPECIMEN 1 — SURAH 91 ASH-SHAMS · THE CORPUS'S "
       "CLEANEST COLLISION", font=f_head, fill=GREEN)
y += 58
d.text((70, y), "GAAEAFAEAF", font=f_spec, fill=GOLD)
d.text((760, y + 14), "10 notes · 2 occurrences", font=f_body,
       fill=CREAM)
y += 96
d.text((70, y), "91:4 -> 5   yaghshaha + wa-s-sama'      (offset 54)",
       font=f_mono, fill=CREAM)
y += 36
d.text((70, y), "91:5 -> 6   banaha + wa-l-ard          (offset 69)",
       font=f_mono, fill=CREAM)
y += 52
# anatomy strip: 10 cells; gold = frame-fixed (pos 2-8), green = seat
# coincidence (pos 1, 9, 10)
d.text((70, y), "ANATOMY — gold: fixed by the -ha rhyme frame + wa-l- "
       "article (7 of 10) · green: seat coincidences (3 of 10)",
       font=f_small, fill=DIM)
y += 40
cell = 62
x0 = 70
letters = "GAAEAFAEAF"
fixed = {1, 2, 3, 4, 5, 6, 7}   # 0-based positions 1..7 = notes 2..8
for i, ch in enumerate(letters):
    x = x0 + i * (cell + 8)
    col = GOLD if i in fixed else GREEN
    d.rectangle([x, y, x + cell, y + cell], outline=col, width=3)
    d.text((x + cell / 2, y + cell / 2), ch,
           font=font(DEJA / "DejaVuSansMono-Bold.ttf", 34),
           fill=col, anchor="mm")
    d.text((x + cell / 2, y + cell + 8), str(i + 1), font=f_small,
           fill=DIM, anchor="ma")
y += cell + 52
d.text((70, y), "Differing letters, same seats: sh/n -> G · s/a -> A · "
       "m/r -> F · fasila -ha in 15 of 15 ayahs",
       font=f_body, fill=CREAM)
y += 40
d.text((70, y), "Chance: P(>=2) = 1.3e-09 under letter independence — "
       "but 14.4% of rhyme-held shuffles collide",
       font=f_body, fill=CREAM)

# ---- Specimen 2 ---------------------------------------------------
y += 84
d.text((70, y), "SPECIMEN 2 — SURAH 18 AL-KAHF · THE FORMULA'S SHADOW",
       font=f_head, fill=GREEN)
y += 58
d.text((70, y), "EACFAEAE", font=f_spec, fill=GOLD)
d.text((640, y + 14), "8 notes · 5 occurrences", font=f_body,
       fill=CREAM)
y += 96
d.text((70, y), "4x verbatim formula al-hayat ad-dunya "
       "(18:28, 45, 46, 104) — prose, not collision",
       font=f_mono, fill=CREAM)
y += 36
d.text((70, y), "1x unrelated span at 18:77 lands on the formula's "
       "string — the collision proper",
       font=f_mono, fill=CREAM)
y += 52
d.text((70, y), "Chance: 22.5 colliding pairs expected at L=8 inside "
       "Surah 18 alone · 1,442 corpus-wide",
       font=f_body, fill=CREAM)
y += 40
d.text((70, y), "Boundary: Surah 55's 23-note refrain candidate fell "
       "at sieve (iv), word-carried [0.78, 0.96, 0.96]",
       font=f_body, fill=CREAM)

y += 84
d.line([70, y, W - 70, y], fill=PURPLE, width=2)
y += 26
d.text((W / 2, y), "VERDICT OF THE DEEP DIVE: BOTH SPECIMENS REPRODUCE",
       font=f_sub, fill=GOLD, anchor="ma")
y += 40
d.text((W / 2, y), "THE FINDING STANDS COLLISION, FULLY EXPLAINED · "
       "NOTHING ANOINTED", font=f_sub, fill=GOLD, anchor="ma")
y += 44
d.text((W / 2, y), "Precedent weighed beside: Song of Solomon "
       "EADEEEEEEFE (11 notes, 3 occ) — the Bible audit's cleanest "
       "collision, same class, same disposition",
       font=f_small, fill=DIM, anchor="ma")

img.save(OUT)
print(f"wrote {OUT} ({W}x{H})")

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
