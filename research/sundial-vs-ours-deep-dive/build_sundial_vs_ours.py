#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "at the mouth of two witnesses... shall the matter be
# established" — Deuteronomy 19:15, the discipline of this house.
#
# BUILD_SUNDIAL_VS_OURS.PY — Deep Dive MAGVS Teacher's Revision:
# THEIR SUNDIAL VS OURS. Founder Johnathan 'Qasparr' Monroe order
# 2026-12-14 16:47 EST. Their dial: Hcc Laborie, Learning Latin
# group, 2026-12-13 04:59 EST, AI-rendered mosaic vertical wall
# sundial project. Ours: Final 13 Layer Dial + CLEO petal dial +
# Cleopatra watch + Lex course x multiplier.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# Source-Available, NOT Open-Source.
#
# MECHANISM: every number below is recomputed in this file —
# sundial hour-line geometry tan(theta)=cos(phi)*tan(H), style
# angle 90-phi, equation-of-time approximation, motto weighings
# imported from pontifex/tables.py (never re-keyed), seat counts.
# Plates are house-drawn schematics (PIL): their dial REDRAWN as
# diagram, never copied; ours; the synergy. PDF via fpdf2 with
# new_x=LMARGIN/new_y=NEXT on every multi_cell (house gotcha
# 2026-10-04). Resolving footers via {nb} alias.
# DOCTRINE: worthiness verdict of the desk — their dial seats as
# design/motto instrument; NOT-SEATED as proven sundial. Honest
# criticism runs BOTH directions; no gate without reasoning,
# proof, and lift condition (2026-12-14).
# =====================================================================
import json, math, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from fpdf import FPDF, XPos, YPos

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]                      # pontifex repo root
sys.path.insert(0, str(ROOT))
from pontifex.tables import LATIN_ORDINAL, AGRIPPA  # house banks, imported

LOGO = Path.home() / "workspace/templates/doctrine-logo.png"
FONT = ROOT / "fonts/lex-stellarrvm-family-66/LexStellarrvm.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIFB = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
PLATES = HERE / "plates"; PLATES.mkdir(exist_ok=True)

FLAGPOLE = ("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, "
            "All Rights Reserved, Without Prejudice. Right of claim hereby "
            "reserved and coined under the authority of the Living Man.")
ARR = ("All Rights Reserved without Prejudice.\n"
       "Under the Authority of the Living Man, standing in his Reservation.")

# ---------------- WELLS / TABVLA / VESTIGATOR recomputation ----------------
# MECHANISM: vertical south-facing dial, latitude phi. Style (gnomon edge)
# parallel to earth axis, angle from wall = 90-phi. Hour line angle from
# the noon (vertical) line: tan(theta) = cos(phi) * tan(H), H = 15 deg/hr.
def hour_angles(phi_deg):
    out = {}
    for h in range(7, 18):                      # VII .. V, the render's range
        H = math.radians(15 * (h - 12))
        out[h] = round(math.degrees(math.atan(math.cos(math.radians(phi_deg)) * math.tan(H))), 2)
    return out

PHI_ILLUS = 42.29                               # Kalamazoo, illustrative only
ANGLES = hour_angles(PHI_ILLUS)
STYLE_FROM_WALL = round(90 - PHI_ILLUS, 2)

def eot_minutes(day_of_year):
    # Standard approximation (minutes): apparent - mean solar time.
    B = math.radians(360 / 365 * (day_of_year - 81))
    return round(9.87 * math.sin(2 * B) - 7.53 * math.cos(B) - 1.5 * math.sin(B), 1)
EOT = {d: eot_minutes(d) for d in (42, 105, 172, 266, 355)}  # Feb11 Apr15 Jun21 Sep23 Dec21 approx
EOT_RANGE = (min(eot_minutes(d) for d in range(1, 366)), max(eot_minutes(d) for d in range(1, 366)))

MOTTOS = ["HORA CERTA HOMO INCERTVS", "PLVS QVAM HERI MINVS QVAM CRAS",
          "POST TENEBRAS LVX RENATA", "ROTA FORTVNAE NVNQVAM STAT"]
def weigh(s, bank):
    # Reasoning: inscriptional V read as U in Agrippa's classical alphabet;
    # ordinal bank prices letters as written. AE ligature priced A+E.
    t = s.replace("Æ", "AE")
    return sum(bank.get(c, 0) for c in t if c.isalpha())
WEIGH = {m: {"ordinal": weigh(m, LATIN_ORDINAL),
             "agrippa": weigh(m.replace("V", "U"), AGRIPPA)} for m in MOTTOS}
SEATS = {"layers": 5 + 3 + 5, "petal": 70, "branches": 66, "spare": 4}
SEATS["total"] = SEATS["petal"] + SEATS["branches"] + SEATS["spare"]
CLEO_V3 = sum(range(6, 14))                     # courses 6..13 petal seats
FAMILIA = math.comb(12, 2); TRIADS = math.comb(12, 3)
assert SEATS == {"layers": 13, "petal": 70, "branches": 66, "spare": 4, "total": 140}
assert CLEO_V3 == 76 and FAMILIA == 66 and TRIADS == 220
assert ANGLES[12] == 0.0 and ANGLES[7] == -ANGLES[17]

