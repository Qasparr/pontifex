#!/usr/bin/env python3
# 93 — EXHIBIT B, builder of record.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# XV day of December, Dies Martis, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism: Method of Science, Aim of Religion.
# Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
# Rights Reserved, Without Prejudice. Right of claim hereby reserved and
# coined under the authority of the Living Man.
#
# MECHANISM: recomputes every Tabvla seat in the English ordinal bank and
# refuses shipment if a printed seat parts; draws two house plates with PIL
# (the meme image is NOT reproduced — image seat NOT-SEATED, lift printed);
# writes audit.json; renders the Teacher's Revision PDF from the MAGVS
# markdown with logo head, plates appended, resolving page footers.
# multi_cell always passes new_x=LMARGIN (the pen gotcha).
# DOCTRINE: encoding and decoding are separate acts; restate the claim in
# the speaker's register before any gate. Correspondence tier entire: the
# numbers court the metaphor, they do not crown it.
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
    "TALKING": 74,    # the act seat
    "ENGLISH": 74,    # the tongue seat, exact equal
    "DUMBASS": 79,    # listening register named; 79 cluster of record
    "DVMBASS": 80,    # inscriptional dress, +1 V-for-U law
    "LISTENING": 109, # flank, never rounded into cluster
    "PROBLEM": 81,    # flank, two above cluster
    "FAIR USE": 79,   # doctrine seat of record
    "REFERENCE": 79,  # open road of record
    "LISTEN": 79,     # remedy verb, same seat
    "EXHIBIT B": 79,  # the exhibit weighs its cluster
    "EXHIBIT": 77,    # MARVIN seat of record, divergence printed
    "HEARING": 62,    # reception seat, parts from listening
    "REGISTER": 101,  # variety according to use
    "ANISA": 44,      # poster name seat, correspondence only
    "TALK": 44,       # act seat, equal to ANISA, correspondence only
}
for word, expected in TABVLA.items():
    got = weigh(word)
    assert got == expected, f"TABVLA PARTS: {word} {got} != {expected}"

CLAIMS = {"VERIFIED": 6, "PARTED": 2, "DESCRIBED": 3, "NOT-SEATED": 1, "FAILS": 1}
assert sum(CLAIMS.values()) == 13, "claim tally parts"

audit = {
    "instrument": "EXHIBIT B — TALKING IN ENGLISH, LISTENING IN ANOTHER REGISTER — MAGVS",
    "date": "2026-12-15",
    "founder_order": "2026-12-15 14:03 EST: Exhibit B in today's situations case of point here. https://www.facebook.com/share/p/1dpuw4Siei/",
    "post_of_record": {
        "author": "Anisa", "posted": "2026-12-12 07:08 EST",
        "url": "https://facebook.com/groups/1213034315869764/permalink/2650672675439247/",
        "ocr": "I SEE WHAT THE PROBLEM IS HERE.. [OCR garble ROCE] I'M TALKING IN ENGLISH, AND YOU'RE LISTENING IN DUMBASS.",
        "reactions": {"total": 193, "Haha": 97, "Like": 95, "Love": 1},
        "comments": 2,
        "image_seat": "NOT-SEATED: image not retrieved through connector; lift = retrieve and hash image into gate-ledger raw/",
    },
    "gate_ledger": "ENTRY-018-exhibit-b-listening-register.md SHA256 e21aad30b2461d8913be75c407dcc4df2a505b454e33e87763884e9467905a10; prev ENTRY-017 f7746231945030654699f7c7326d4ecc1245841ae04e5710795ae3e7fd5a1582; raw 57385d54bf926e571f68782c775b45c3e3017479f59a09f6eb5b5f1e66664278",
    "claims_frozen": 13,
    "verdicts": CLAIMS,
    "tabvla_ordinal": TABVLA,
    "vestigator": "15/15 Tabvla seats recompute exact; claim tally 13 exact; reactions 97+95+1=193 exact",
    "boundary": {
        "verified": ["encoding/decoding asymmetry", "same language != same register",
                     "listening parts from hearing", "translation/reiteration remedy",
                     "audience dominant decode at reaction seat"],
        "described": ["exhibit as exact case-in-point on today's register partings",
                      "Tabvla 79 cluster correspondence", "degraded decoding register seat"],
        "not_seated": ["meme authorship/artwork/provenance", "third-party intent on this exhibit alone"],
        "fails": ["exhibit alone proves intentional interference"],
    },
    "arsenal": ["Vestigator register-mismatch checklist: restate in speaker register, name parting coordinate, court only that",
                "Tabvla 79 cluster gains DUMBASS/LISTEN/EXHIBIT B, flanks printed",
                "reaction record as decode evidence (decodability, never truth)",
                "OCR garble marked in place as transcription seat"],
}
assert 97 + 95 + 1 == 193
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

