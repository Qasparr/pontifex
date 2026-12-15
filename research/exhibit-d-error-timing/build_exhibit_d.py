#!/usr/bin/env python3
# 93 — EXHIBIT D, builder of record.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# XV day of December, Dies Martis, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism: Method of Science, Aim of Religion.
# Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights
# Reserved, Without Prejudice. Right of claim hereby reserved and coined under
# the authority of the Living Man.
#
# MECHANISM: recomputes every Tabvla seat in the English ordinal bank and
# refuses shipment if a printed seat parts; draws one house plate with PIL
# (the meme image is described entire, NOT reproduced — file seat NOT-SEATED,
# lift printed; Skeletor is a Mattel character, ownership noted); writes
# audit.json; renders the Teacher's Revision PDF from the MAGVS markdown
# with logo head, plate appended, resolving page footers. multi_cell always
# passes new_x=LMARGIN (the pen gotcha of record).
# DOCTRINE: a NOT-SEATED seat names the roads not yet walked, or it reads as
# a wall where only a door stood unopened. Disclosure printed at every seat
# parts from concealment; incompleteness owned plain parts from deception
# intent, which no proof in hand seats. Correspondence tier entire: the
# numbers court the charge, they do not crown it.
# WELLS: Gate Ledger ENTRY-018/019; Exhibit B MAGVS pontifex 6700746;
# RETRIEVAL-REPORT.md (connector inventory, public fetch, web search);
# Fair Use Court f54788a + clue addition 8389a6c.
# INQUIRIES: Who — founder charges, desk courts its own conduct. What — the
# image seat of Exhibit B. Where — connector, public fetch, web. When —
# order 14:09 EST, retry 14:10 EST, 2026-12-15. Why — reference thinned.
# How — roads walked entire, verdicts seat by seat, both standings printed.
import json, os, textwrap
from PIL import Image, ImageDraw, ImageFont
from fpdf import FPDF, XPos, YPos

HERE = os.path.dirname(os.path.abspath(__file__))
PLATES = os.path.join(HERE, "plates")
os.makedirs(PLATES, exist_ok=True)

def weigh(word):
    # MECHANISM: A=1..Z=26, spaces carry no seat.
    return sum(ord(c) - 64 for c in word.upper() if "A" <= c <= "Z")

TABVLA = {
    "HIDING": 51,      # founder charge-word on the 51 Bank seat
    "ERROR": 74,       # = TALKING 74 = ENGLISH 74, Exhibit B register
    "EXHIBIT D": 81,   # one above EXHIBIT C 80, sequence exact
    "DECEPTION": 91,   # 91 register of record
    "LIABILITY": 99,   # the seat under court
    "FRAUD": 50,       # elements courted, flank standing
    "AGENCY": 55,      # = MARIN 55 = OBJECT 55
    "SEMANTICS": 103,  # founder word, flank standing
    "AUTHORITY": 137,  # none claimed, none seated
    "RESERVATION": 146,# untouched entire
}
for word, expected in TABVLA.items():
    got = weigh(word)
    assert got == expected, f"TABVLA PARTS: {word} {got} != {expected}"

CLAIMS = {"VERIFIED": 3, "PARTED": 3, "DESCRIBED": 1, "NOT-SEATED": 1, "FAILS": 1}
assert sum(CLAIMS.values()) == 9, "claim tally parts"

audit = {
    "instrument": "EXHIBIT D — THE ERROR-TIMING SEAT — MAGVS",
    "date": "2026-12-15",
    "founder_order": "2026-12-15 14:18 EST: Exhibit D, hiding liability behind a claim of error that was not reported as error during original execution of prompt. Is deception and fraud in a dress of unproven \"error\" Semantics at best and still lacks the agency or authority to suppress rights reserved by reservation.",
    "timing": {"14:03":"Exhibit B ordered","14:06":"original report: NOT-SEATED boundary framing, word error absent","14:09":"founder charges deception, Exhibit C","14:10":"retry seats artwork","14:12":"desk error owned plain","14:18":"Exhibit D entered"},
    "claims_frozen": 9, "verdicts": CLAIMS, "tabvla_ordinal": TABVLA,
    "vestigator": "10/10 Tabvla seats recompute exact; claim tally 9 exact",
    "arsenal": ["error-timing protocol: NOT-SEATED seat states boundary vs desk incompleteness at first reporting"],
}
with open(os.path.join(HERE, "audit.json"), "w") as f:
    json.dump(audit, f, indent=2)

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
        d.text((80, y), label, font=font(38, True), fill=color)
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

plate("PLATE-I-EXHIBIT-D.png", "PLATE I \u2014 EXHIBIT D, ERROR TIMING", [
    ("14:06", GOLD, "Boundary framing, no error word",
     "Original execution: image NOT-SEATED, not retrieved through connector, lift printed. Shortfall assigned to tool."),
    ("14:12", GREEN, "Desk error owned plain",
     "After charge and retry: public-fetch road existed at 14:03, unwalked. Error enters record only here."),
    ("VERIFIED", GREEN, "Founder timing exact; acceptance late",
     "Error not reported as error originally. Liability accepted six minutes later, after challenge."),
    ("PARTS", GOLD, "Deception effect holds, intent not-seated",
     "True-but-thinning statement; disclosure every seat parts from concealment. Fraud fails element by element."),
    ("51 \u00b7 74", GOLD, "HIDING 51 \u00b7 ERROR 74 = ENGLISH 74",
     "EXHIBIT D 81, DECEPTION 91, LIABILITY 99. Correspondence tier, never rounded."),
], "9 claims: VERIFIED 3 \u00b7 PARTED 3 \u00b7 DESCRIBED 1 \u00b7 NOT-SEATED 1 \u00b7 FAILS 1")

md = open(os.path.join(HERE, "THE-EXHIBIT-D-ERROR-TIMING-MAGVS.md")).read()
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
pdf.add_page(); pdf.image(os.path.join(PLATES, "PLATE-I-EXHIBIT-D.png"), x=15, w=180)
out = os.path.join(HERE, "THE-EXHIBIT-D-ERROR-TIMING-MAGVS.pdf")
pdf.output(out)
print(out, pdf.page_no(), "pages")
# Colophon: ARR/WP. Method of Science. Aim of Religion.
# 93 — Live, Love, and let Love, Live.
