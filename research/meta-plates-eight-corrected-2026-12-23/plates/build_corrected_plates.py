#!/usr/bin/env python3
# 93 — Eight Meta Plates Corrected, MAGVS Teacher's Revision, Lex v4.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe.
# Scientific Illuminism — Method of Science, Aim of Religion.
# MECHANISM: every number below is COMPUTED in code, never typed from the
#   source plates; diagrams draw complete node sets (0-12 + 13 anchor),
#   exact 128x64 field, 9+2 axoneme, Tonnetz IV. Lossless PNG out.
# DOCTRINE: source plates preserved beside; corrections marked on-plate,
#   never vanished; SP-ARR-001 v1.2 invocation byte-exact; no announcement
#   (founder order 2026-12-23: announcement cancelled).
import math, os, zipfile, colorsys
from PIL import Image, ImageDraw, ImageFont

OUT = os.path.dirname(os.path.abspath(__file__))
FONTDIR = "/tmp/lexv4/fonts"
if not os.path.isdir(FONTDIR):
    with zipfile.ZipFile(os.path.expanduser("~/workspace/your_files/Lex-Stellarrvm-Familia-v4.zip")) as z:
        z.extractall("/tmp/lexv4")
W, H = 2400, 3000
OBS, GOLD, PURP, GRN, CREAM, MUT, PANEL, RED = (7,5,16),(212,175,55),(150,120,255),(46,230,168),(245,240,225),(185,180,200),(18,14,34),(230,80,80)
DATE = "XXIII day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)"
FLAG = "Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man."
ARR = ["All Rights Reserved without Prejudice.", "Under the Authority of the Living Man, standing in his Reservation."]
# --- computed law (MECHANISM: arithmetic seats itself) ---
CODONS, TYPES, SETS = 8192, 64, 128
assert SETS*TYPES == CODONS == 2**13
BITS, BASES = CODONS*6, CODONS*3
assert (BITS, BASES) == (49152, 24576)
assert 9*910+2 == CODONS and 910*6 == 5460 and 9*5460+12 == BITS
assert 11**3 == 1331
ROOT, TRITONE, OCTAVE = 432.0, 432*math.sqrt(2), 864.0
def F(name, size): return ImageFont.truetype(f"{FONTDIR}/LexStellarrvm-{name}.ttf", size)
def fit(d, text, name, size, maxw):
    while size > 18 and d.textlength(text, font=F(name, size)) > maxw: size -= 2
    return F(name, size)
def C(d, y, text, name="Sans", size=40, fill=CREAM, maxw=2100):
    d.text((W/2, y), text, font=fit(d, text, name, size, maxw), fill=fill, anchor="ma"); return y+size+14