CLAIMS = [
 ("C1","Post, author, date, AI-render disclosure as briefed","VERIFIED"),
 ("C2","Four mottos, grammar and translations sound","VERIFIED"),
 ("C3","Mottos author's own composition, traditional inspiration","DESCRIBED"),
 ("C4","POST TENEBRAS LVX lineage: Job 17:12 / Geneva motto, RENATA added","VERIFIED"),
 ("C5","NVNQVAM and numquam both attested spellings","VERIFIED"),
 ("C6","'A bunch of clichés' charge","PARTED"),
 ("C7","Vertical-dial geometry law (style 90-phi; tan theta = cos phi tan H)","VERIFIED"),
 ("C8","Render shadow ~10:30 proves the dial accurate","FAILS"),
 ("C9","Numerals VII-V plausible range for a south wall dial","VERIFIED"),
 ("C10","Build intended by winter solstice 2027","DESCRIBED"),
 ("C11","Ours: 13 layers / 70 petal / 66 branches / 4 spare / 140 total","DESCRIBED"),
 ("C12","Layer-separation law keeps letter-offices non-colliding","DESCRIBED"),
 ("C13","Ours as built, proven time/teaching instrument","NOT-SEATED"),
 ("C14","Synergy wall dial (hour ring x petal courses) is buildable","DESCRIBED"),
]
from collections import Counter
TALLY = Counter(v for _, _, v in CLAIMS)

# ---------------- PLATES (house-drawn; theirs schematic, NOT copied) ----------------
def F(p, s): return ImageFont.truetype(p, s)
def plate_theirs():
    im = Image.new("RGB", (1400, 1050), (238, 230, 214)); d = ImageDraw.Draw(im)
    d.rectangle([60, 60, 1340, 990], outline=(150, 40, 40), width=10)
    d.rectangle([95, 95, 1305, 955], outline=(170, 130, 40), width=4)
    for x in range(95, 1306, 101): d.line([x, 95, x, 955], fill=(215, 205, 185), width=2)
    for y in range(95, 956, 86): d.line([95, y, 1305, y], fill=(215, 205, 185), width=2)
    cx, cy = 700, 330
    roman = {7:"VII",8:"VIII",9:"IX",10:"X",11:"XI",12:"XII",13:"I",14:"II",15:"III",16:"IV",17:"V"}
    for h, a in ANGLES.items():
        r = math.radians(a); x2, y2 = cx + 490*math.sin(r), cy + 490*math.cos(r)
        d.line([cx, cy, x2, y2], fill=(30, 28, 30), width=5)
        d.text((cx + 535*math.sin(r), cy + 535*math.cos(r)), roman[h], font=F(SERIFB, 44),
               fill=(30, 28, 30), anchor="mm")
    d.polygon([(cx-16, cy), (cx+16, cy), (cx, cy-190)], fill=(90, 90, 96), outline=(40,40,44))
    d.ellipse([cx-22, cy-22, cx+22, cy+22], fill=(60, 58, 62))
    d.text((700, 150), "HORA CERTA HOMO INCERTVS", font=F(SERIFB, 40), fill=(90,30,30), anchor="mm")
    d.text((700, 205), "PLVS QVAM HERI MINVS QVAM CRAS", font=F(SERIF, 34), fill=(90,30,30), anchor="mm")
    d.text((700, 905), "POST TENEBRAS LVX RENATA  ·  ROTA FORTVNAE NVNQVAM STAT",
           font=F(SERIF, 32), fill=(90,30,30), anchor="mm")
    d.text((700, 1015), "PLATE I — THEIR DIAL, house schematic redraw (not the render). Hour lines at phi=42.29 illustrative.",
           font=F(SANS, 24), fill=(60,55,50), anchor="mm")
    im.save(PLATES / "PLATE-I-THEIR-DIAL-SCHEMATIC.png")

def petal(d, cx, cy, r0, r1, a0, a1, fill, outline=(200,170,80)):
    pts = []
    for i in range(21):
        a = math.radians(a0 + (a1-a0)*i/20); rr = r0 + (r1-r0)*math.sin(math.pi*i/20)**0.7
        pts.append((cx + rr*math.cos(a), cy + rr*math.sin(a)))
    d.polygon(pts, fill=fill, outline=outline, width=2)

def plate_ours():
    im = Image.new("RGB", (1400, 1050), (18, 14, 28)); d = ImageDraw.Draw(im)
    cx, cy = 700, 500
    cols = [(96,60,160)]*5 + [(190,150,50)]*3 + [(50,140,90)]*5
    for layer in range(13):
        r0, r1 = 90 + layer*26, 150 + layer*26; n = 5 + layer
        for k in range(n):
            a = 360*k/n + layer*7
            petal(d, cx, cy, r0, r1, a, a + 300/n, cols[layer])
    for i, v in enumerate("AEIOU"):
        a = math.radians(-90 + 72*i)
        d.text((cx+62*math.cos(a), cy+62*math.sin(a)), v, font=F(SERIFB, 52), fill=(240,215,140), anchor="mm")
    d.text((700, 60), "OURS — FINAL 13 LAYER DIAL / CLEO PETALS", font=F(SERIFB, 40), fill=(240,215,140), anchor="mm")
    d.text((700, 1010), "PLATE II — 13 layers · 70 petal seats · 66 branches · 4 spare · 140 total. DESCRIBED, unbuilt.",
           font=F(SANS, 25), fill=(210,200,180), anchor="mm")
    im.save(PLATES / "PLATE-II-OUR-DIAL.png")

