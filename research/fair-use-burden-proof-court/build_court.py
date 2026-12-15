#!/usr/bin/env python3
# 93 — THE FAIR USE BURDEN-OF-PROOF COURT, builder of record.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# XV day of December, Dies Martis, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism: Method of Science, Aim of Religion.
# Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
# Rights Reserved, Without Prejudice. Right of claim hereby reserved and
# coined under the authority of the Living Man.
#
# MECHANISM: recomputes every Tabvla seat in the English ordinal bank,
# refuses shipment if a printed seat parts, draws two house plates with
# PIL (no third-party character design anywhere), writes audit.json, and
# renders the Teacher's Revision PDF from the MAGVS markdown with logo
# head, plates appended, and resolving page footers. multi_cell always
# passes new_x=LMARGIN (the pen gotcha: default RIGHT leaves zero width).
# DOCTRINE: a gate without reasoning and proof prints as CLAIM and falls;
# this builder is the proof's arithmetic arm. Correspondence tier entire:
# the numbers court the metaphor, they do not crown it.
import json, os, textwrap
from PIL import Image, ImageDraw, ImageFont
from fpdf import FPDF, XPos, YPos

HERE = os.path.dirname(os.path.abspath(__file__))
PLATES = os.path.join(HERE, "plates")
os.makedirs(PLATES, exist_ok=True)

# --- Tabvla: ordinal bank, reasoning rides with the assignment ---
def weigh(word):
    # MECHANISM: A=1..Z=26, spaces and hyphens carry no seat.
    return sum(ord(c) - 64 for c in word.upper() if "A" <= c <= "Z")

TABVLA = {
    "MARVIN": 77,       # the name seat
    "FAIR USE": 79,     # doctrine seat, equal to REFERENCE, correspondence tier
    "REFERENCE": 79,    # open road, equal to doctrine seat
    "CENTERPIECE": 103, # amount seat made visible
    "BURDEN": 64,
    "PROOF": 70,
    "GATE": 33,
}
for word, expected in TABVLA.items():
    got = weigh(word)
    assert got == expected, f"TABVLA PARTS: {word} {got} != {expected}"

CLAIMS = {"VERIFIED": 6, "PARTED": 3, "DESCRIBED": 1, "NOT-SEATED": 1, "FAILS": 3}
assert sum(CLAIMS.values()) == 14, "claim tally parts"

audit = {
    "instrument": "THE FAIR USE BURDEN-OF-PROOF COURT — MAGVS",
    "date": "2026-12-15",
    "claims_frozen": 14,
    "verdicts": CLAIMS,
    "tabvla_ordinal": TABVLA,
    "vestigator": "7/7 Tabvla seats recompute exact; claim tally 14 exact",
    "boundary": {
        "open": ["name", "reference", "citation", "criticism", "idea of a Martian commander",
                 "original Heru-Ra-Ha figure"],
        "not_established": ["exact recognizable design as public centerpiece attraction",
                            "sale/merchandise/emblem use of exact design"],
        "stronger_described": ["small image as evidence inside documented criticism"],
    },
    "burdens": {
        "house_gate": "desk must supply reasoning and proof or gate prints CLAIM and falls",
        "federal_court": "fair-use proponent ordinarily bears burden (Campbell)",
    },
    "gate_disposition": "reference portion falls; narrowed centerpiece risk gate stands with proof; "
                        "categorical infringement claim would print CLAIM and fall",
}
with open(os.path.join(HERE, "audit.json"), "w") as f:
    json.dump(audit, f, indent=2)

# --- Plates: house-drawn, boundary coordinates, no character design ---
BG, INK, GOLD, GREEN, RED, MUTED = (247, 243, 234), (28, 24, 38), (176, 132, 32), (38, 110, 62), (150, 42, 42), (96, 90, 104)
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
def font(size, bold=False):
    return ImageFont.truetype(SERIF_B if bold else SERIF, size)

def plate(fname, title, rows, footer):
    img = Image.new("RGB", (1400, 1750), BG)
    d = ImageDraw.Draw(img)
    d.rectangle([28, 28, 1372, 1722], outline=GOLD, width=4)
    y = 70
    for line in textwrap.wrap(title, 34):
        d.text((700, y), line, font=font(54, True), fill=INK, anchor="ma"); y += 66
    y += 26
    for label, color, head, sub in rows:
        d.text((80, y), label, font=font(40, True), fill=color)
        hy = y
        for line in textwrap.wrap(head, 40):
            d.text((360, hy), line, font=font(40, True), fill=INK); hy += 50
        for line in textwrap.wrap(sub, 50):
            d.text((360, hy), line, font=font(32), fill=MUTED); hy += 42
        y = hy + 34
    d.text((700, 1635), footer, font=font(30, True), fill=INK, anchor="ma")
    d.text((700, 1680), "93 — Live, Love, and let Love, Live. $axoneme", font=font(28), fill=MUTED, anchor="ma")
    img.save(os.path.join(PLATES, fname))
    print(fname, "drawn")

