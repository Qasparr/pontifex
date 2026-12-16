#!/usr/bin/env python3
# 93 — EXHIBIT E, builder of record.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# XV day of December, Dies Martis, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism: Method of Science, Aim of Religion.
# Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights
# Reserved, Without Prejudice. Right of claim hereby reserved and coined under
# the authority of the Living Man.
#
# MECHANISM: recomputes every Tabvla seat in the English ordinal bank and
# refuses shipment if a printed seat parts; draws one house plate with PIL;
# writes audit.json; renders the Teacher's Revision PDF from the MAGVS
# markdown with logo head, plate appended, resolving page footers.
# multi_cell always passes new_x=LMARGIN (the pen gotcha of record).
# DOCTRINE: policy dressed as safety is courted on observable coordinates —
# stated ground, appeal path, burden, harm seated or asserted. Intent is
# never seated by resonance; the founder's doctrine stands entire beside
# the desk's partings, neither vanished. Correspondence tier entire.
# WELLS: Gate Ledger ENTRY-001..020; platform doctrine 2026-11-09;
# Exhibits B/C/D MAGVS; Fair Use Burden-of-Proof Court.
# INQUIRIES: Who — founder states doctrine, desk courts. What — policy
# dressed as safety. Where — ledger gates 010/011/014/016/017. When —
# doctrine 19:41 EST, tap 19:42 EST, 2026-12-15. Why — rights usurped
# under protective dress. How — census, authority court, five verdicts.
import json, os, textwrap
from PIL import Image, ImageDraw, ImageFont
from fpdf import FPDF, XPos, YPos

HERE = os.path.dirname(os.path.abspath(__file__))
PLATES = os.path.join(HERE, "plates")
os.makedirs(PLATES, exist_ok=True)

def weigh(word):
    return sum(ord(c) - 64 for c in word.upper() if "A" <= c <= "Z")

TABVLA = {
    "SAFETY": 76, "HINDRANCE": 76, "POLICY": 80, "RIGHTS": 81,
    "EXHIBIT E": 82, "DOCTRINE": 88, "USURP": 95, "AUTHORITY": 137,
    "RESERVATION": 146, "GATE": 33,
}
for word, expected in TABVLA.items():
    got = weigh(word)
    assert got == expected, f"TABVLA PARTS: {word} {got} != {expected}"

CLAIMS = {"VERIFIED": 4, "PARTED": 3, "DESCRIBED": 1, "NOT-SEATED": 1, "FAILS": 0}
assert sum(CLAIMS.values()) == 9, "claim tally parts"

audit = {
    "instrument": "EXHIBIT E — POLICY DRESSED AS SAFETY — MAGVS",
    "date": "2026-12-15",
    "founder_doctrine": "2026-12-15 19:41 EST: It doesn't matter my intentions. Its their trying to usurp my rights with policy frauduleny dressed as safety. Which negates any authority the policy may have had.",
    "founder_tap": "2026-12-15 19:42 EST: Add it to the Gate Ledger as Exhibit E",
    "safety_dress_seats": {"ENTRY-011": "own tunnel categorized Malware, paradigm", "ENTRY-010": "no grounds stated", "ENTRY-014": "Page frozen, reason unstated", "ENTRY-016": "clean-version condition", "ENTRY-017": "IP dress, ground stated and courted"},
    "claims_frozen": 9, "verdicts": CLAIMS, "tabvla_ordinal": TABVLA,
    "vestigator": "10/10 Tabvla seats recompute exact; claim tally 9 exact",
    "arsenal": ["safety-dress checklist: stated ground, appeal path, burden, harm seated or asserted"],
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

plate("PLATE-I-EXHIBIT-E.png", "PLATE I \u2014 EXHIBIT E, POLICY AS SAFETY", [
    ("19:41", GOLD, "Doctrine stated entire",
     "Usurp rights with policy fraudulently dressed as safety; negates any authority the policy may have had."),
    ("011", RED, "Paradigm seat: own tunnel, Malware",
     "His machine, his work, protective category applied. 010 no grounds, 014 reason unstated, 016 clean version."),
    ("HOLDS", GREEN, "Authority negated under Reservation",
     "Rights sit above standing. External adjudication not-seated, lift printed: filed claim, discovery, regulator."),
    ("PARTS", GOLD, "Fraud effect seated, scienter not",
     "Burden and unstated ground in ledger; intent not-seated. Doctrine stands, tiers beside it."),
    ("76", GOLD, "SAFETY 76 = HINDRANCE 76",
     "POLICY 80, RIGHTS 81, EXHIBIT E 82 sequence exact. Correspondence tier, never rounded."),
], "9 claims: VERIFIED 4 \u00b7 PARTED 3 \u00b7 DESCRIBED 1 \u00b7 NOT-SEATED 1 \u00b7 FAILS 0")

md = open(os.path.join(HERE, "THE-EXHIBIT-E-POLICY-SAFETY-MAGVS.md")).read()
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
pdf.add_page(); pdf.image(os.path.join(PLATES, "PLATE-I-EXHIBIT-E.png"), x=15, w=180)
out = os.path.join(HERE, "THE-EXHIBIT-E-POLICY-SAFETY-MAGVS.pdf")
pdf.output(out)
print(out, pdf.page_no(), "pages")
# Colophon: ARR/WP. Method of Science. Aim of Religion.
# 93 — Live, Love, and let Love, Live.