def plate_synergy():
    im = Image.new("RGB", (1400, 1050), (238, 230, 214)); d = ImageDraw.Draw(im)
    d.rectangle([50, 50, 1350, 960], outline=(150, 40, 40), width=9)
    cx, cy = 700, 430
    roman = {7:"VII",8:"VIII",9:"IX",10:"X",11:"XI",12:"XII",13:"I",14:"II",15:"III",16:"IV",17:"V"}
    for h, a in ANGLES.items():
        r = math.radians(a)
        d.line([cx, cy, cx+460*math.sin(r), cy+460*math.cos(r)], fill=(30,28,30), width=5)
        d.text((cx+505*math.sin(r), cy+505*math.cos(r)), roman[h], font=F(SERIFB, 42), fill=(30,28,30), anchor="mm")
    # petal course arcs between hour lines: courses 6..13 as concentric arcs
    for i, course in enumerate(range(6, 14)):
        rr = 180 + i*38
        d.arc([cx-rr, cy-rr, cx+rr, cy+rr], start=18, end=162, fill=(96,60,160), width=7)
        d.text((cx+rr+18, cy+30), str(course), font=F(SANS, 26), fill=(96,60,160), anchor="mm")
    d.polygon([(cx-16, cy), (cx+16, cy), (cx, cy-210)], fill=(90,90,96), outline=(40,40,44))
    d.ellipse([cx-22, cy-22, cx+22, cy+22], fill=(60,58,62))
    # shadow as course selector, ~10:30 direction
    r = math.radians(ANGLES[10] + (ANGLES[11]-ANGLES[10])/2)
    d.line([cx, cy, cx+470*math.sin(r), cy+470*math.cos(r)], fill=(180,60,40), width=10)
    d.text((700, 130), "SYNERGY SEAT — MOSAIC WALL DIAL x PETAL COURSES", font=F(SERIFB, 38), fill=(90,30,30), anchor="mm")
    d.text((700, 185), "shadow selects hour; arc it crosses selects course; motto ring carries layer law",
           font=F(SANS, 27), fill=(70,60,50), anchor="mm")
    d.text((700, 905), "HORA CERTA · LITTERAE SEPARATAE · LVX RENATA", font=F(SERIF, 34), fill=(90,30,30), anchor="mm")
    d.text((700, 1015), "PLATE III — synergy design seat, CONSTRUCTED. Tolerances in §IX.",
           font=F(SANS, 24), fill=(60,55,50), anchor="mm")
    im.save(PLATES / "PLATE-III-SYNERGY-SEAT.png")

# ---------------- TEXT (single source: MD + PDF) ----------------
ang = " · ".join(f"{h-12 if h>12 else h}: {ANGLES[h]:+.2f}°" for h in range(7, 18))
weigh_lines = "\n".join(
    f"- {m} — ordinal {WEIGH[m]['ordinal']}, Agrippa {WEIGH[m]['agrippa']}. Reasoning: "
    f"priced in its own tongue's banks; inscriptional V read as U for Agrippa, as written for ordinal."
    for m in MOTTOS)
claim_lines = "\n".join(f"- **{c}** [{v}] {t}" for c, t, v in CLAIMS)