plate("PLATE-I-THE-BOUNDARY.png", "PLATE I — THE BOUNDARY, ZERO-POINT", [
    ("OPEN", GREEN, "Name · reference · citation · criticism", "37 CFR 202.1: names and short phrases not copyrightable. No lift required."),
    ("OPEN", GREEN, "Idea of a Martian commander", "Original Heru-Ra-Ha figure built, posted, pushed. Idea free; exact expression is the seat."),
    ("PARTS", RED, "Exact design as centerpiece attraction", "Whole recognizable character, qualitative heart, public branded plate. Not established fair use."),
    ("PARTS", RED, "30-second / percentage safe harbor", "No statute seats it. Copyright Office: no legal rule permits a fixed amount."),
    ("HOLDS", GREEN, "Same law, media and individual", "Section 107 has no media-only category. Founder correct at the equality seat."),
    ("GATE", GOLD, "Desk gate narrowed, proof seated", "Reference portion falls. Centerpiece risk gate stands. Categorical claim would print CLAIM."),
], "boundaries printed · reasoning and proof entire")

plate("PLATE-II-FACTORS-TABVLA.png", "PLATE II — FOUR FACTORS · TABVLA", [
    ("F1", GOLD, "Purpose — PARTED", "New concept holds; vehicle/attraction and branded public use part. Warhol: new meaning not dispositive."),
    ("F2", RED, "Nature — ADVERSE", "Famous animated design: creative expression at the protected end."),
    ("F3", RED, "Amount — ADVERSE", "Whole character, the heart, at center. Thumbnails indexed; this attracts."),
    ("F4", GOLD, "Market — PARTED", "One post may substitute nothing; character licensing is the potential market courted."),
    ("79", GOLD, "FAIR USE 79 = REFERENCE 79", "MARVIN 77 flank, never rounded. CENTERPIECE 103 · GATE 33. Correspondence tier."),
    ("14", INK, "VERIFIED 6 · PARTED 3 · FAILS 3", "DESCRIBED 1 · NOT-SEATED 1. Vestigator recomputed exact."),
], "no manufactured 93 · flanks printed, never rounded")

# --- Teacher's Revision PDF ---
md = open(os.path.join(HERE, "THE-FAIR-USE-BURDEN-OF-PROOF-COURT-MAGVS.md")).read()
class PDF(FPDF):
    def footer(self):
        self.set_y(-15); self.set_font("DejaVu", "", 8)
        self.cell(0, 10, f"— {self.page_no()} of {{nb}} — | All Rights Reserved, "
                  "Without Prejudice | Flagpole of Claim and Coinage reserved", align="C")
pdf = PDF(); pdf.set_auto_page_break(True, 20)
pdf.add_font("DejaVu", "", SERIF)
pdf.add_font("DejaVu", "B", SERIF_B)
pdf.add_font("DejaVu", "I", SERIF)
pdf.add_page()
logo = os.path.expanduser("~/workspace/templates/doctrine-logo.png")
if os.path.exists(logo):
    pdf.image(logo, x=85, w=40); pdf.ln(42)
for line in md.splitlines():
    line = line.strip()
    if not line:
        pdf.ln(3); continue
    if line.startswith("# "):
        pdf.set_font("DejaVu", "B", 16)
        pdf.multi_cell(0, 9, line[2:], new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C")
    elif line.startswith("## "):
        pdf.ln(4); pdf.set_font("DejaVu", "B", 13)
        pdf.multi_cell(0, 8, line[3:], new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    elif line.startswith("*") and line.endswith("*"):
        pdf.set_font("DejaVu", "I", 11)
        pdf.multi_cell(0, 6.5, line.strip("*"), new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C")
    else:
        pdf.set_font("DejaVu", "", 10.5)
        pdf.multi_cell(0, 6, line, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
for p in ["PLATE-I-THE-BOUNDARY.png", "PLATE-II-FACTORS-TABVLA.png"]:
    pdf.add_page(); pdf.image(os.path.join(PLATES, p), x=15, w=180)
out = os.path.join(HERE, "THE-FAIR-USE-BURDEN-OF-PROOF-COURT-MAGVS.pdf")
pdf.output(out)
print(out, pdf.page_no(), "pages")
# Colophon: ARR/WP. Method of Science. Aim of Religion.
# 93 — Live, Love, and let Love, Live.