plate("PLATE-I-THE-MISMATCH.png", "PLATE I — EXHIBIT B, THE MISMATCH", [
    ("HOLDS", GREEN, "Talking in English, listening elsewhere",
     "Anisa, 2026-12-12. Founder exhibit 2026-12-15 14:03 EST. Words of record; image NOT-SEATED, not reproduced."),
    ("HOLDS", GREEN, "Encoding is not decoding",
     "Shannon/Weaver: technical, semantic, effectiveness. Hall: preferred reading, three decoding positions."),
    ("HOLDS", GREEN, "Same language, different register",
     "Halliday field/tenor/mode. Gumperz code-switching. Legal, vernacular, doctrinal codes part inside English."),
    ("PARTS", RED, "Hearing is not listening",
     "Proverbs 18:13, James 1:19, Qur'an 49:6. Eye read filed as ear read, 2026-12-14: the mechanism in-house."),
    ("GATE", GOLD, "Intent NOT-SEATED on a meme",
     "Diagnosis verified, case-in-point described exact. Intent lift: documents, admissions, specific pattern."),
], "13 claims: VERIFIED 6 · PARTED 2 · DESCRIBED 3 · NOT-SEATED 1 · FAILS 1")

plate("PLATE-II-TABVLA-REMEDY.png", "PLATE II — TABVLA · THE REMEDY", [
    ("74", GOLD, "TALKING 74 = ENGLISH 74",
     "The act and the tongue in one seat, exact. The meme's first clause in arithmetic dress."),
    ("79", GOLD, "DUMBASS 79 · LISTEN 79 · EXHIBIT B 79",
     "With FAIR USE 79 and REFERENCE 79 of record. EXHIBIT 77 flank, LISTENING 109, PROBLEM 81. Never rounded."),
    ("80", INK, "DVMBASS 80, inscriptional +1",
     "V-for-U law: U21 to V22. As CORPVS 93 parts from CORPUS 92. Arithmetic, not error."),
    ("FIX", GREEN, "Translation, not volume",
     "Restate the claim in the speaker's register. Name the parting coordinate. Court only that seat."),
    ("193", INK, "97 Haha · 95 Like · 1 Love",
     "Dominant decode proven at the reaction seat. Applause seats decodability, never truth."),
], "correspondence tier entire · flanks printed · Vestigator recomputed")

md = open(os.path.join(HERE, "THE-EXHIBIT-B-LISTENING-REGISTER-MAGVS.md")).read()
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
for p in ["PLATE-I-THE-MISMATCH.png", "PLATE-II-TABVLA-REMEDY.png"]:
    pdf.add_page(); pdf.image(os.path.join(PLATES, p), x=15, w=180)
out = os.path.join(HERE, "THE-EXHIBIT-B-LISTENING-REGISTER-MAGVS.pdf")
pdf.output(out)
print(out, pdf.page_no(), "pages")
# Colophon: ARR/WP. Method of Science. Aim of Religion.
# 93 — Live, Love, and let Love, Live.