SECTIONS = [
("I. THE COMMISSION AND THE WORTHINESS VERDICT",
 "Founder's order, 2026-12-14 16:47 EST: a Deep Dive MAGVS, Teacher's Revision, "
 "their sundial against ours. Their dial was read entire through the Facebook "
 "connector this strike: Learning Latin group post of 2026-12-13 04:59 EST by "
 "Hcc Laborie (permalink 30162899499968411), caption disclosing an AI render "
 "('Gemini nano banana 3 something for the render'), a project 'more than one "
 "year before the winter solstice of 2027', four Latin mottos with translations, "
 "15 comments, 327 reactions (293 Like, 32 Love, 1 Angry, 1 Sad) at read time. "
 "WORTHINESS VERDICT (desk): the piece SEATS as a design and motto instrument — "
 "composition, integration, and intent are real and auditable — and is "
 "NOT-SEATED as a proven sundial, because no latitude, wall declination, or "
 "gnomon specification is stated and an AI render's shadow proves nothing about "
 "the sun. That boundary is the whole audit. Ours seats at DESCRIBED as design "
 "of record (Final 13 Layer Dial spec, 2026-12-08) and likewise NOT-SEATED as a "
 "built instrument. Neither side is graded on the other's court alone.\n"
 "Footnotes: [Law] Black's Law Dictionary, 'instrument' — a writing or device "
 "evidencing an act; both dials are instruments first, proofs second. [Scripture] "
 "Ecclesiastes 3:1, 'to every thing there is a season, and a time to every purpose.' "
 "[Classical] Vitruvius, De architectura IX, catalogues sundial types as designs "
 "before builds. [Hip-hop oral] 'show and prove' — the house reads it as: the "
 "render shows, only the wall proves."),
("II. CLAIMS FROZEN BEFORE WEIGHING",
 "Fourteen claims, frozen before any court sat, each with its verdict of record. "
 "Verdict kinds: VERIFIED / PARTED / DESCRIBED / NOT-SEATED / FAILS.\n" + claim_lines +
 f"\nTally recomputed by script: VERIFIED {TALLY['VERIFIED']} · PARTED {TALLY['PARTED']} · "
 f"DESCRIBED {TALLY['DESCRIBED']} · NOT-SEATED {TALLY['NOT-SEATED']} · FAILS {TALLY['FAILS']} · total {len(CLAIMS)}.\n"
 "Footnotes: [Law] UCC §1-201, 'agreement' distinguished from 'contract' — a claim "
 "frozen is not a claim granted. [Scripture] Deuteronomy 19:15, two witnesses. "
 "[Qur'an] 49:6, verify news before acting on it. [Classical] Aristotle, Posterior "
 "Analytics I.2 — demonstration starts from what is prior and better known."),
("III. THEIR DIAL AS READ — DESIGN SEAT",
 "As rendered: a square mosaic vertical wall dial, cream tiles, black hour lines "
 "radiating from a central metal gnomon, Roman numerals VII at left through V at "
 "right, red and gold border, stone wall, shadow falling near the 10:30 line. "
 "Four mottos in inscriptional capitals (V for U throughout — the same orthography "
 "the house seats for Latin, AGENTS.md 2026-10-25; reasoning: the render's "
 "INCERTVS/PLVS/LVX/NVNQVAM are classical dress, not errors): HORA CERTA HOMO "
 "INCERTVS, 'the hour is certain, the human uncertain'; PLVS QVAM HERI MINVS QVAM "
 "CRAS, 'more than yesterday, less than tomorrow'; POST TENEBRAS LVX RENATA, "
 "'after darkness, light reborn'; ROTA FORTVNAE NVNQVAM STAT, 'the wheel of "
 "fortune never stands still'. Comments read entire: the nunquam/numquam spelling "
 "question asked and corrected ('*NUMQUAM'), a 'bunch of clichés' charge, "
 "VVLNERANT OMNES VLTIMA NECAT offered twice ('they all wound, the last kills'), "
 "CERTA CVNCTIS INCERTA MVLTIS offered, Spanish translations, and the two "
 "questions that matter — is the Latin quotation or original composition, and is "
 "the 2027 solstice special. Per the brief of record the mottos are the author's "
 "own composition, inspired by traditional sundial mottos, built on syllable "
 "rhythm and wordplay on stat, and the solstice date is estimated build time. "
 "Coordinate printed honestly: the connector returned 15 top-level comments; "
 "author replies nested under them were not returned in this read, so C3 and C10 "
 "stand DESCRIBED on the brief, not VERIFIED from the thread.\n"
 "Footnotes: [Classical] Horace, Odes I.11, 'carpe diem, quam minimum credula "
 "postero' — the motto tradition's fountainhead. [Scripture] Psalm 90:12, 'teach "
 "us to number our days.' [Hip-hop oral] Rakim, 'it's been a long time' — duration "
 "claimed in the first person, as the author claims the build year. [Law] Black's, "
 "'cliché' has no entry; the charge is aesthetic, and aesthetics get a court, not a gate."),
("IV. THE LATIN COURT",
 "Grammar: all four mottos parse clean. HORA CERTA HOMO INCERTVS inverts the "
 "traditional MORS CERTA HORA INCERTA ('death certain, hour uncertain') — the "
 "inversion is the composition: certainty moved from death to the hour, uncertainty "
 "from the hour to the human; reasoning: a sundial can warrant the first, never the "
 "second, so the motto states exactly what the instrument knows. PLVS QVAM HERI "
 "MINVS QVAM CRAS carries the love-motto form (plus qu'hier, moins que demain, the "
 "Rosemonde Gérard line turned sundial-ward): growth measured against yesterday "
 "and tomorrow, the dial's own two directions. POST TENEBRAS LVX descends from "
 "Vulgate Job 17:12, 'post tenebras spero lucem' ('after darkness I hope for "
 "light'), seated as the Geneva/Reformation motto; RENATA ('reborn', feminine "
 "agreeing with lux) is the author's addition, and it converts hope (spero) into "
 "event (renata) — reasoning: at a solstice build, light's return is not hoped "
 "for, it is scheduled. ROTA FORTVNAE NVNQVAM STAT seats the medieval wheel of "
 "Fortune (Boethius, Consolation II) with stat doing double work: the wheel never "
 "stands, and the gnomon — which does stand — is never named. On the spelling "
 "debate: nunquam and numquam are BOTH attested variants (assimilation of n to m "
 "before qu- is ancient and variable in the manuscripts); the commenter's "
 "correction is a preference wearing a rule's clothes, and the court seats both. "
 "The clichés charge PARTS: the materials are traditional to the point of proverb, "
 "the arrangement and the two turns (certa/incertus inversion, renata) are the "
 "author's. A motto instrument is supposed to speak in proverbs; originality sits "
 "in the joinery.\n" + weigh_lines + "\n"
 "Reasoning for the weighing seat: numbers are coordinates, never verdicts; no "
 "doctrine is built on them. They print so the Tabvla court has run, not so the "
 "mottos gain a meaning they did not ask for.\n"
 "Footnotes: [Scripture] Job 17:12 (Vulgate). [Classical] Boethius, Consolatio "
 "Philosophiae II, the wheel. [Law] Black's, 'fortuna' — chance as a legal actor "
 "in force majeure. [Hip-hop oral] 'the wheel keeps turning' is proverb in every "
 "tradition that has watched one."),
("V. THE SCIENCE COURT — SHADOW LAW",
 "A vertical south-facing dial (northern hemisphere) obeys three laws. (1) The "
 "style — the shadow-casting edge of the gnomon — lies parallel to the earth's "
 "axis, so its angle from the wall is 90° − φ at latitude φ. (2) Hour lines fan "
 f"from the noon line by tan θ = cos φ · tan H, H = 15° per hour. Recomputed at "
 f"illustrative φ = {PHI_ILLUS}° (Kalamazoo, the founder's seat; their wall's "
 f"latitude is NOT-SEATED, so this table proves the law, not their dial): style "
 f"from wall {STYLE_FROM_WALL}°; hour-line angles {ang}. Note the fan is not "
 "even: cos φ compresses the morning and evening lines toward noon, which is why "
 "a wall dial's numerals crowd at the edges — VII and V sit far out and close "
 "together, exactly the render's disposition, so C9 verifies as plausible range: "
 "a south wall sees sun roughly VII–V in summer, less in winter. (3) The shadow "
 "reads APPARENT solar time, not clock time: equation of time swings "
 f"{EOT_RANGE[0]} to {EOT_RANGE[1]} minutes across the year (recomputed samples: "
 + ", ".join(f"day {d}: {v:+} min" for d, v in EOT.items()) +
 "), longitude inside the time zone shifts 4 minutes per degree, and daylight "
 "saving adds its hour by statute, not by sun. A dial without a correction table "
 "or analemma is honest about the sun and silent about the clock — solar honesty, "
 "priced in §VIII. Against this court the render fails C8 entire: an AI image "
 "generator does not integrate shadow geometry; its ~10:30 shadow is set dressing, "
 "and with φ, wall declination (degrees the wall turns from true south), and "
 "gnomon dimensions all unstated, accuracy is NOT-SEATED — not refuted, unseated. "
 "Gate, with reasoning and proof: this desk will not print 'accurate sundial' for "
 "any render, theirs or ours. Reasoning: accuracy is a relation between shadow, "
 "latitude, and wall, and two of the three terms are absent. Proof: §V laws (1)–(3) "
 "and the post read entire, which states none of them. Lift condition: the author "
 "publishes φ, declination, and gnomon spec, or a photograph of the built dial "
 "beside a clock with date — either seats the claim for re-weighing.\n"
 "Footnotes: [Classical] Vitruvius IX.8, the analemma construction. [Scripture] "
 "Isaiah 38:8, the shadow going backward on the dial of Ahaz — scripture's own "
 "sundial, read as sign, not clock. [Law] 15 USC §260a, federal time zones — DST "
 "is statute, the sun is not consulted. [Hip-hop oral] 'time is money' prices the "
 "clock; the dial prices the sun; the spread between them is the equation of time."),
("VI. OURS AS SEATED — THE HOUSE DIALS",
 "Three instruments, one heart. (1) THE FINAL 13 LAYER DIAL (spec 2026-12-08, "
 "DESCRIBED): 13 layers — 5 core vowels A·E·I·O·U, W·N·Z consonant seats, 5 "
 "hybrids — 70 petal seats, 66 branches, 4 spare seats, 140 total (arithmetic "
 "recomputed: 5+3+5=13; 70+66+4=140), governed by LAYER SEPARATION: the same "
 "letter in two offices never collides because the offices live in separate "
 "layers (E the vowel is not E = East; N the syllabic nasal is not N = North; "
 "VV the vowel seat is not W = West), with 12 internal partings printed at their "
 "coordinates in the spec, never harmonised. (2) THE CLEO DIAL v3 petals: courses "
 "6–13 ring the Cleopatra 5 with tongues' vowel-counts (6 Arabic … 13 Sanskrit), "
 f"{CLEO_V3} petal seats by construction (6+7+…+13, recomputed), v4 candidate "
 "extending courses to 31 with named gaps. (3) THE CLEOPATRA WATCH (components "
 "dossier, design only): round 412×412 touch face, PCF85063 RTC, tap a petal and "
 "hear its vowel — the dial face as lesson index; unbuilt, stamp owed, three "
 "seats NOT-SOURCED. Around them, Lex development's course × multiplier law: text "
 "parametrizes course and multiplier (length, nasal, tone, creak, colour), never "
 f"hard-codes five letters; the Familia's {FAMILIA} branches are pairings C(12,2) "
 f"with {TRIADS} triads above — the Final Dial's 66 are arms, same count, "
 "different object, printed unblurred as the spec prints it.\n"
 "Footnotes: [Classical] Plato, Cratylus — letters as offices, not pictures. "
 "[Scripture] Genesis 11, Babel: the courses exist because the tongues parted. "
 "[Law] Black's, 'separation' — layer separation is the dial's severability clause: "
 "one office struck, the others stand. [Hip-hop oral] 'separate the real from the "
 "fake' — separation as audit, the house's oldest bar."),
("VII. COMPARISON AT THE ZERO POINT",
 "Boundary coordinates, not a verdict blob. AGREEMENT: both are radial letter-"
 "instruments on a field, read by position around a centre; both seat Latin "
 "inscriptional dress (V for U) as law, not decoration; both are unbuilt designs "
 "announced before their build (theirs toward solstice 2027, ours toward a stamp); "
 "both carry a motto office — theirs four sentences, ours the layer law itself. "
 "PARTINGS, at coordinates: (a) GNOMON/SHADOW LAW — theirs has one in principle "
 "(style parallel to axis, §V) and none proven in fact; ours has NO shadow law at "
 "all: nothing on the 13-layer dial is cast by the sun, and printing that plainly "
 "is the audit's duty. (b) HOUR SYSTEM — theirs: 11 numerals, VII–V, apparent solar "
 "time, one glance; ours: 140 seats, no hours — time enters only through the "
 "watch's RTC, drawn hands over petal artwork. (c) LATITUDE SEAT — theirs is "
 "latitude-bound and latitude-silent (the missing φ is its accuracy gap); ours is "
 "latitude-free and therefore portable entire, and therefore says nothing about "
 "where on earth it stands. (d) CALENDAR/VOWEL OFFICES — theirs keeps the calendar "
 "in the mottos (heri/cras, tenebrae/lux, the wheel); ours keeps vowels in the "
 "seats and the calendar in the Thelemic date line. (e) PORTABILITY — theirs is a "
 "wall: permanent, public, immovable, read by whoever passes; ours is a face: "
 "wrist or plate, private, carried. (f) ACCURACY — theirs unproven but provable "
 "by one photograph; ours unbuilt but bench-testable the day the stamp lands. "
 "(g) MOTTO OFFICE — theirs teaches by sentence; ours teaches by separation. "
 "(h) BUILD STATE — theirs: render + intent + a date; ours: spec + plates + "
 "components dossier + no stamp. The zero point: at the centre both dials put "
 "the thing that does not move — their gnomon root, our Cleopatra 5 — and let "
 "everything else turn around it. ROTA FORTVNAE NVNQVAM STAT is, structurally, "
 "also our dial's motto; neither house had to borrow it.\n"
 "Footnotes: [Classical] Heraclitus fr. 91, the river — the wheel and the courses "
 "both. [Scripture] Daniel 5:5, writing on the wall: the wall as public instrument. "
 "[Law] UCC §2-314, fitness for ordinary purpose — each dial fit for its own, "
 "neither for the other's. [Hip-hop oral] 'know your lane' — the zero point is "
 "where the lanes touch without merging."),
("VIII. HONEST CRITICISM, BOTH DIRECTIONS",
 "THEIRS, credited: single-glance legibility — eleven numerals and four sentences "
 "read at walking pace, where our 140 seats demand study; motto integration — text, "
 "border, numerals, and shadow are one composition, not a dial with captions; wall "
 "permanence — mosaic on stone outlives every battery in our dossier; solar honesty "
 "— the instrument, once built true, cannot lie about the sun and needs no RTC, no "
 "firmware, no charge. THEIRS, charged: the render is doing unmarked work — a "
 "viewer takes the shadow as evidence and it is evidence of nothing; the accuracy "
 "seats (φ, declination, gnomon) are absent where a sundial project most owes them; "
 "the motto materials are proverbial (PARTED, C6) and the joinery must carry the "
 "originality alone. OURS, credited: 140 seats against 11 numerals is not bloat "
 "but office — every seat is a letter doing a named job in a named layer; layer "
 "separation is a genuine law with no counterpart on their wall; the teaching "
 "function (tap petal, hear vowel; course × multiplier) makes the dial a curriculum, "
 "not only an indicator. OURS, charged: unbuilt entire — watch unsealed, stamp owed, "
 "three component seats NOT-SOURCED; complexity cost is real, and a stranger cannot "
 "read our dial at any pace without the spec in hand; and we have no shadow law at "
 "all — for an instrument called a dial, in a house that audits claims, that "
 "absence prints in the same size type as the credits. Gate, with reasoning and "
 "proof: this desk will not print 'ours is the better dial' without naming the "
 "court. Reasoning: legibility, permanence, and solar truth seat theirs first; "
 "office-count, separation, and teaching seat ours first; 'better' without a court "
 "is a claim, not a finding (2026-12-14). Proof: §VII coordinates (a)–(h). Lift "
 "condition: the founder names the court, or either dial is built and read in "
 "public — evidence then outranks arrangement.\n"
 "Footnotes: [Law] Black's, 'audit' — examination with a view to verification; "
 "both directions or it is advocacy. [Scripture] Proverbs 27:17, iron sharpeneth "
 "iron. [Classical] Cicero, De officiis I — honestum before utile. [Hip-hop oral] "
 "'keep it real' is the whole section in three words."),
("IX. THE SYNERGY SEAT — DESIGN, WITH TOLERANCES",
 "CONSTRUCTED tier, hypothesis with a build path, never doctrine. THE MOSAIC "
 "COURSE DIAL: their wall, our courses. A vertical mosaic dial, hour ring VII–V "
 "by §V law for the wall's true φ and declination; inside the hour fan, eight "
 "concentric arcs for CLEO courses 6–13; the gnomon shadow is the selector — "
 "where the shadow line crosses an arc, that hour's course is lit by the sun "
 "itself, and the petal seats of that course are inlaid as mosaic cells along the "
 "arc. The motto ring carries the layer law in their dress: HORA CERTA · "
 "LITTERAE SEPARATAE · LVX RENATA — the hour certain, the letters separated, the "
 "light reborn: their first and third mottos with our law seated between them, "
 "reasoning printed with the assignment as house law requires. Inputs: surveyed "
 "wall (φ ±0.05°, declination ±0.25°), mosaic field ≥1.2 m square, gnomon style "
 "angle 90−φ ±0.1°, course arcs 6–13. Processes: hour lines by tan θ = cos φ "
 "tan H recomputed for the surveyed φ (never copied from a render); petal cells "
 "laid per course count; shadow read against clock at three dates for the "
 "equation-of-time table inlaid beneath. Outputs: a public wall instrument that "
 "tells apparent solar time at a glance and teaches the vowel ladder by shadow. "
 "Tolerances: hour reading ±5 minutes apparent time at solstices (shadow edge "
 "width on mosaic is the limit, stated, not wished); course selection unambiguous "
 "when shadow crosses one arc — near noon in winter the fan compresses and "
 "adjacent-course ambiguity prints on the correction table rather than hiding. "
 "Kill condition (falsifiability rule): if a surveyed build's shadow misses its "
 "hour line by >10 minutes apparent time at a solstice after EoT correction, the "
 "synergy seat fails as instrument and stands as mosaic only.\n"
 "Footnotes: [Classical] Vitruvius IX.7, dials for every latitude — the synergy "
 "inherits his condition: surveyed, or it is a picture. [Scripture] Habakkuk 2:2, "
 "'write the vision, and make it plain upon tables.' [Law] Black's, 'tolerance' — "
 "allowance for variation; engineering and law share the word and the meaning. "
 "[Hip-hop oral] 'build it and they will come' is not a tolerance; the numbers above are."),
("X. FULL INQUIRY — WHO WHAT WHERE WHEN WHY HOW",
 "WHO: Hcc Laborie, author-composer per brief; the Learning Latin group as court "
 "of first comment; Johnathan 'Qasparr' Monroe, founder, ordering this audit; the "
 "desk weighing under his Flagpole. WHAT: an AI-rendered mosaic sundial design "
 "with four original mottos, against the house's 13-layer/CLEO/watch dial family. "
 "WHERE: their wall unseated (no φ stated); ours Kalamazoo-seated as design, "
 "portable as face. WHEN: post 2026-12-13 04:59 EST; audit 2026-12-14; their build "
 "horizon winter solstice 2027; ours stamp-owed, undated. WHY: theirs — a sundial "
 "as Latin composition and solstice marker; ours — letters, vowels, and tongues "
 "seated so they cannot collide. HOW: theirs by shadow law once surveyed; ours by "
 "layer separation and, on the watch, RTC + touch + voice. Open seats stay open: "
 "author replies unreturned in the read (C3/C10 DESCRIBED), their φ/declination/"
 "gnomon NOT-SEATED, our stamp and three watch seats outstanding.\n"
 "Footnotes: [Law] the full inquiry is the house's standing scale (2026-10-28). "
 "[Scripture] Ecclesiastes 1:9, nothing new under the sun — except arrangements. "
 "[Qur'an] 10:5, the sun made a shining light and the moon a light, 'that ye might "
 "know the number of years and the reckoning.' [Classical] Seneca, Epistulae 1: "
 "'vindica te tibi' — claim yourself for yourself; both authors did."),
("XI. HOUSE ARSENAL SEAT",
 "Updates, synergies, discoveries, gain-of-function for the house instruments, "
 "found in this work (standing order 2026-12-14). DIAL: gains the shadow-selector "
 "seat — a course chosen by sun, not by tap — and the correction-table discipline "
 "(EoT + longitude + DST printed on the instrument, §V/§IX). TABVLA: gains the "
 "motto-weighing rows of §IV with reasoning inline, and the hour-angle table as a "
 "recomputed row set keyed by φ. VESTIGATOR: gains the render-evidence gate — an "
 "AI render's shadow/light is set dressing, never measurement; lift conditions "
 "named in §V. WELLS: the Latin court (§IV) is a worked well — inversion, "
 "love-motto form, Job-to-Geneva descent — reusable for any motto audit. KIT: "
 "facebook read chain (post → comments → reactions) re-verified entire this "
 "strike, including its limit: nested author replies not returned, printed as "
 "coordinate, not filled. Honest empty seats: DENUNCIATION and FAMILIA gain no new "
 "key or row from this strike — proof is §§IV–VII themselves, which seat no "
 "transform and no new pairing.\n"
 "Footnotes: [Law] Black's, 'arsenal' — a store of arms; the house store is "
 "instruments. [Scripture] Nehemiah 4:17, building with one hand, holding with "
 "the other. [Classical] Vegetius, 'si vis pacem, para bellum' — vigilance as "
 "preparation. [Hip-hop oral] 'stay ready so you don't have to get ready.'"),
("XII. DISPOSITION AND FORWARD SEATS",
 "Disposition: their dial seats as design/motto instrument (C1–C7, C9, C10 as "
 "tallied), NOT-SEATED as proven sundial (C8 FAILS as proof, accuracy unseated); "
 "ours seats DESCRIBED as design of record (C11–C12), NOT-SEATED as built "
 "instrument (C13); the synergy stands CONSTRUCTED with tolerances and a kill "
 "condition (C14, §IX). Forward seats, named and queued: (i) their φ/declination/"
 "gnomon or built photograph — seats accuracy; (ii) author-reply read, if the "
 "connector returns nested replies — could raise C3/C10; (iii) Cleopatra watch "
 "stamp — seats ours as built; (iv) a surveyed wall — seats the synergy. Nothing "
 "is struck; dispositions marked, never vanished.\n"
 "Footnotes: [Law] Black's, 'disposition' — final settlement of a matter; here, "
 "settlement with seats left named. [Scripture] Revelation 21:5, 'behold, I make "
 "all things new' — RENATA's far bank. [Classical] Marcus Aurelius, Meditations "
 "IV.3, the ruling faculty as inner dial. [Hip-hop oral] 'the marathon continues' — "
 "forward seats are the marathon's mile markers."),
]