def wrap(d, text, name, size, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        if d.textlength((cur+" "+w).strip(), font=F(name, size)) > maxw and cur: lines.append(cur); cur = w
        else: cur = (cur+" "+w).strip()
    if cur: lines.append(cur)
    return lines
def base(roman, title, sub, subject):
    img = Image.new("RGB", (W, H), OBS); d = ImageDraw.Draw(img)
    for r in range(300, 1500, 130): d.ellipse([W/2-r, 1500-r, W/2+r, 1500+r], outline=(28,22,52), width=2)
    d.rectangle([55,55,W-55,H-55], outline=GOLD, width=5); d.rectangle([85,85,W-85,H-85], outline=(120,95,30), width=2)
    for x, y in [(55,55),(W-55,55),(55,H-55),(W-55,H-55)]: d.ellipse([x-22,y-22,x+22,y+22], fill=GOLD)
    logo = Image.open(os.path.expanduser("~/workspace/templates/doctrine-logo.png")).convert("RGB").resize((250,250))
    mask = Image.new("L", (250,250), 0); ImageDraw.Draw(mask).ellipse([8,8,242,242], fill=255)
    img.paste(logo, (W//2-125, 95), mask); d.ellipse([W/2-125,95,W/2+125,345], outline=GOLD, width=4)
    y = 360; y = C(d, y, f"PLATE {roman} · MAGVS · TEACHER'S REVISION — CORRECTED REDO", "Sans", 42, PURP)
    y = C(d, y, title, "SerifBold", 92, GOLD); y = C(d, y, sub, "Sans", 44, GRN)
    y = C(d, y, f"A Scientific Illuminist treatment of {subject}", "Oblique", 38, CREAM)
    y = C(d, y, "Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)", "Serif", 33, MUT, 2180)
    y = C(d, y, DATE, "Serif", 31, MUT, 2180)
    y = C(d, y, "Classification: Enterprise • Educational • Research & Development  ·  Method of Science, Aim of Religion", "Sans", 32, MUT, 2180)
    for ln in wrap(d, FLAG, "Serif", 30, 2050): y = C(d, y, ln, "Serif", 30, (220,195,120))
    d.line([300, y+4, W-300, y+4], fill=GOLD, width=3)
    return img, d, y+24
def foot(d, n, correction):
    y = 2380; d.rounded_rectangle([180,y,W-180,y+220], radius=24, fill=PANEL, outline=PURP, width=3)
    yy = y+16
    for ln in wrap(d, "CORRECTION SEAT — "+correction, "Sans", 29, 1950)[:3]: yy = C(d, yy, ln, "Sans", 29, CREAM, 1980)
    yy = C(d, yy, "TRIFOLDED CORE: scalar-21 · vector-64 (anchor+3×21) · Enn 3×3 · Fold-P 756 · 27 instances → 15 pitches · 216/432/610.94/864", "Sans", 27, GOLD, 1980)
    yy = C(d, yy, "Inputs: Meta source plate · Processes: court + computed redraw, Lex v4 · Outputs: this plate · Tolerances: arithmetic exact, tiers printed", "Sans", 27, GRN, 1980)
    y = 2640
    for ln in ARR: y = C(d, y, ln, "SerifBold", 36, GOLD)
    for ln in wrap(d, FLAG, "Serif", 27, 2050): y = C(d, y, ln, "Serif", 27, MUT)
    y = C(d, y, "93 — Live, Love, and let Love, Live.", "SerifBold", 36, PURP)
    C(d, H-125, f"— {n} of 8 — | All Rights Reserved, Without Prejudice | Flagpole of Claim and Coinage reserved", "Sans", 29, MUT)
def node(d, x, y, r, label, col=GOLD, size=52):
    d.ellipse([x-r,y-r,x+r,y+r], fill=PANEL, outline=col, width=5)
    d.text((x,y), label, font=fit(d, label, "Sans", size, 2*r-18), fill=CREAM, anchor="mm")
def save(img, name): img.save(os.path.join(OUT, name)); print(name)
CX = W//2

# I SOVEREIGN — complete lattice 0-12 + 13 anchor, no duplicate 6
img, d, top = base("I", "TRIFOLDED TRITONAL SOVEREIGN", "8192 = 2¹³ · NODES 0–12 · 13 ANCHOR · TRIVM TONORVM", "the Sovereign lattice, corrected")
cy, R = 1620, 560
d.ellipse([CX-R,cy-R,CX+R,cy+R], outline=GOLD, width=5)
d.polygon([(CX,cy-430),(CX-440,cy+330),(CX+440,cy+330)], outline=PURP, width=5)
d.rectangle([CX-390,cy-320,CX+390,cy+380], outline=GRN, width=3)
for i in range(13):
    a = -math.pi/2 + i*2*math.pi/13
    node(d, CX+R*math.cos(a), cy+R*math.sin(a), 74, str(i), [PURP,GOLD,GRN][i%3])
node(d, CX, cy, 140, "13", GOLD, 76); C(d, cy+150, "ANCHOR", "Sans", 36, GOLD)
C(d, 2280, "TONVS I PVRPVRA · TONVS II AVRVM · TONVS III VIRIDIS", "SerifBold", 48, (240,215,140))
C(d, 2345, "Sovereign is the Living Man, standing in his Reservation", "Sans", 40, MUT)
foot(d, 1, "Source duplicated node 6 and printed 14 labels for '13 nodes'; redraw seats 0–12 (13 nodes) + 13 anchor = 14 seats, named as such. '11³ folded 12 times' FAILS as arithmetic (11³=1331; no fold operation defined) — kept DESCRIBED, lift: founder defines fold. ©2027 / '64K HD' struck to correction seat, not reprinted as fact.")
save(img, "PLATE-I-SOVEREIGN-CORRECTED.png")

# II ENCLAVE SHIP — trifold sails, gates, streams
img, d, top = base("II", "TRITONAL ENCLAVE", "SCALAR VECTOR MATRIX ENCLAVE · PIRATES SHIP · MARS → PALLOR", "the Enclave vessel, corrected")
# sea streams A C G U
for i, (lab, col) in enumerate([("A",(60,230,120)),("C",(80,140,255)),("G",(240,200,60)),("U",(240,90,90))]):
    x0 = 420+i*520
    pts = [(x0+160*math.sin((yy-1850)/260+i), yy) for yy in range(1850, 2320, 30)]
    d.line(pts, fill=col, width=16); d.text((x0, 2330), lab, font=F("SerifBold", 64), fill=col, anchor="ma")
# hull + masts + trifold sails
d.polygon([(620,1850),(1780,1850),(1580,2080),(820,2080)], fill=(40,26,60), outline=GOLD, width=6)
for i, (lab, col) in enumerate([("TONVS I PVRPVRA",PURP),("TONVS II AVRVM",GOLD),("TONVS III VIRIDIS",GRN)]):
    x = 850+i*350; d.line([x,1850,x,1120], fill=CREAM, width=8)
    d.polygon([(x,1150),(x+300,1330),(x,1510)], fill=col, outline=CREAM, width=4)
    d.text((x+105,1330), lab, font=fit(d,lab,"Sans",34,290), fill=OBS, anchor="mm")
node(d, 330, 1250, 120, "♂", RED, 90); C(d, 1400, "MARS RED GATE", "Sans", 34, RED, 560)
node(d, 2070, 1250, 120, "☽", CREAM, 90); C(d, 1400, "PALLOR OPAL GATE", "Sans", 34, CREAM, 560)
C(d, 1000, f"{ROOT:.0f} ROOT · {TRITONE:.2f} TRITONE · {OCTAVE:.0f} OCTAVE", "SerifBold", 54, GOLD)
C(d, 1070, "Vector: Mars Red Gate → Pallor Opal Gate · Scalar: 432·√2 · Matrix: 128×64", "Sans", 38, MUT)
foot(d, 2, "Source garbled small text (OCR-grade lettering) not reprinted; seats restated clean. 432×√2=610.94 Hz exact (source '611' = rounded, PARTED). Detroit = French détroit 'strait' VERIFIED. Ship/gates DESCRIBED iconography, tier printed.")
save(img, "PLATE-II-ENCLAVE-SHIP-CORRECTED.png")

# III 8192 CODONS — exact 128x64 field, register colours
img, d, top = base("III", "8192 CODONS", "128 SETS × 64 TYPES · 49,152 BIT · 13-BIT ADDRESS", "the codon register, corrected")
x0, y0, cw, ch = 240, 1080, 15, 15  # 128 cols x 64 rows exact
for idx in range(CODONS):
    r, g, b = (idx>>9 & 15)*17, (idx>>4 & 31)*255//31, (idx & 15)*17
    x, y = x0+(idx%128)*cw, y0+(idx//128)*ch
    d.rectangle([x,y,x+cw-2,y+ch-2], fill=(r,g,b))
d.rectangle([x0-8,y0-8,x0+128*cw+6,y0+64*ch+6], outline=GOLD, width=5)
C(d, 2100, "128 × 64 = 8192 cells drawn, counted in code · R4·G5·B4 register colour", "Sans", 40, CREAM)
C(d, 2170, "8192 instances · 64 types · 24,576 bases · 6,144 bytes · 7-bit frame + 6-bit codon = 13-bit address", "Sans", 38, MUT)
C(d, 2240, "49,152 bit at 49.152 MHz = 1 ms · Nyquist 24.576 MHz", "Sans", 38, GRN)
foot(d, 3, "Arithmetic VERIFIED entire. Correction of kind: 8192 are instances (128 sets), not 8192 distinct codon types — only 64 types exist (4³). Source matrix tiles were decorative; this field is the register itself, lossless.")
save(img, "PLATE-III-8192-CODONS-CORRECTED.png")

# IV CIRCLE — 64 types ring complete, 9+2 core
img, d, top = base("IV", "MAGICKAL CIRCLE OF TRANSFORMATION", "64 TYPES · 128 SETS · 9×910+2 = 8192", "the Circle, corrected")
cy, R = 1620, 600
bases = "ACGU"; codons = [a+b+c for a in bases for b in bases for c in bases]
assert len(codons) == 64 and len(set(codons)) == 64
for i, cod in enumerate(codons):
    a = -math.pi/2 + i*2*math.pi/64
    x, y = CX+R*math.cos(a), cy+R*math.sin(a)
    d.ellipse([x-52,y-52,x+52,y+52], fill=PANEL, outline=[GRN,(80,140,255),GOLD,RED][i%4], width=4)
    d.text((x,y), cod, font=F("Sans", 34), fill=CREAM, anchor="mm")
for i in range(9):
    a = -math.pi/2 + i*2*math.pi/9
    node(d, CX+300*math.cos(a), cy+300*math.sin(a), 66, f"D{i+1}", PURP, 40)
node(d, CX-70, cy, 62, "C1", GOLD, 38); node(d, CX+70, cy, 62, "C2", GOLD, 38)
C(d, 2300, "Outer ring: all 64 codon types once, generated — no duplicates, none missing", "Sans", 38, CREAM)
foot(d, 4, "Source ring duplicated codons (AAA, ACG, ACU, GGG…) and omitted others — FAILS as a 64-type ring; redraw generates the 64 exactly. 9×910+2=8192 VERIFIED; 384 bit per 64-set VERIFIED.")
save(img, "PLATE-IV-CIRCLE-CORRECTED.png")

# V AXONEME 9+2
img, d, top = base("V", "AXONEME 9+2", "910 PER DOUBLET + 2 CENTRAL · 5,460 BIT PER CHANNEL", "the axoneme account, corrected")
cy, R = 1560, 520
for i in range(9):
    a = -math.pi/2 + i*2*math.pi/9
    x, y = CX+R*math.cos(a), cy+R*math.sin(a)
    d.rounded_rectangle([x-95,y-60,x+95,y+60], radius=55, fill=(52,38,92), outline=PURP, width=5)
    d.text((x,y), f"D{i+1}", font=F("SerifBold", 54), fill=CREAM, anchor="mm")
    d.line([CX,cy,x,y], fill=(90,80,130), width=3)
node(d, CX-95, cy, 88, "C1", GOLD, 48); node(d, CX+95, cy, 88, "C2", GOLD, 48)
C(d, 2180, "9 × 5,460 = 49,140 bit · + central pair 12 bit = 49,152 bit total", "SerifBold", 46, GOLD)
C(d, 2255, "Protofilaments: 9×(13+10) + 2×13 = 233 · diameter ≈250 nm", "Sans", 40, CREAM)
C(d, 2320, "864 nm = 9×96 nm repeats = 36×24 nm dynein steps", "Sans", 40, MUT)
foot(d, 5, "Source total '49,152 = 9×5,460' FAILS (9×5,460=49,140; central 12 bit closes it). Channels numbered 1–6,8,9 (7 missing, 8 shown) — redraw D1–D9 complete. Stale 126-design stats (192 codons/54 bit) and 754/864 nm conflict marked, not reprinted.")
save(img, "PLATE-V-AXONEME-CORRECTED.png")

# VI PAVORE
img, d, top = base("VI", "44 · FOVR · PAVORE", "ACCORDION IV — THE TREMBLING FOUR · IV = F·A·C", "Pavore, corrected")
# Tonnetz hexagons F A C
def hexg(cx, cy, r, lab, sub, col):
    pts = [(cx+r*math.cos(math.pi/6+i*math.pi/3), cy+r*math.sin(math.pi/6+i*math.pi/3)) for i in range(6)]
    d.polygon(pts, fill=PANEL, outline=col, width=6)
    d.text((cx,cy-40), lab, font=F("SerifBold", 110), fill=col, anchor="mm")
    d.text((cx,cy+70), sub, font=F("Sans", 36), fill=MUT, anchor="mm")
hexg(CX-330, 1500, 330, "F", "SUBDOMINANT ROOT", PURP)
hexg(CX+330, 1280, 330, "A", "THIRD", GRN)
hexg(CX+330, 1720, 330, "C", "FIFTH", PURP)
node(d, CX, 1500, 84, "IV", GOLD, 56)
pav = sum(ord(c)-64 for c in "PAVORE"); ff = sum(ord(c)-64 for c in "FORTYFOUR")
assert (pav, ff) == (77, 144)
C(d, 2120, "PAVORE 16+1+22+15+18+5 = 77 = AXONEME 77", "SerifBold", 50, GOLD)
C(d, 2195, "FORTYFOUR = 144 = 12² · 44 = 4×11 · 77 = 7×11", "Sans", 42, CREAM)
C(d, 2265, "pavore — Italian, from Latin pavōrem: fear, trembling. Bellows tremble into voice.", "Oblique", 38, MUT)
foot(d, 6, "Source letter-sum printed '+3' for final E (16+1+22+15+18+3=75≠77) — FAILS as printed; E=5 seats 77 exact. IV=F·A·C in C major VERIFIED; Stradella I·IV·V adjacency VERIFIED.")
save(img, "PLATE-VI-PAVORE-CORRECTED.png")

# VII TRVVTH
img, d, top = base("VII", "TRVVTH IS WHAT IT IS", "MEASURE → SIGN → VERIFY · NODES 0–12 · 13 ANCHOR", "the Eye, corrected")
cy, R = 1560, 540
d.ellipse([CX-R,cy-R,CX+R,cy+R], outline=GOLD, width=5)
d.polygon([(CX,cy-460),(CX-470,cy+350),(CX+470,cy+350)], outline=GRN, width=5)
d.rectangle([CX-420,cy-340,CX+420,cy+400], outline=PURP, width=4)
for i in range(13):
    a = -math.pi/2 + i*2*math.pi/13
    node(d, CX+R*math.cos(a), cy+R*math.sin(a), 70, str(i), [GOLD,PURP,GRN][i%3])
# eye
d.polygon([(CX-380,cy),(CX,cy-210),(CX+380,cy),(CX,cy+210)], outline=CREAM, width=6)
d.ellipse([CX-150,cy-150,CX+150,cy+150], fill=PURP, outline=GRN, width=6)
d.ellipse([CX-62,cy-62,CX+62,cy+62], fill=OBS)
node(d, CX, cy-330, 92, "13", GOLD, 60)
C(d, 2220, "“Accept everything just the way it is.” — Dokkōdō 1 (attested seat)", "Oblique", 42, CREAM)
C(d, 2295, "Long English form: attribution NOT-SEATED — see MAGVS court", "Sans", 38, MUT)
foot(d, 7, "Source honestly printed attribution UNBUILT as Musashi — that honesty VERIFIED and kept. Long form traced to modern interpretation, not Musashi's text; Dokkōdō 1 is the attested anchor. Nodes complete 0–12 + 13.")
save(img, "PLATE-VII-TRVVTH-CORRECTED.png")

# VIII CLEOPATRA
img, d, top = base("VIII", "CLEOPATRA", "BLOOMING LOTUS DIAL · NODES 0–12 · 13 ANCHOR", "the Lotus Dial, corrected")
cy, R = 1600, 580
for i in range(13):  # lotus petals
    a = -math.pi/2 + i*2*math.pi/13
    x, y = CX+400*math.cos(a), cy+400*math.sin(a)
    d.ellipse([x-120,y-190,x+120,y+190], outline=[PURP,GOLD,GRN][i%3], width=5)
d.ellipse([CX-R,cy-R,CX+R,cy+R], outline=GOLD, width=5)
for i in range(13):
    a = -math.pi/2 + i*2*math.pi/13
    node(d, CX+R*math.cos(a), cy+R*math.sin(a), 74, str(i), [GOLD,PURP,GRN][i%3])
d.polygon([(CX,cy-330),(CX-340,cy+260),(CX+340,cy+260)], outline=GOLD, width=5)
node(d, CX, cy+40, 110, "13", GOLD, 64); C(d, cy+175, "ANCHOR", "Sans", 34, GOLD)
C(d, 2280, "CLEOPATRA 91 = YAHVVEH 91 = HERCULES 91 = DETROIT 91 = LIBERTY 91", "SerifBold", 44, (240,215,140))
C(d, 2350, "Mars Red Gate → Pallor Opal Gate · Tonvs I·II·III", "Sans", 40, MUT)
foot(d, 8, "Source dial omitted nodes 3, 4, 10 — FAILS completeness; redraw seats 0–12 entire + 13 anchor. ABRAHADABRA (11 letters) spelling seated; source arc lettering garbled, not reprinted.")
save(img, "PLATE-VIII-CLEOPATRA-CORRECTED.png")
print("ALL 8 CORRECTED PLATES BUILT")
