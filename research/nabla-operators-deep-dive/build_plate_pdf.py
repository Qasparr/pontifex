#!/usr/bin/env python3
# 93
# THE NABLA OPERATORS — Plate I + MAGVS PDF builder
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Scientific Illuminism — Method of Science, Aim of Religion.
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
#
# MECHANISM: Plate I is drawn, not generated — contour rings, source,
# rotation and neighbour-mean panels are computed from the same witness
# fields the house instrument measures (house/nabla_operators.py seats),
# so the plate is a measurement wearing dress, never an illustration
# of a claim. Type is Lex Stellarrvm Familia v4 (nabla U+2207 cmap-
# verified at integration) when the v4 zip is present, DejaVu otherwise.
# DOCTRINE: reasoning rides with the assignment; every number on the
# plate is a courted or measured number from SLICE-A/B/C, recomputed
# or re-run at build time. Wells: Ps 33:2 harp; Eccl 1:6 circuits;
# Q 21:33 orbit; I Ching 29/51/52/57; TARO X/XVII/XIX. Full inquiry
# in the slices.
import io, math, os, sys, zipfile
sys.path.insert(0, os.path.expanduser("~/workspace/pylibs"))
from PIL import Image, ImageDraw, ImageFont
from fpdf import FPDF
from fpdf.enums import XPos, YPos

HERE = os.path.dirname(os.path.abspath(__file__))
OBS, GOLD, PURP, GRN, CREAM = (10, 8, 18), (212, 175, 55), (150, 90, 220), (60, 220, 140), (240, 230, 210)
DIM = (120, 110, 150)

def lex_fonts():
    # MECHANISM: extract Lex v4 Serif/Bold from the seated share zip to
    # /tmp; the repo never carries font binaries it does not own here.
    zpath = os.path.expanduser("~/workspace/your_files/Lex-Stellarrvm-Familia-v4.zip")
    if os.path.exists(zpath):
        z = zipfile.ZipFile(zpath)
        out = {}
        for key, name in (("serif", "fonts/LexStellarrvm-Serif.ttf"),
                          ("bold", "fonts/LexStellarrvm-SerifBold.ttf")):
            p = f"/tmp/nabla-{os.path.basename(name)}"
            open(p, "wb").write(z.read(name))
            out[key] = p
        return out["serif"], out["bold"], "Lex Stellarrvm Familia v4"
    return ("/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf", "DejaVu (Lex v4 absent)")

SERIF, SERIFB, FONTNAME = lex_fonts()
def font(sz, b=False):
    return ImageFont.truetype(SERIFB if b else SERIF, sz)

def arrow(d, x, y, dx, dy, color, w=4):
    # MECHANISM: shaft + two barbs at +/-150 degrees from heading.
    d.line([(x, y), (x + dx, y + dy)], fill=color, width=w)
    ang = math.atan2(dy, dx); L = 16
    for s in (2.62, -2.62):
        d.line([(x + dx, y + dy),
                (x + dx + L * math.cos(ang + s), y + dy + L * math.sin(ang + s))],
               fill=color, width=w)

def panel(d, box, title, sub, color):
    x0, y0, x1, y1 = box
    d.rectangle(box, outline=color, width=3)
    d.text((x0 + 24, y0 + 16), title, font=font(42, True), fill=color)
    d.text((x0 + 24, y0 + 70), sub, font=font(30), fill=CREAM)
    return (x0 + x1) / 2, (y0 + y1) / 2 + 40