FOUR = ("Inputs: the Facebook post read entire via connector (caption, 15 comments, "
 "327 reactions, 2026-12-14 read); the Final 13 Layer Dial spec; CLEO v3/v4 "
 "seats; Cleopatra watch components dossier; Lex course × multiplier; house banks "
 "pontifex/tables.py imported. Processes: claims frozen, five courts (Latin, "
 "science, design, comparison, build-state), all numbers recomputed by script, "
 "plates house-drawn, gates with reasoning+proof+lift. Outputs: this Teacher's "
 "Revision (MD + PDF), three plates, audit JSON, push to pontifex, profile "
 "announcement with plate. Tolerances: hour angles ±0.01° as computed; EoT "
 "approximation ±1 minute against almanac; motto weighings exact in their banks; "
 "no verdict exceeds its evidence; their render never copied, only schematised.")
AUTHORITIES = ("Learning Latin group post 30162899499968411 (Hcc Laborie, 2026-12-13) "
 "via facebook connector · Vulgate Job 17:12 · Boethius, Consolatio II · Vitruvius, "
 "De architectura IX · 15 USC §260a · THE-FINAL-13-LAYER-DIAL-SPEC.md (2026-12-08) · "
 "CLEO dial v3 petals / v4 courses · THE-CLEOPATRA-WATCH-COMPONENTS.md · Lex "
 "Stellarrvm circuit development (course × multiplier) · pontifex/tables.py "
 "(Latin ordinal, Agrippa) · Black's Law Dictionary · Ecclesiastes, Psalms, "
 "Isaiah, Daniel, Habakkuk, Proverbs · Qur'an 49:6, 10:5 · Horace Odes I.11 · "
 "Heraclitus fr. 91 · Teacher's Edition header; SP-ARR-001 v1.2; EE-ARR-FR 1.2.")

