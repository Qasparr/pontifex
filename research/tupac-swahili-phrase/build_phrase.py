#!/usr/bin/env python3
# 93 — THE TUPAC SWAHILI PHRASE, builder of record.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# XV day of December, Dies Martis, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism: Method of Science, Aim of Religion.
# Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights
# Reserved, Without Prejudice. Right of claim hereby reserved and coined under
# the authority of the Living Man.
#
# MECHANISM: recomputes every Tabvla seat in the English ordinal bank and
# refuses shipment on any parting; counts mother vowels in both dresses;
# denunciates each word (Pig Latin calibration seat, never evidence); draws
# Plates I-II house-style with PIL; writes audit.json; renders the Teacher's
# Revision PDF from the MAGVS markdown, logo head, plates appended, resolving
# footers. multi_cell always new_x=LMARGIN (pen gotcha of record).
# DOCTRINE: lyrics raw, quoted as given; spelling variants printed beside
# the canonical form, never normalized away; correspondence tier entire —
# numbers court the phrase, they do not crown it. A NOT-SEATED seat prints
# its lift.
# WELLS: 2PacLegacy session record; Shazam/Apple licensed lyrics; East Bay
# Express print review; Wiktionary -tomba; FSI Swahili; OED etymology; house
# record 51 Bank / Exhibits B-D / Fair Use Court, same day.
# INQUIRIES: Who — Tupac Shakur, Makaveli register. What — one lyric line.
# Where — Can-Am Studios, House of Blues, Greatest Hits. When — recorded
# 1996-04-08, live 1996-07-04, released 1998-11-24; courted 2026-12-15.
# Why — founder's order. How — provenance, weighing, Swahili rendering court.
import json, os, textwrap
from collections import Counter
from PIL import Image, ImageDraw, ImageFont
from fpdf import FPDF, XPos, YPos

HERE = os.path.dirname(os.path.abspath(__file__))
PLATES = os.path.join(HERE, "plates")
os.makedirs(PLATES, exist_ok=True)

def weigh(word):
    # MECHANISM: A=1..Z=26; digits/spaces/punctuation carry no seat.
    return sum(ord(c) - 64 for c in word.upper() if "A" <= c <= "Z")

TABVLA = {
    "FUCK": 41, "ALL": 25, "YALL": 50, "NIGGAZ": 64, "IN": 23,
    "SWAHELI": 77,        # founder/older-transcription spelling = MARVIN 77
    "SWAHILI": 81,        # corrected = EXHIBIT D 81, same day
    "FUCK ALL YALL NIGGAZ IN SWAHELI": 280,
    "FUCK ALL YALL NIGGAZ IN SWAHILI": 284,
    "TUPAC": 61, "SHAKUR": 78, "MAKAVELI": 74,   # = ENGLISH = ERROR 74
    "TROUBLESOME": 145, "WESTSIDE": 104, "WAR CRY": 88, "OUTLAWZ": 118,
    "TOMBA": 51,          # Swahili root on the 51 Bank
    "MTOMBWE": 91,        # malediction form on the 91 Bank
    "TOMBWENI": 101, "KISWAHILI": 101, "NYOTE": 79,  # = FAIR USE register
    "NDUGU": 67, "ZANGU": 69, "KWANZA": 76,      # first, on the 76 Bank
    "KRISMASI": 99,
}
for word, expected in TABVLA.items():
    got = weigh(word)
    assert got == expected, f"TABVLA PARTS: {word} {got} != {expected}"

def pig(word):
    # MECHANISM: denunciation calibration — initial consonant cluster moves
    # to the tail + AY; vowel-initial takes WAY. Calibration, never evidence.
    word = word.lower(); vowels = "aeiou"; i = 0
    while i < len(word) and word[i] not in vowels:
        i += 1
    return word + "way" if i == 0 else word[i:] + word[:i] + "ay"

DENUNCIATION = {w: (pig(w), weigh(pig(w))) for w in
                ["FUCK", "ALL", "YALL", "NIGGAZ", "SWAHILI"]}
assert DENUNCIATION["FUCK"] == ("uckfay", 67)
assert DENUNCIATION["YALL"] == ("allyay", 76)
assert DENUNCIATION["ALL"] == ("allway", 74)

VOWELS_EN = Counter(c for c in "FUCK ALL YALL NIGGAZ IN SWAHILI" if c in "AEIOU")
VOWELS_SW = Counter(c for c in "TOMBWENI NYOTE NDUGU ZANGU" if c in "AEIOU")
assert dict(VOWELS_EN) == {"A": 4, "I": 4, "U": 1}
assert dict(VOWELS_SW) == {"U": 3, "O": 2, "E": 2, "I": 1, "A": 1}

CLAIMS = {"VERIFIED": 8, "PARTED": 1, "DESCRIBED": 2, "NOT-SEATED": 1, "FAILS": 1}
assert sum(CLAIMS.values()) == 13, "claim tally parts"