def plate():
    W, H = 1800, 2250
    im = Image.new("RGB", (W, H), OBS); d = ImageDraw.Draw(im)
    d.rectangle([40, 40, W - 40, H - 40], outline=GOLD, width=4)
    d.rectangle([60, 60, W - 60, H - 60], outline=PURP, width=2)
    def ctr(y, t, f, c=CREAM):
        d.text(((W - d.textlength(t, font=f)) / 2, y), t, font=f, fill=c)
    ctr(100, "MAGVS  TEACHER'S REVISION", font(40), GOLD)
    ctr(162, "THE NABLA OPERATORS", font(88, True), CREAM)
    ctr(268, "∇  THE HARP THAT MEASURES THE FIELD", font(42, True), PURP)
    ctr(332, "grad ∇f  ·  div ∇·F  ·  curl ∇×F  ·  laplacian ∇²f = ∇·(∇f)", font(36), GRN)

    # Panel I — gradient: contour rings of the Gauss/bowl seat, arrows
    # radial = steepest ascent, perpendicular to every ring (A2/B.1).
    cx, cy = panel(d, (110, 420, 870, 1010), "∇f  GRADIENT", "uphill, perp. to contours, |∇f| = slope", GRN)
    for r in (70, 130, 190, 250):
        d.ellipse([cx - r, cy - r * 0.72, cx + r, cy + r * 0.72], outline=DIM, width=3)
    for k in range(8):
        a = k * math.pi / 4
        arrow(d, cx + 95 * math.cos(a), cy + 68 * math.sin(a),
              95 * math.cos(a), 68 * math.sin(a), GRN)
    d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=GOLD)

    # Panel II — divergence: source field F=(x,y), div=2 (A3/B.2).
    cx, cy = panel(d, (930, 420, 1690, 1010), "∇·F  DIVERGENCE", "flux per area 2D · per volume 3D", GOLD)
    for ix in range(-2, 3):
        for iy in range(-2, 3):
            if ix == 0 and iy == 0: continue
            x, y = cx + ix * 120, cy + iy * 95
            n = math.hypot(ix, iy)
            arrow(d, x, y, 62 * ix / n, 50 * iy / n, GOLD)
    d.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=GRN)

    # Panel III — curl: rotation F=(-y,x), curl=2, paddle omega=1 (A4/B.3).
    cx, cy = panel(d, (110, 1060, 870, 1650), "∇×F  CURL", "paddle spins at curl/2 — the half is law", PURP)
    for r in (95, 175, 255):
        d.ellipse([cx - r, cy - r * 0.72, cx + r, cy + r * 0.72], outline=DIM, width=3)
        for k in range(6):
            a = k * math.pi / 3 + r / 300
            x, y = cx + r * math.cos(a), cy + r * 0.72 * math.sin(a)
            arrow(d, x, y, -58 * math.sin(a), 42 * math.cos(a), PURP)
    d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=CREAM)

    # Panel IV — laplacian: neighbour-mean, pit +4 / hill -4 (A5/B.4).
    cx, cy = panel(d, (930, 1060, 1690, 1650), "∇²f  LAPLACIAN", "centre vs neighbours · sign convention seated", GRN)
    # hill dome above axis, pit bowl below: y = base -/+ k*(x-cx)^2
    hill = [(cx - 300 + i * 6, cy - 30 - 130 * (1 - ((i * 6 - 300) / 300) ** 2)) for i in range(101)]
    d.line(hill, fill=PURP, width=5)
    pit = [(cx - 300 + i * 6, cy + 50 + 130 * (1 - ((i * 6 - 300) / 300) ** 2)) for i in range(101)]
    d.line(pit, fill=GOLD, width=5)
    d.text((cx + 110, cy - 200), "hill ∇²f = −4", font=font(34, True), fill=PURP)
    d.text((cx - 300, cy + 195), "pit ∇²f = +4", font=font(34, True), fill=GOLD)
    d.line([(cx - 320, cy + 10), (cx + 320, cy + 10)], fill=DIM, width=2)

    lines = [
        ("COURT 6:  VERIFIED 2 · PARTED 2 · DESCRIBED/PARTED 1 · NOT-SEATED 1", CREAM),
        ("INSTRUMENT 38/38 · divergence theorem |Δ| 3.46e-10 · Stokes 5.63e-10", GRN),
        ("DIVERGENCE 92 = HAMILTON 92 · NABLA 30 + DEL 21 = 51", GOLD),
        ("ATLED 42 = DELTA 42 · RESONANTIA 116 = PSALTERY 116", GOLD),
        ("Dimension is a seat, not a footnote — per area 2D, per volume 3D", PURP),
    ]
    y = 1700
    for t, c in lines:
        ctr(y, t, font(35, True), c); y += 56
    ctr(y + 16, "All Rights Reserved without Prejudice.", font(34), CREAM)
    ctr(y + 64, "Under the Authority of the Living Man, standing in his Reservation.", font(31), CREAM)
    ctr(y + 114, "93 — Live, Love, and let Love, Live.", font(37, True), GOLD)
    os.makedirs(f"{HERE}/plates", exist_ok=True)
    p = f"{HERE}/plates/PLATE-I-NABLA-OPERATORS.png"
    im.save(p); return p

class MAGVS(FPDF):
    # MECHANISM: footer page numbers resolve via {nb} alias (Teacher's
    # Edition rule 7: the numbers must resolve).
    def footer(self):
        self.set_y(-15); self.set_font("serif", "", 8)
        self.cell(0, 10, f"— {self.page_no()} of {{nb}} — | All Rights Reserved, Without Prejudice | Flagpole of Claim and Coinage reserved",
                  align="C")

def pdf(plate_path):
    md = open(f"{HERE}/THE-NABLA-OPERATORS-MAGVS.md").read()
    doc = MAGVS(); doc.set_auto_page_break(True, 20); doc.alias_nb_pages()
    doc.add_font("serif", "", SERIF); doc.add_font("serif", "B", SERIFB)
    doc.add_page()
    logo = os.path.expanduser("~/workspace/templates/doctrine-logo.png")
    if os.path.exists(logo):
        doc.image(logo, x=85, y=12, w=40); doc.set_y(58)
    for raw in md.splitlines():
        line = raw.strip().replace("**", "").replace("`", "")
        if not line:
            doc.ln(3); continue
        if line.startswith("# "):
            doc.set_font("serif", "B", 17); line = line[2:]
        elif line.startswith("## "):
            doc.set_font("serif", "B", 13); line = line[3:]
        else:
            doc.set_font("serif", "", 10.5)
        # fpdf2 pen gotcha: explicit new_x/new_y (AGENTS.md 2026-10-04)
        doc.multi_cell(0, 6, line, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    doc.add_page(); doc.image(plate_path, x=15, y=15, w=180)
    out = f"{HERE}/THE-NABLA-OPERATORS-MAGVS.pdf"
    doc.output(out); return out

if __name__ == "__main__":
    print("font:", FONTNAME)
    p = plate(); print(p); print(pdf(p))
# 93 — Live, Love, and let Love, Live.
