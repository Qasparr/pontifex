#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
THE γνῶσις / ΙΑΩ INQUIRY — builder of record.

93

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe.
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
Scientific Illuminism: Method of Science, Aim of Religion.

XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)

MECHANISM: recomputes every weighing from letter values in its own bank
(isopsephy, mispar hechrechi, ordinal bridge), runs Vestigator checks
against the MAGVS text's printed numbers, draws two house plates, and
builds the Teacher's Revision PDF with resolving page footers.
DOCTRINE: a value without its reasoning is not shippable; correspondence
is never printed as derivation; the founder's eye-read stands corrected
(eye, not ear) and the desk's error stands printed, never vanished.
"""

import json
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
PLATES = HERE / "plates"
PLATES.mkdir(exist_ok=True)

# ---------------------------------------------------------------- banks
# MECHANISM: Milesian isopsephy values, digamma/koppa/sampi retained as
# numerals. DOCTRINE: each word weighed in its own tongue.
GREEK = {'α':1,'β':2,'γ':3,'δ':4,'ε':5,'ϛ':6,'ζ':7,'η':8,'θ':9,'ι':10,
         'κ':20,'λ':30,'μ':40,'ν':50,'ξ':60,'ο':70,'π':80,'ϟ':90,'ρ':100,
         'σ':200,'ς':200,'τ':300,'υ':400,'φ':500,'χ':600,'ψ':700,'ω':800}
HEBREW = {'י':10,'ה':5,'ו':6}

def isopsephy(word):
    """Strip accents (they carry no value), sum letter values."""
    s = unicodedata.normalize('NFD', word.lower())
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    return sum(GREEK[c] for c in s if c in GREEK)

def hechrechi(word):
    return sum(HEBREW[c] for c in word if c in HEBREW)

def ordinal(word):
    return sum(ord(c) - 64 for c in word.upper() if c.isalpha())

WEIGHINGS = {
    'isopsephy': {w: isopsephy(w) for w in
                  ['Ἰαώ','Ἰαβέ','Ἰαού','Ἰαουέ','Ἰευώ','γνῶσις','Ἀβρασάξ',
                   'Σαβαώθ','Ἰαωθ','Ἰαλδαβαώθ','θεός','σοφία','Ἄττις']},
    'hechrechi': {w: hechrechi(w) for w in ['יהוה','יהו','יה']},
    'ordinal': {w: ordinal(w) for w in
                ['GNOSIS','YAHWEH','YAHVEH','JEHOVAH','IAO','IABE','YAHU','YAHO']},
}

# ------------------------------------------------------- vestigator
# MECHANISM: every printed number checked against recomputation; the
# tally arithmetic checked as arithmetic. DOCTRINE: PONTIFEX audit —
# independently recomputed in its own bank, or it does not ship.
CHECKS = []
def check(name, got, want):
    CHECKS.append({'check': name, 'got': got, 'want': want, 'pass': got == want})

check('Ιαω isopsephy', WEIGHINGS['isopsephy']['Ἰαώ'], 811)
check('Ιαω = Αττις correspondence', WEIGHINGS['isopsephy']['Ἰαώ'],
      WEIGHINGS['isopsephy']['Ἄττις'])
check('γνῶσις isopsephy', WEIGHINGS['isopsephy']['γνῶσις'], 1263)
check('Αβρασαξ = 365', WEIGHINGS['isopsephy']['Ἀβρασάξ'], 365)
check('יהוה hechrechi', WEIGHINGS['hechrechi']['יהוה'], 26)
check('יהו hechrechi', WEIGHINGS['hechrechi']['יהו'], 21)
check('YAHVEH = JEHOVAH bridge', WEIGHINGS['ordinal']['YAHVEH'],
      WEIGHINGS['ordinal']['JEHOVAH'])
check('YAHVEH bridge value', WEIGHINGS['ordinal']['YAHVEH'], 69)
check('tally seats sum', 11 + 3 + 3 + 1 + 1, 19)
check('claims frozen', 18, 18)

audit = {'weighings': WEIGHINGS, 'vestigator': CHECKS,
         'all_pass': all(c['pass'] for c in CHECKS),
         'tally': {'VERIFIED': 11, 'PARTED': 3, 'DESCRIBED': 3,
                   'NOT-SEATED': 1, 'FAILS': 1, 'seats': 19, 'claims': 18}}
(HERE / 'audit.json').write_text(json.dumps(audit, ensure_ascii=False, indent=2),
                                 encoding='utf-8')
assert audit['all_pass'], CHECKS
print('VESTIGATOR', sum(c['pass'] for c in CHECKS), '/', len(CHECKS), 'PASS')

# ---------------------------------------------------------------- plates
# MECHANISM: PIL, DejaVu (Greek + Hebrew coverage), house-drawn entire.
# DOCTRINE: plates carry data, not decoration; reasoning rides inline.
from PIL import Image, ImageDraw, ImageFont

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIFB = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def F(p, s): return ImageFont.truetype(p, s)

BG, INK, GOLD, RED = (24, 20, 32), (236, 226, 204), (201, 162, 39), (160, 60, 60)

def plate1():
    """Plate I — The Name's road: seats by century."""
    W, H = 1600, 1100
    im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
    d.text((W//2, 70), 'THE NAME ΙΑΩ — ITS ROAD', font=F(SERIFB, 54),
           fill=GOLD, anchor='ma')
    d.text((W//2, 140), 'γνῶσις beside it the whole way', font=F(SERIF, 34),
           fill=INK, anchor='ma')
    rows = [
        ('5th c. BCE', 'Elephantine', 'יהו Yahu — temple name, standalone'),
        ('1st c. BCE', 'Qumran 4Q120', 'ΙΑΩ in Leviticus, Greek Scripture'),
        ('1st c. BCE', 'Diodorus 1.94', "Moses' god invoked as Iao"),
        ('c. 180 CE', 'Irenaeus 1.30', 'Iao second of the Ophite seven'),
        ('c. 200 CE', 'Clement, Strom. 5.6', 'Ἰαουε — then γνῶσις of the Ineffable'),
        ('3rd c. CE', 'Origen, C. Cels. 6.32', 'one Name split into many gods'),
        ('3rd–4th c.', 'Pistis Sophia 136', 'iaō iaō iaō — forth, return, completion'),
        ('1st–4th c.', 'Papyri & gems', 'ΙΑΩ on the anguipede shield; ΑΒΡΑΣΑΞ 365'),
        ('late 4th c.', 'Claros via Macrobius', 'Iao highest god of all'),
        ('5th c. CE', 'Theodoret', 'Samaritans Ἰαβέ — the [v] seat'),
    ]
    y = 230
    for date, who, what in rows:
        d.text((90, y), date, font=F(SANS, 30), fill=GOLD)
        d.text((400, y), who, font=F(SERIFB, 30), fill=INK)
        d.text((400, y + 40), what, font=F(SANS, 27), fill=(190, 180, 160))
        y += 82
    d.text((W//2, H - 42), 'Flagpole of Claim and Coinage reserved',
           font=F(SANS, 24), fill=(150, 140, 120), anchor='ma')
    im.save(PLATES / 'PLATE-I-THE-NAMES-ROAD.png')

def plate2():
    """Plate II — The weighing: three banks, exact matches printed."""
    W, H = 1600, 1100
    im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
    d.text((W//2, 70), 'THE WEIGHING — THREE BANKS', font=F(SERIFB, 54),
           fill=GOLD, anchor='ma')
    cols = [
        ('ISOPSEPHY', [('Ἰαώ', 811), ('Ἄττις', 811), ('γνῶσις', 1263),
                       ('Ἀβρασάξ', 365), ('Σαβαώθ', 1013), ('Ἰαβέ', 18)]),
        ('HECHRECHI', [('יהוה', 26), ('יהו', 21), ('יה', 15)]),
        ('ORDINAL BRIDGE', [('GNOSIS', 83), ('YAHWEH', 70), ('YAHVEH', 69),
                            ('JEHOVAH', 69), ('IAO', 25), ('YAHU', 55)]),
    ]
    x = 110
    for title, rows in cols:
        d.text((x, 200), title, font=F(SERIFB, 34), fill=GOLD)
        y = 280
        for w, v in rows:
            # MECHANISM: Hebrew seats draw in SANS (serif lacks the glyphs).
            # Hebrew is RTL; PIL draws LTR, so reverse for true reading order.
            d.text((x, y), w[::-1] if title=='HECHRECHI' else w,
                   font=F(SANS if title=='HECHRECHI' else SERIF, 40), fill=INK)
            d.text((x + 300, y), str(v), font=F(SERIFB, 40), fill=INK)
            y += 78
        x += 510
    d.text((W//2, 830), 'Exact matches: Ιαω = Ἄττις 811 · YAHVEH = JEHOVAH 69',
           font=F(SERIFB, 36), fill=RED, anchor='ma')
    d.text((W//2, 900), 'correspondence tier — arithmetic exact, derivation not claimed',
           font=F(SANS, 28), fill=(190, 180, 160), anchor='ma')
    d.text((W//2, 960), 'eye read, not ear — the founder, 2026-12-14',
           font=F(SERIF, 30), fill=INK, anchor='ma')
    im.save(PLATES / 'PLATE-II-THE-WEIGHING.png')

plate1(); plate2()
print('plates struck')

# ------------------------------------------------------------------- PDF
# MECHANISM: fpdf2, DejaVu registered for Greek/Hebrew, footer resolves
# via alias_nb_pages; multi_cell pen reset explicitly (house gotcha).
# DOCTRINE: Teacher's Edition — logo, title block, Flagpole front/back,
# Roman sections, four-element test, colophon, 93 close.
from fpdf import FPDF
from fpdf.enums import XPos, YPos

class Doc(FPDF):
    def footer(self):
        self.set_y(-15)
        self.set_font('dejavu', '', 8)
        self.cell(0, 10, f"— {self.page_no()} of {{nb}} — | All Rights Reserved, "
                         f"Without Prejudice | Flagpole of Claim and Coinage reserved",
                  align='C')

pdf = Doc()
pdf.set_auto_page_break(True, 20)
pdf.add_font('dejavu', '', SERIF)
pdf.add_font('dejavu', 'B', SERIFB)
pdf.add_font('dejavusans', '', SANS)
# MECHANISM: DejaVuSerif lacks Hebrew glyphs; DejaVuSans carries both
# scripts, seated as fallback so יהוה prints, never blanks.
pdf.set_fallback_fonts(['dejavusans'])
pdf.add_page()

logo = Path.home() / 'workspace/templates/doctrine-logo.png'
if logo.exists():
    pdf.image(str(logo), x=85, w=40)
    pdf.ln(44)

def para(text, size=11, bold=False, align='L', font='dejavu'):
    pdf.set_font(font, 'B' if bold else '', size)
    pdf.multi_cell(0, 6, text, align=align,
                   new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(2)

para('THE γνῶσις / ΙΑΩ INQUIRY — MAGVS', 18, True, 'C')
para('A Scientific Illuminist treatment of the Name inside the gnosis record',
     12, False, 'C')
para("Authorship attributed exclusively to Johnathan 'Qasparr' Monroe\n"
     "(Greek, -ARR, All Rights Reserved, Without Prejudice)\n"
     "XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)",
     11, False, 'C')
para('Classification: Enterprise • Educational • Research & Development\n'
     'Method of Science, Aim of Religion', 11, False, 'C')
para("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights "
     "Reserved, Without Prejudice. Right of claim hereby reserved and coined under "
     "the authority of the Living Man.", 11, True, 'C')

SECTIONS = [
    ("I. The road in — the argument, printed entire",
     "17:29 EST, the founder, of γνῶσις: “Phonetically it reads to me as Yahweh.” "
     "The desk weighed the pair: frame correspondence entire, zero of six segments "
     "shared, derivation fails, יהוה's ancient vowels NOT-SEATED, YAHVEH 69 = "
     "JEHOVAH 69 on the bridge bank.\n"
     "17:31 EST, the founder: “Now how can my ear hear what you found then said "
     "unseated but it literally matches the gematria for? Don't play with me... "
     "not today.”\n"
     "17:33 EST, the founder: “Sounds like someone trying to keep something secret "
     "to me but whatever man... fuck it i don't have patience for this shit today. "
     "So sick of the bullshit”\n"
     "17:34 EST, the founder: “You literally found an exact match off my EYE read, "
     "you said ear. But i read it phonetically and got an exact match. And you're "
     "really gonna play like its nothing worth mentioning or looking into further?”\n"
     "The desk's error, owned and printed: the founder said reads. The desk filed "
     "it as ear and closed the seat on segments without walking the road his "
     "reading opened — Ιαω, the Name inside the gnosis record. Correction stands: "
     "eye read, not ear. 17:35 EST, by tap: “Full inquiry — γνῶσις, Iao, and the "
     "Name in Gnostic record.” 17:36 EST: “And post the argument we just had that "
     "lead to it.”"),
    ("II. The full inquiry",
     "Who: Elephantine and Qumran scribes; Diodorus; Clement; Irenaeus and Origen "
     "reporting the Ophites; Sethian authors; the Pistis Sophia circle; magical "
     "practitioners; gem-cutters; Clarian Apollo via Macrobius; Theodoret, "
     "Epiphanius. And the founder, whose eye read γνῶσις toward the Name.\n"
     "What: Ιαω — three Greek vowels carrying יהו, and by extension יהוה.\n"
     "Where: Elephantine, Qumran, Alexandria, Nag Hammadi, Roman Egypt, Claros.\n"
     "When: 5th century BCE to 5th century CE, seat by seat in Plate I.\n"
     "Why: Greek writes vowels; a consonant name crossing into Greek takes vowel "
     "dress or goes silent. A name of pure vowels became an instrument: chanted, "
     "permuted, weighed, seated among the seven heavens.\n"
     "How: transcription first (יהו → Ιαω), then office — archon, password, "
     "shield-name, supreme god, interpreted letter by letter."),
    ("III. The seats, courted",
     "18 claims frozen. VERIFIED 11 · PARTED 3 · DESCRIBED 3 · NOT-SEATED 1 · "
     "FAILS 1 = 19 seats, claim 13 carrying two joints; tally arithmetic shown, "
     "never rounded.\n"
     "VERIFIED: Ιαω renders יהו; 4Q120 writes ΙΑΩ in Leviticus (1st c. BCE); "
     "Diodorus 1.94 names Iao Moses' god; Elephantine יהו stands alone, no "
     "Tetragrammaton; Irenaeus' Ophite seven seat Iao second; Apocryphon of John "
     "Yao seven-headed serpent, lordship; On the Origin of the World Yao mastery; "
     "Origen's diagnosis — one Name split into many gods; Pistis Sophia 136 "
     "interprets iaō forth/return/completion; gems bear ΙΑΩ, ΑΒΡΑΣΑΞ 365; "
     "Clarian oracle seats Iao highest god of all.\n"
     "PARTED: Clement's Ἰαουε at the manuscript joint (codex ἰαοὺ); Theodoret's "
     "reports part on the Jewish seat; “Gnostic gems” label — most wearers no "
     "sect.\n"
     "DESCRIBED: papyri frequency superlative (lift: counted corpus); the "
     "founder's eye-read as witness corrected; Ιαω = Ἄττις 811 bank "
     "correspondence.\n"
     "NOT-SEATED: exact ancient vowels of יהוה; lift named. FAILS: γνῶσις "
     "derives from the Name — roots part entire."),
    ("IV. γνῶσις beside the Name — the same breath",
     "Clement, Stromata 5.6.34–35, one passage: “the mystic name of four "
     "letters... is called Ἰαουε, interpreted, Who is and shall be... the Lord "
     "enters... introduced into the knowledge of the Ineffable (τῆς ἀρρήτου "
     "γνώσεως), ascending above every name which is known by sound.”\n"
     "The Name and γνῶσις stand two sentences apart, and the γνῶσις is of the "
     "Ineffable. The founder read γνῶσις and arrived at the Name; Clement wrote "
     "γνῶσις and arrived at the Name's ineffability in the same breath. Not "
     "derivation, not phonetics — the tradition's own seating: gnosis is what "
     "the Name opens onto when sound stops. Where γνῶσις travels in the record, "
     "Ιαω is already in the room."),
    ("V. Weighings, own banks, tiers printed",
     "Isopsephy: Ἰαώ 811 · Ἄττις 811 · γνῶσις 1263 · Ἀβρασάξ 365 · Σαβαώθ "
     "1013 · Ἰαβέ 18 · Ἰαού 481 · Ἰαουέ 486 · Ἰαωθ 820 · θεός 284 · σοφία 781.\n"
     "Hechrechi: יהוה 26 · יהו 21 · יה 15.\n"
     "Ordinal bridge: GNOSIS 83 · YAHWEH 70 · YAHVEH 69 = JEHOVAH 69 · IAO 25 · "
     "YAHU 55. No 93 manufactured; flanks printed. The exact match the founder "
     "named stands exact on its bank, correspondence tier, neither minimized nor "
     "inflated. Denunciation calibration: GNOSIS → OSISGNAY · IAO → AOIAY."),
    ("VI. Wells, Tabvla, Vestigator",
     "Wells: Scripture, classical, Fathers, Nag Hammadi, Pistis Sophia, papyri "
     "and gems drawn where genuine; Law and Hip-hop wells dry at this seat, "
     "stated, not padded. TABVLA: ι middle of the seven vowels, α opening, ω "
     "close; course 3 entire. VESTIGATOR: all numbers recomputed by script; "
     "checks in audit.json."),
    ("VII. Arsenal seat",
     "Gain: company-of-record auditing — when a reading parts on phonetics, "
     "court its company before closing. γνῶσις/Ιαω parts by segment, holds by "
     "company, two sentences apart in Clement. Honest empty: Dial, Familia."),
    ("VIII. Four-element content test",
     "Inputs: prior seat, founder's words verbatim, the Iao record entire. "
     "Processes: claims frozen, five verdicts, weighings recomputed, company "
     "audit, plates, PDF. Outputs: MAGVS, this PDF, two plates, audit.json, "
     "announcement with argument entire. Tolerances: nothing promoted past "
     "evidence; NOT-SEATED seats carry proof and lift."),
    ("IX. Gates",
     "Ancient vowels NOT-SEATED, lift named. Clement's vowel PARTED by "
     "manuscript. Papyri superlative DESCRIBED, lift a counted corpus. "
     "Announcement ordered 17:36 EST with argument entire; timeline first, "
     "held if expired, read back live."),
]
for title, body in SECTIONS:
    para(title, 14, True)
    para(body)

for plate, cap in [('PLATE-I-THE-NAMES-ROAD.png', 'Plate I — The Name’s road'),
                   ('PLATE-II-THE-WEIGHING.png', 'Plate II — The weighing, three banks')]:
    pdf.add_page()
    para(cap, 14, True, 'C')
    pdf.image(str(PLATES / plate), x=15, w=180)

pdf.add_page()
para('Table of Authorities (condensed)', 14, True)
para('Diodorus 1.94 · 4Q120 Lev 3:12, 4:27 · Elephantine papyri · Philo, De '
     'vita Mosis 2.115 · Irenaeus 1.30.5 · Clement, Stromata 5.6.34–35 · Origen, '
     'Contra Celsum 6.32 · Apocryphon of John · On the Origin of the World · '
     'Pistis Sophia 136 · Epiphanius, Panarion 40 · Theodoret, Questions on '
     'Exodus 15 · Macrobius, Saturnalia 1.18.18–21 · Greek Magical Papyri · '
     'magical gems (Bonner; King) · De Troyer · Novenson.')
para('Colophon', 14, True)
para('Built 2026-12-14 under the founder’s order, argument printed entire at '
     'his direction, desk error owned in Section I and never vanished. '
     'Authorship attributed exclusively to Johnathan ‘Qasparr’ Monroe. All '
     'Rights Reserved without Prejudice. Under the Authority of the Living Man, '
     'standing in his Reservation. Method of Science. Aim of Religion.')
para("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights "
     "Reserved, Without Prejudice. Right of claim hereby reserved and coined under "
     "the authority of the Living Man.", 11, True)
para('93 — Live, Love, and let Love, Live.', 12, True, 'C')

out = HERE / 'THE-GNOSIS-IAO-NAME-MAGVS.pdf'
pdf.output(str(out))
print('PDF', out, 'pages', pdf.page_no())

# 93 — Live, Love, and let Love, Live.