audit = {
    "instrument": "THE TUPAC SWAHILI PHRASE — MAGVS",
    "date": "2026-12-15",
    "founder_order": "2026-12-15 18:17 EST: Also analyze the phrase \"Fuck all yall niggaz in Swaheli.\" -Tupac Shakur",
    "provenance": {
        "verdict": "ATTESTED",
        "track": "2Pac — Troublesome '96, Verse 2",
        "line": "Westside was the war cry, bustin' off freely / Screamin', 'Fuck all y'all niggas!' in Swahili",
        "recorded": "1996-04-08 Can-Am Studios Tarzana, producer Johnny J",
        "live": "1996-07-04 House of Blues Sunset Strip with Outlawz",
        "released": "1998-11-24 Greatest Hits Disc Two Track 1 (posthumous)",
        "second_seat": "Street Fame (Better Dayz 2002) Verse Two: kickin' Swahili",
        "not_seated": "autograph spelling; lift: session lyric sheet / estate archive",
    },
    "swahili_rendering": {
        "idiomatic": "Tombweni nyote! (Nyote, tombweni!)",
        "malediction": "Mtombwe nyote!",
        "full_vocative": "Tombweni nyote, ndugu zangu!",
        "trap_form": "Tombeni nyote! = command TO them, opposite direction",
        "noun_seat": "no slur equivalent; ndugu (kin/comrade) seats the bond",
    },
    "claims_frozen": 13, "verdicts": CLAIMS,
    "tabvla_ordinal": TABVLA,
    "denunciation": {k: {"form": v[0], "weigh": v[1]} for k, v in DENUNCIATION.items()},
    "mother_vowels": {"english_phrase": dict(VOWELS_EN), "swahili_rendering": dict(VOWELS_SW)},
    "vestigator": f"{len(TABVLA)}/{len(TABVLA)} Tabvla seats recompute exact; tally 13 exact; vowel counts exact",
    "arsenal": ["provenance convergence protocol: session record + licensed lyric + print review outweighs single lyric site; spelling variants printed, never normalized"],
    "sources": [
        "https://2paclegacy.net/2pac-troublesome-96-og-1/",
        "https://www.shazam.com/en-gb/song/1440764361/troublesome-96",
        "https://eastbayexpress.com/live-after-death-1/",
        "https://www.discogs.com/release/960025-2Pac-Greatest-Hits",
        "https://en.wiktionary.org/wiki/tomba",
        "https://glosbe.com/en/sw/fuck",
        "https://www.clozemaster.com/fsi-courses/swahili-basic/lessons/22",
        "https://kiswahili.ku.edu/sites/kiswahili/files/documents/lessons/lesson_10.pdf",
        "https://www.oed.com/dictionary/swahili_n?tab=etymology&tl=true",
    ],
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
        for line in textwrap.wrap(head, 36):
            d.text((360, hy), line, font=font(40, True), fill=INK); hy += 50
        for line in textwrap.wrap(sub, 50):
            d.text((360, hy), line, font=font(32), fill=MUTED); hy += 42
        y = hy + 34
    d.text((700, 1635), footer, font=font(30, True), fill=INK, anchor="ma")
    d.text((700, 1680), "93 — Live, Love, and let Love, Live. $axoneme", font=font(28), fill=MUTED, anchor="ma")
    img.save(os.path.join(PLATES, fname))
    print(fname, "drawn")

plate("PLATE-I-THE-SEATS.png", "PLATE I — THE TUPAC SWAHILI PHRASE", [
    ("ATTESTED", GREEN, "Troublesome '96, Verse 2",
     "Westside was the war cry / Screamin' 'Fuck all y'all niggas!' in Swahili. Recorded 1996-04-08, live 1996-07-04, released 1998."),
    ("SPELLING", GOLD, "Swaheli is the older transcription",
     "Founder spelling seated in older lyric sources. Autograph spelling NOT-SEATED, lift printed."),
    ("PARTS", GOLD, "Named, never spoken",
     "English describing a scream as Swahili. Street Fame: kickin' Swahili. Comrade tongue, both seats."),
    ("SWAHILI", GREEN, "Tombweni nyote, ndugu zangu!",
     "Passive -w- carries the curse. No slur equivalent; ndugu names the bond. Trap form Tombeni reverses direction."),
    ("VOWELS", GOLD, "Five mothers, open syllables",
     "English run A4 I4 U1 anchor only. Rendering runs all five, every word ending on a vowel."),
], "13 claims: VERIFIED 8 · PARTED 1 · DESCRIBED 2 · NOT-SEATED 1 · FAILS 1")

plate("PLATE-II-TABVLA.png", "PLATE II — TABVLA, THE BANKS", [
    ("51", GOLD, "TOMBA 51 — the root on the 51 Bank",
     "Beside CLOAKED and kla, courted this same day. Native Bantu root, not a loan."),
    ("91", GOLD, "MTOMBWE 91 — malediction on the 91 Bank",
     "Beside YAHVVEH, HERCULES, DETROIT, LIBERTY, CLEOPATRA, SPINOR."),
    ("76 · 77", GOLD, "KWANZA 76 · SWAHELI 77 = MARVIN 77",
     "SWAHILI 81 corrected. MAKAVELI 74 = ENGLISH 74. NYOTE 79, the fair-use register."),
    ("280", INK, "Phrase entire 280 / 284",
     "FUCK 41, ALL 25, YALL 50 flank, NIGGAZ 64. Denunciation: UCKFAY 67, ALLYAY 76."),
    ("EXACT", GREEN, "Vestigator recompute-or-refuse",
     "Correspondence tier entire, flanks never rounded. Numbers court, never crown."),
], "Tabvla exact · tally 13 exact · correspondence tier")

md = open(os.path.join(HERE, "THE-TUPAC-SWAHILI-PHRASE-MAGVS.md")).read()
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
for p in ["PLATE-I-THE-SEATS.png", "PLATE-II-TABVLA.png"]:
    pdf.add_page(); pdf.image(os.path.join(PLATES, p), x=15, w=180)
out = os.path.join(HERE, "THE-TUPAC-SWAHILI-PHRASE-MAGVS.pdf")
pdf.output(out)
print(out, pdf.page_no(), "pages")
# Colophon: ARR/WP. Method of Science. Aim of Religion.
# 93 — Live, Love, and let Love, Live.