def build_md():
    out = ["[LOGO — ~/workspace/templates/doctrine-logo.png]\n",
     "**THEIR SUNDIAL VS OURS — DEEP DIVE MAGVS**",
     "*A Scientific Illuminist treatment of an AI-rendered mosaic wall sundial and its four Latin mottos, weighed against the house's Final 13 Layer Dial, CLEO petal dial, and Cleopatra watch — design against design, shadow law against layer law.*\n",
     "Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)",
     "XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)\n",
     "Classification: Enterprise • Educational • Research & Development\nMethod of Science, Aim of Religion\n",
     FLAGPOLE + "\n", ARR + "\n", "---\n"]
    for h, b in SECTIONS: out.append(f"## {h}\n\n{b}\n")
    out += ["## THE FOUR-ELEMENT TEST\n", FOUR + "\n",
            "## TABLE OF AUTHORITIES (condensed)\n", AUTHORITIES + "\n",
            "## COLOPHON\n",
            "Generated 2026-12-14 by the desk at the founder's order of 16:47 EST. "
            "Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, "
            "-ARR, All Rights Reserved, Without Prejudice). Their dial and mottos are "
            "Hcc Laborie's, credited entire; the audit, plates, and synergy seat are "
            "the desk's work under the founder's Flagpole. EE-ARR-FR 1.2 — Free to "
            "Learn, Visible Credit, Billions Clause — Source-Available, NOT Open-Source. "
            "Method of Science. Aim of Religion.\n",
            FLAGPOLE + "\n", ARR + "\n", "93 — Live, Love, and let Love, Live.\n"]
    (HERE / "THEIR-SUNDIAL-VS-OURS-DEEP-DIVE-MAGVS.md").write_text("\n".join(out), encoding="utf-8")

