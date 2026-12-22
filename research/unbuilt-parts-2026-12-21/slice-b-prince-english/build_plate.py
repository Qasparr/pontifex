#!/usr/bin/env python3
# 93
# Epigraph: "Method of Science, Aim of Religion."
# BVILD_PLATE.PY — Plate I: TVD coordinate of five Prince corpora against
# the frozen 0.05 floor (Italian BUILT; four English UNBUILT).
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XXI day of December, Dies Lunae, Sol in Sagittario, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
#
# MECHANISM: PIL bars read straight from audit.json (no hand-typed
# numbers); green = HOLDS/BUILT, red = PARTS/UNBUILT, gold = frozen
# floor line, per house plate colour convention (2026-12-15).
# Inputs: audit.json. Outputs: plates/PLATE-I-TVD-FLOOR.png.
# Tolerances: bar length linear in TVD, axis 0..0.07.
import json
import pathlib

from PIL import Image, ImageDraw, ImageFont

BASE = pathlib.Path(__file__).parent
AUDIT = json.loads((BASE / "audit.json").read_text())
ROWS = [("italian_reference", "ITALIAN (mother tongue)"),
        ("detmold_1882", "DETMOLD 1882"),
        ("thomson_1910", "THOMSON 1910"),
        ("ricci_1909", "RICCI 1909"),
        ("marriott_1908", "MARRIOTT 1908")]
W, H = 1400, 860
BG, INK, GOLD, GREEN, RED, MUTED = (
    (14, 12, 22), (238, 232, 216), (212, 160, 32),
    (64, 180, 96), (205, 72, 64), (160, 152, 140))
img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)


def font(size, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    for root in ("/usr/share/fonts/truetype/dejavu/", "/usr/share/fonts/"):
        try:
            return ImageFont.truetype(root + name, size)
        except OSError:
            continue
    return ImageFont.load_default()


d.text((60, 44), "THE PRINCE — ENGLISH RE-STRIKES", font=font(40, True), fill=INK)
d.text((60, 100), "ABC audit, frozen battery: TVD vs tongue frequency, floor 0.05",
       font=font(24), fill=MUTED)
x0, x1, top, rowh = 430, 1240, 190, 112
axis_max = 0.07
floor_x = x0 + (x1 - x0) * 0.05 / axis_max
for i, (key, label) in enumerate(ROWS):
    a = AUDIT["corpora"][key]
    y = top + i * rowh
    colour = GREEN if a["composition_built"] else RED
    d.text((60, y + 8), label, font=font(25, True), fill=INK)
    d.text((60, y + 42), f"{a['notes']:,} notes · E {a['modal_share']*100:.2f}%",
           font=font(20), fill=MUTED)
    bar_w = (x1 - x0) * a["tvd"] / axis_max
    d.rectangle([x0, y + 6, x0 + bar_w, y + 62], fill=colour)
    verdict = "BUILT" if a["composition_built"] else "UNBUILT"
    d.text((x0 + bar_w + 16, y + 16),
           f"TVD {a['tvd']:.4f}  {verdict}", font=font(24, True), fill=colour)
d.line([floor_x, top - 26, floor_x, top + 5 * rowh - 30], fill=GOLD, width=4)
d.text((floor_x - 70, top - 62), "FLOOR 0.05", font=font(22, True), fill=GOLD)
d.text((60, H - 92), "Key holds 26/26 and musical candidates > 0 in all five; "
       "English parts only at the TVD floor.", font=font(21), fill=MUTED)
d.text((60, H - 58), "Johnathan 'Qasparr' Monroe, ARR, Without Prejudice · "
       "Method of Science, Aim of Religion", font=font(19), fill=GOLD)
out = BASE / "plates/PLATE-I-TVD-FLOOR.png"
out.parent.mkdir(exist_ok=True)
img.save(out)
print("wrote", out)
# 93 — Live, Love, and let Love, Live.