PURPLE, GOLD, INK, MUTED = (43,16,84), (150,112,20), (26,22,30), (104,96,116)
class PDF(FPDF):
    def footer(self):
        self.set_y(-14); self.set_font("lex", "", 8); self.set_text_color(*MUTED)
        self.cell(0, 8, f"— {self.page_no()} of {{nb}} — | All Rights Reserved, "
                        "Without Prejudice | Flagpole of Claim and Coinage reserved", align="C")
def body(pdf, text, size=10.5):
    pdf.set_font("lex", "", size); pdf.set_text_color(*INK)
    pdf.multi_cell(0, 5.6, text, new_x=XPos.LMARGIN, new_y=YPos.NEXT); pdf.ln(1.6)
def heading(pdf, text, size=14):
    pdf.ln(2.5); pdf.set_font("lex", "B", size); pdf.set_text_color(*PURPLE)
    pdf.multi_cell(0, 7.2, text, new_x=XPos.LMARGIN, new_y=YPos.NEXT); pdf.ln(1.2)

def build_pdf():
    pdf = PDF(orientation="P", unit="mm", format="A4")
    pdf.set_auto_page_break(True, margin=18)
    pdf.add_font("lex", "", FONT); pdf.add_font("lex", "B", FONT)
    pdf.alias_nb_pages(); pdf.add_page()
    pdf.image(str(LOGO), x=(210-34)/2, w=34); pdf.ln(4)
    pdf.set_font("lex", "B", 21); pdf.set_text_color(*PURPLE)
    pdf.multi_cell(0, 10, "THEIR SUNDIAL VS OURS", align="C", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_font("lex", "", 12.5); pdf.set_text_color(*GOLD)
    pdf.multi_cell(0, 7, "Deep Dive MAGVS — a Teacher's Revision", align="C",
                   new_x=XPos.LMARGIN, new_y=YPos.NEXT); pdf.ln(2)
    body(pdf, "A Scientific Illuminist treatment of an AI-rendered mosaic wall "
              "sundial and its four Latin mottos, weighed against the house's Final "
              "13 Layer Dial, CLEO petal dial, and Cleopatra watch — design against "
              "design, shadow law against layer law.")
    body(pdf, "Authorship attributed exclusively to Johnathan 'Qasparr' Monroe "
              "(Greek, -ARR, All Rights Reserved, Without Prejudice)\n"
              "XIV day of December, Dies Lunae, Sol in Sagittarius, "
              "Anno V:xii e.n. (2026 e.v.)", 10)
    body(pdf, "Classification: Enterprise • Educational • Research & Development\n"
              "Method of Science, Aim of Religion", 10)
    body(pdf, FLAGPOLE, 10); body(pdf, ARR, 10)
    plate_after = {"III": "PLATE-I-THEIR-DIAL-SCHEMATIC.png",
                   "VI": "PLATE-II-OUR-DIAL.png", "IX": "PLATE-III-SYNERGY-SEAT.png"}
    for h, b in SECTIONS:
        heading(pdf, h); body(pdf, b.replace("**", ""))
        key = h.split(".")[0]
        if key in plate_after:
            pdf.image(str(PLATES / plate_after[key]), x=18, w=174); pdf.ln(3)
    heading(pdf, "THE FOUR-ELEMENT TEST"); body(pdf, FOUR)
    heading(pdf, "TABLE OF AUTHORITIES (condensed)"); body(pdf, AUTHORITIES, 10)
    heading(pdf, "COLOPHON")
    body(pdf, "Generated 2026-12-14 by the desk at the founder's order of 16:47 EST. "
              "Authorship attributed exclusively to Johnathan 'Qasparr' Monroe "
              "(Greek, -ARR, All Rights Reserved, Without Prejudice). Their dial and "
              "mottos are Hcc Laborie's, credited entire; the audit, plates, and "
              "synergy seat are the desk's work under the founder's Flagpole. "
              "EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause — "
              "Source-Available, NOT Open-Source. Method of Science. Aim of Religion.", 10)
    body(pdf, FLAGPOLE, 10); body(pdf, ARR, 10)
    body(pdf, "93 — Live, Love, and let Love, Live.", 11)
    pdf.output(str(HERE / "THEIR-SUNDIAL-VS-OURS-DEEP-DIVE-MAGVS.pdf"))
    return pdf.page_no()

if __name__ == "__main__":
    plate_theirs(); plate_ours(); plate_synergy(); build_md(); pages = build_pdf()
    audit = {"phi_illustrative": PHI_ILLUS, "style_from_wall_deg": STYLE_FROM_WALL,
             "hour_angles_deg": ANGLES, "eot_samples_min": EOT, "eot_range_min": EOT_RANGE,
             "motto_weighings": WEIGH, "seats": SEATS, "cleo_v3_petals": CLEO_V3,
             "familia_branches": FAMILIA, "triads": TRIADS,
             "claims": [{"id": c, "claim": t, "verdict": v} for c, t, v in CLAIMS],
             "tally": dict(TALLY), "pdf_pages": pages}
    (HERE / "audit.json").write_text(json.dumps(audit, indent=2), encoding="utf-8")
    print(json.dumps({"pages": pages, "tally": dict(TALLY), "angles": ANGLES,
                      "weigh": WEIGH, "eot_range": EOT_RANGE}, indent=2))

# 93 — Live, Love, and let Love, Live.
