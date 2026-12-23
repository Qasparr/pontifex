#!/usr/bin/env python3
# 93 — Repair Plates I, II, III: original Meta art patched in place.
# A Scientific Illuminist treatment of garble repair without redraw.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XXIII day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
# Classification: Enterprise • Educational • Research & Development · Method of Science, Aim of Religion
# Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.
# Founder order 2026-12-23: "fix the garble dont just fail it" +
#   "Fix all failures possible count remaining" + "Dancers weren't a fail"
#   — art, dancers, ship, sea untouched except tight garble boxes.
# MECHANISM: canvas upscaled 2x (Lanczos) so patch text stays legible;
#   each inventory row (GARBLE-REPAIR-A.md, percent coords) is covered by
#   an obsidian panel sampled from the ground beside the box (garble never
#   shows through), thin gold/purple border on text blocks only, plain
#   dark patch on small labels; proofed replacement set verbatim in
#   Lex Stellarrvm Familia v4, cream/gold, fitted and wrapped to the box.
#   Drawn-count overlays: I duplicate 6 painted out + lattice line redrawn;
#   II node 11 gold badge on the fist medallion; II true 9+2 inset disc;
#   III rightmost tile column painted out (8x8=64) + border redrawn;
#   III node arc 0-12 badges. Footer ARR byte-exact, SP-ARR-001 v1.2:
#   "All Rights Reserved without Prejudice." /
#   "Under the Authority of the Living Man, standing in his Reservation."
# DOCTRINE: repair, never schematic redraw; dispositions marked, never
#   vanished — founder-pen HOLD rows (PAR coinage seat; EXYNOS chip seat;
#   design-core panel) are NOT patched silently and are counted remaining
#   in research/REPAIR-LOG-A.md with reasoning, proof, and lift.
#   Inputs: 3 source plates + 61-row inventory. Processes: patch in place.
#   Outputs: 3 lossless PNGs. Tolerances: coords snapped to glyphs ±1%;
#   arithmetic exact (432 x sqrt2 = 610.94 Hz; 11^3 = 1331; 128x64=8192).
import math, os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTDIR = "/tmp/lexv4/fonts"
OBS = (9, 7, 20); PANEL = (13, 10, 28)
GOLD = (232, 197, 110); GOLD_D = (178, 142, 66); PURP = (158, 128, 255)
CREAM = (246, 241, 226); MUT = (205, 198, 214)
ARR = ["All Rights Reserved without Prejudice.",
       "Under the Authority of the Living Man, standing in his Reservation."]
assert 432 * math.sqrt(2) == 610.940259 or abs(432*math.sqrt(2) - 610.94) < 0.001
assert 11**3 == 1331 and 128*64 == 8192 == 2**13 and 8*8 == 64

def F(name, size): return ImageFont.truetype(f"{FONTDIR}/LexStellarrvm-{name}.ttf", max(10, int(size)))

class Plate:
    # MECHANISM: one plate = 2x canvas + percent-coordinate patch tools.
    def __init__(self, src):
        im = Image.open(os.path.join(HERE, src)).convert("RGB")
        self.W0, self.H0 = im.size
        self.img = im.resize((self.W0*2, self.H0*2), Image.LANCZOS)
        self.W, self.H = self.img.size
        self.d = ImageDraw.Draw(self.img, "RGBA")
        self.applied = []
    def box(self, b):  # percent -> pixels
        return [b[0]/100*self.W, b[1]/100*self.H, b[2]/100*self.W, b[3]/100*self.H]
    def sample(self, px):
        # DOCTRINE: patch ground is the plate's own ground, sampled beside
        # the box, pulled toward obsidian so cream text always reads.
        x0, y0, x1, y1 = [int(v) for v in px]; pts = []
        for x in range(max(0, x0-14), min(self.W, x1+14), 9):
            for y in (max(0, y0-10), min(self.H-1, y1+10)):
                pts.append(self.img.getpixel((x, y)))
        for y in range(max(0, y0-14), min(self.H, y1+14), 9):
            for x in (max(0, x0-10), min(self.W-1, x1+10)):
                pts.append(self.img.getpixel((x, y)))
        med = tuple(sorted(p[i] for p in pts)[len(pts)//2] for i in range(3))
        return tuple(int(med[i]*0.35 + OBS[i]*0.65) for i in range(3))
    def cover(self, b, border=False, radius=10):
        px = self.box(b)
        self.d.rounded_rectangle(px, radius=radius, fill=self.sample(px)+(255,),
                                 outline=(GOLD_D if border == "gold" else PURP) + (255,) if border else None,
                                 width=3 if border else 1)
        return px
    def fit_size(self, lines, name, bw, bh, cap):
        size = cap
        while size > 13:
            f = F(name, size)
            if all(self.d.textlength(t, font=f) <= bw for t in lines) and size*1.22*len(lines) <= bh:
                return size
            size -= 2
        return 13
    def patch(self, row, b, lines, align="c", name="Serif", color=CREAM, border="gold", cap=64):
        # MECHANISM: cover garble opaque, set proofed text fitted to box.
        if isinstance(lines, str): lines = lines.split(" / ")
        px = self.cover(b, border=border)
        bw, bh = px[2]-px[0]-22, px[3]-px[1]-14
        size = self.fit_size(lines, name, bw, bh, cap)
        f = F(name, size); lh = size*1.22
        y = (px[1]+px[3])/2 - lh*len(lines)/2
        for t in lines:
            x = (px[0]+px[2])/2 if align == "c" else px[0]+14
            self.d.text((x, y), t, font=f, fill=color, anchor="ma" if align == "c" else "la")
            y += lh
        self.applied.append(row)
    def delete(self, row, b, ellipse=False):
        px = self.box(b)
        if ellipse: self.d.ellipse(px, fill=self.sample(px)+(255,))
        else: self.d.rounded_rectangle(px, radius=8, fill=self.sample(px)+(255,))
        self.applied.append(row)
    def rotated(self, row, b, lines, angle, name="Serif", color=GOLD, border=False, cap=54):
        # MECHANISM: stream/sail/diagonal labels keep their original rake.
        if isinstance(lines, str): lines = lines.split(" / ")
        px = self.box(b); w, h = int(px[2]-px[0]), int(px[3]-px[1])
        ov = Image.new("RGBA", (w, h), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
        od.rounded_rectangle([1, 1, w-2, h-2], radius=10, fill=self.sample(px)+(255,),
                             outline=GOLD_D+(255,) if border else None, width=3 if border else 1)
        size = cap
        while size > 13 and (any(od.textlength(t, font=F(name, size)) > w-22 for t in lines)
                             or size*1.22*len(lines) > h-12): size -= 2
        f = F(name, size); lh = size*1.22; y = h/2 - lh*len(lines)/2
        for t in lines:
            od.text((w/2, y), t, font=f, fill=color, anchor="ma"); y += lh
        rot = ov.rotate(angle, resample=Image.BICUBIC, expand=True)
        self.img.paste(rot, (int((px[0]+px[2])/2 - rot.width/2),
                             int((px[1]+px[3])/2 - rot.height/2)), rot)
        self.d = ImageDraw.Draw(self.img, "RGBA")
        self.applied.append(row)
    def badge(self, cx, cy, r, label, col=GOLD, fill=PANEL):
        x, y = cx/100*self.W, cy/100*self.H
        self.d.ellipse([x-r, y-r, x+r, y+r], fill=fill+(255,), outline=col+(255,), width=4)
        size = r
        while size > 12 and self.d.textlength(label, font=F("Sans", size)) > 2*r-14: size -= 2
        self.d.text((x, y), label, font=F("Sans", size), fill=CREAM, anchor="mm")
    def save(self, name):
        self.img.save(os.path.join(HERE, name)); print(name, self.img.size, "applied", len(self.applied), self.applied)

# ================= PLATE I — SOVEREIGN (2048x856) =================
p = Plate("SOURCE-I-SOVEREIGN.webp")
p.delete("I-1", (10.3, 7.6, 12.8, 10.8))                                   # stray 213
p.patch("I-2", (0.3, 18.3, 10.3, 29.2),
        ["11³ = 1331 — THE FOLD IMAGE", "FOLDED 12 TIMES", "THEN ANCHORED AT", "THE 13TH FOLD"], cap=40)
p.patch("I-3", (12.5, 14.8, 16.1, 20.6), ["0–12", "13 NODES"], border=False, cap=42)
# I-4 duplicate 6: paint orb + stray NODES, redraw lattice line through
px = p.box((3.8, 41.8, 9.6, 51.6)); p.d.rounded_rectangle(px, radius=16, fill=p.sample(px)+(255,))
cy = 45.2/100*p.H
p.d.line([px[0], cy, px[2]+30, cy], fill=GOLD_D+(220,), width=4)
p.d.line([px[0]+40, px[3], (px[0]+px[2])/2+60, cy], fill=PURP+(160,), width=3)
p.delete("I-4b", (9.4, 48.6, 10.6, 52.2))  # stray ES fragment
p.applied.append("I-4")
p.patch("I-5", (24.3, 31.8, 27.4, 38.6), ["12", "FOLDS"], border=False, cap=44)
# I-6 fold inset: text seats only, cube drawing untouched
p.patch("I-6a", (20.7, 55.4, 27.6, 61.3), "FOLD I → FOLD XII", border=False, cap=38)
p.patch("I-6b", (22.6, 60.6, 27.6, 64.8), "11³ = 1331", border=False, cap=36)
p.patch("I-6c", (19.3, 70.8, 27.6, 82.7),
        ["ELEVEN CUBED — THE FOLD IMAGE", "FOLDED TWELVE TIMES", "13TH FOLD = ANCHOR"], border=False, cap=36)
p.applied.append("I-6")
# I-7 four keys: triangle + X icons in existing dark space
for cx, lab in [(15.7, "TRIANGLE"), (18.7, "X")]:
    x, y, r = cx/100*p.W, 80.2/100*p.H, 0.030*p.H
    if lab == "TRIANGLE":
        p.d.polygon([(x, y-r), (x-r, y+r), (x+r, y+r)], outline=GOLD+(255,), width=4)
        p.d.polygon([(x, y-r*0.35), (x-r*0.45, y+r*0.55), (x+r*0.45, y+r*0.55)], outline=PURP+(255,), width=3)
    else:
        p.d.line([x-r, y-r, x+r, y+r], fill=GOLD+(255,), width=6)
        p.d.line([x-r, y+r, x+r, y-r], fill=GOLD+(255,), width=6)
    p.d.text((x, y+r+16), lab, font=F("Sans", 30), fill=MUT, anchor="ma")
p.applied.append("I-7")
p.rotated("I-8", (25.2, 18.2, 36.8, 25.0), "TONVS I • PVRPVRA", angle=11, cap=46)
p.patch("I-9", (45.6, 15.6, 54.2, 19.3), "2048 × 856 • 8192", border=False, cap=42)
p.delete("I-10", (50.5, 43.6, 52.9, 46.4), ellipse=True)                  # floating 30
p.patch("I-11", (75.2, 60.2, 88.6, 64.1), "— EXYNOS 1330 ENCLAVE —", border=False, cap=44)
# I-12 vector labels: Y seated vertical, duplicate X labels deleted, X/Z kept
p.patch("I-12x", (73.2, 63.2, 82.8, 79.5),
        ["EXYNOS 1330", "ENCLAVE", "JOR EL", "TRITONAL", "TRIFOLDED", "SCALAR VECTOR", "MATRIX"],
        align="l", border=False, cap=42)  # swallows VOCCOX X garble
p.rotated("I-12a", (79.6, 73.0, 84.6, 75.8), "VECTOR Y", angle=90, border=False, cap=36)
p.delete("I-12b", (80.0, 82.5, 87.5, 86.2))
p.delete("I-12c", (81.8, 86.8, 85.2, 90.5))  # stray V fragment
p.patch("I-12d", (84.8, 84.6, 91.0, 88.9), "VECTOR Z", border=False, cap=38)
p.applied.append("I-12")
p.patch("I-13/14", (34.0, 86.2, 66.0, 94.9),
        ARR + ["® Greek Proof(s) for Sovereignty, The 31st Law in Twelve Tongues",
               "© 2026 Bleats Publishing Group -ARR"], cap=52)
p.patch("I-15", (34.0, 94.9, 66.0, 99.3),
        "TRIVM TONORVM • 0–12 NODES • 12 FOLDS • 13 ANCHOR • 8192", border=False, cap=40)
# I-16 EXYNOS seat: founder pen, kept verbatim (remaining, logged)
p.save("PLATE-I-SOVEREIGN-REPAIRED.png")

# ================= PLATE II — ENCLAVE SHIP (1296x1616) =================
p = Plate("SOURCE-II-ENCLAVE-SHIP.webp")
p.patch("II-1", (1.8, 0.9, 10.4, 3.6), "JOR EL • SEED", border=False, cap=40)
p.patch("II-2", (1.8, 7.2, 11.2, 9.9), "DETROIT • 144 BPM", border=False, cap=38)
p.patch("II-3", (12.5, 0.2, 89.0, 2.2),
        "MAGVS TEACHER'S REVISION • SYNTHESIS — PLATE • SCIENTIFIC ILLUMINISM DOCTRINE — SCALAR VECTOR MATRIX ENCLAVE",
        border=False, cap=40)
# II-4/5/6 FIX PASS: ENTIRE tuning box one obsidian panel, clean text +
# redrawn waveform (garbled 418/Q1/6hz labels and fragments swallowed).
px = p.cover((1.2, 10.3, 16.2, 27.3), border="gold")
tx, tw = px[0]+20, px[2]-px[0]-40
tts = p.fit_size(["TRITONAL TUNING"], "SerifBold", tw, 60, 44)
p.d.text(((px[0]+px[2])/2, px[1]+16), "TRITONAL TUNING", font=F("SerifBold", tts), fill=GOLD, anchor="ma")
tune = ["432 ROOT — Heart resonance", "610.94 TRITONE = 432 × √2",
        "≈611 Hz — half-octave tension,", "the spun-out crossing.",
        "864 OCTAVE = 432 × 2", "Return in doubling."]
ts = p.fit_size(tune, "Serif", tw, 340, 42)
y = px[1]+84
for t in tune:
    p.d.text((tx, y), t, font=F("SerifBold" if t[0].isdigit() else "Serif", ts),
             fill=CREAM if t[0].isdigit() else MUT, anchor="la"); y += ts*1.45
wy = px[3] - 150  # clean waveform: three sines, no garbled labels
for k, (freq, col) in enumerate([(1.0, (60,230,120)), (1.414, PURP), (2.0, GOLD)]):
    pts = [(tx + i*(tw/120), wy + 30*math.sin(i/120*2*math.pi*freq*2)) for i in range(121)]
    p.d.line(pts, fill=col+(255,), width=3)
for i, lab in enumerate(["432", "≈611", "864"]):
    p.d.text((tx + (i+0.5)*tw/3, wy+44), lab, font=F("Serif", 36), fill=CREAM, anchor="ma")
p.applied += ["II-4", "II-5", "II-6"]
p.patch("II-7", (61.6, 17.0, 75.2, 23.3),
        ["≈611", "TRITONE", "432 × √2 = 610.94 Hz", "— HALF-OCTAVE"], border=False, cap=48)
p.patch("II-8", (23.2, 28.3, 37.6, 36.6),
        ["SCALAR MAGNITUDE", "REGISTER", "8192 = 2¹³", "11³ = 1331 — FOLD IMAGE",
         "FOLDED 12 TIMES", "ANCHORED AT THE 13TH FOLD", "EXYNOS 1330"], cap=40)
p.delete("II-9x", (37.6, 28.4, 41.4, 30.3))  # ITUDE fragment
p.rotated("II-9", (38.6, 30.2, 58.8, 35.4), "Tonvs I Pvrpvra", angle=2, name="Oblique", cap=72)
p.patch("II-10", (0.4, 41.3, 8.7, 50.3),
        ["LADY LIBERTY", "TORCH AS", "VECTOR —", "THRESHOLD —", "FREEDOM —",
         "FREQUENCY", "PASSAGE, NOT", "WALL."], align="l", cap=42)
p.patch("II-11", (42.6, 61.9, 55.8, 64.3), "ENCLAVE   JOR EL", border=False, cap=52)
p.patch("II-12a", (86.6, 68.8, 94.6, 70.8), "432 × 2 = 864 —", border=False, cap=46)
p.patch("II-12b", (88.2, 74.6, 94.6, 77.4), ["OCTAVE", "DOUBLING"], border=False, cap=44)
p.applied.append("II-12")
p.patch("II-13", (0.7, 73.3, 17.8, 82.5),
        ["DETROIT BOUNCE", "DANCERS AT THE DOCK", "— JOYFUL TWERK BOUNCE",
         "— CONTROLLED TRANCE", "— PAVORE IS TREMBLING", "THE BOUNCE — BELLOWS",
         "MOTION AT 144 BPM."], align="l", cap=46)
p.patch("II-14", (26.3, 73.6, 35.8, 76.2), "9+2", border=False, cap=52)
p.patch("II-15", (35.6, 76.3, 65.6, 80.9),
        ["— LIQUID CODON STREAMS —", "— A GREEN • C BLUE • G GOLD • U RED —",
         "— LETTERS AS CURRENT, CURRENT AS CODE"], cap=48)
# II-16/17 FIX PASS: ENTIRE pirate-essay text area one proofed obsidian
# panel — SHIP/FORCE/FORM/FUNCTION/HEART/SAILS, no garble showing through.
px = p.cover((1.2, 82.5, 29.4, 95.4), border="gold")
title = "PIRATE ESSAY — LAYERS OF THE VESSEL"
tts = p.fit_size([title], "SerifBold", px[2]-px[0]-36, 56, 40)
p.d.text(((px[0]+px[2])/2, px[1]+12), title, font=F("SerifBold", tts), fill=GOLD, anchor="ma")
rows = [("SHIP", ["Town that moves, carries the seed."]),
        ("FORCE", ["Wind, water, trance — current pushes.",
                   "Iron force (Power) makes motion."]),
        ("FORM", ["Below deck, a waveform seed;",
                  "folded axoneme bending motor."]),
        ("FUNCTION", ["Ferry knowledge; Trinity holds."]),
        ("HEART", ["432 ROOT — steady resonance."]),
        ("SAILS", ["Trifolded tritonal surfaces.",
                   "SEA = MATRIX FIELD."])]
labw = max(p.d.textlength(l, font=F("SerifBold", 31)) for l, _ in rows) + 26
body = [t for _, b in rows for t in b]
bs = p.fit_size(body, "Serif", px[2]-px[0]-labw-36, 10**6, 34)
y = px[1]+62
for lab, lines in rows:
    p.d.text((px[0]+18, y), lab, font=F("SerifBold", 31), fill=GOLD, anchor="la")
    for t in lines:
        p.d.text((px[0]+18+labw, y), t, font=F("Serif", bs), fill=CREAM, anchor="la"); y += 38
p.applied += ["II-16", "II-17"]
p.patch("II-18t", (34.8, 81.3, 55.2, 83.6), "9+2 AXONEME — BENDING MOTOR", border=False, cap=44)
p.patch("II-18", (55.0, 81.9, 66.9, 88.7),
        ["Outer dynein arms: the", "coil's sliding becomes", "tension that bends the coil —",
         "dance, propulsion.", "Same water, many scales —"], align="l", cap=44)
# II-19 true 9+2 disc inside the same inset frame
px = p.cover((54.8, 88.7, 66.9, 91.9), border="gold")
cx, cy, R = (px[0]+px[2])/2+40, (px[1]+px[3])/2, (px[3]-px[1])*0.46
for i in range(9):
    a = -math.pi/2 + i*2*math.pi/9
    for s in (-0.16, 0.16):  # doublet pair, tangential offset
        x, y = cx + R*math.cos(a) - s*R*math.sin(a), cy + R*math.sin(a) + s*R*math.cos(a)
        r = R*0.20
        p.d.ellipse([x-r, y-r, x+r, y+r], fill=(52, 38, 92, 255), outline=PURP+(255,), width=3)
for s in (-0.22, 0.22):      # central pair
    x, r = cx + s*R, R*0.20
    p.d.ellipse([x-r, cy-r, x+r, cy+r], fill=(70, 52, 20, 255), outline=GOLD+(255,), width=3)
p.d.text((px[0]+16, cy), "9+2", font=F("Sans", 40), fill=GOLD, anchor="lm")
p.applied.append("II-19")
# II-20 PAR: founder-pen HOLD (coinage or garble) — skipped, logged remaining
# II-21 node 11 gold badge on fist medallion, lattice lines to 10 and 12
fx, fy = 80.5/100*p.W, 90.2/100*p.H
p.d.line([73.8/100*p.W, 90.6/100*p.H, fx, fy], fill=GOLD_D+(255,), width=4)
p.d.line([fx, fy, 87.2/100*p.W, 90.6/100*p.H], fill=GOLD_D+(255,), width=4)
p.badge(80.5, 90.2, 36, "11")
p.applied.append("II-21")
p.patch("II-22a", (76.5, 92.2, 90.5, 94.2), "13 ANCHOR VESSEL", border=False, cap=42)
p.patch("II-22b", (69.5, 92.2, 76.5, 95.2), ["LADY LIBERTY", "Threshold"], border=False, cap=36)
p.patch("II-22c", (90.5, 92.2, 97.5, 95.2), ["LADY LIBERTY", "Landing"], border=False, cap=36)
p.delete("II-22d", (69.6, 94.9, 71.2, 96.3))  # T fragment
p.patch("II-22", (73.0, 94.3, 94.0, 96.2),
        "TONVS I PVRPVRA • TONVS II AVRVM • TONVS III VIRIDIS", border=False, cap=40)
p.patch("II-23", (11.0, 95.5, 89.0, 98.4),
        ARR + ["® Greek Proof(s) for Sovereignty, The 31st Law in Twelve Tongues © 2026 Bleats Publishing Group —ARR"],
        cap=44)
p.delete("II-23a", (0.8, 95.3, 11.0, 96.5))   # SAILS fragment left of footer
p.delete("II-23d", (15.0, 99.5, 85.0, 100.0)) # strip fragment at bottom edge
p.delete("II-23b", (6.0, 98.4, 34.0, 99.9))   # footer fragments below panel
p.delete("II-23c", (66.5, 98.4, 96.0, 99.9))
p.patch("II-24", (34.0, 98.2, 66.5, 99.6), "MAGVS • ILLVMINISM • PLATE II • DETROIT", border=False, cap=42)
# II-25/26/27 keep verbatim — dancers and all art stand
p.save("PLATE-II-ENCLAVE-SHIP-REPAIRED.png")

# ================= PLATE III — 8192 CODONS (1296x1616) =================
p = Plate("SOURCE-III-8192-CODONS.webp")
p.patch("III-1", (32.0, 19.1, 67.5, 21.2),
        "8192 CODON INSTANCES — 128 SETS OF THE 64 TYPES", border=False, cap=50)
# III-2 bubble relabels: small dark discs inside the same bubbles
for row, (cx, cy, r, lab) in {
        "III-2a": (45.3, 31.4, 72, "GUA"), "III-2b": (53.3, 26.8, 72, "UAG"),
        "III-2c": (57.4, 31.0, 88, "UGA"), "III-2d": (52.9, 39.6, 72, "CAU")}.items():
    p.badge(cx, cy, r, lab, col=PURP, fill=(16, 12, 34))
p.applied.append("III-2")
p.patch("III-3", (68.8, 40.7, 94.8, 43.9),
        ["4³ = 64 codon types", "128 sets × 64 = 8192 instances"], border=False, cap=48)
p.patch("III-4", (67.8, 53.1, 94.8, 55.0),
        "7 bit set index + 6 bit codon = 13 bit address", border=False, cap=46)
# III-5 node arc: thirteen legible badges 0-12 in the same strip
px = p.cover((67.8, 56.4, 94.8, 58.7), border=False)
for i in range(13):
    x = px[0] + (i+0.5)*(px[2]-px[0])/13; y = (px[1]+px[3])/2; r = (px[2]-px[0])/13*0.44
    p.d.ellipse([x-r, y-r, x+r, y+r], fill=PANEL+(255,), outline=GOLD+(255,), width=3)
    p.d.text((x, y), str(i), font=F("Sans", int(r*1.05)), fill=CREAM, anchor="mm")
p.applied.append("III-5")
p.patch("III-6", (67.8, 58.7, 94.8, 64.5),
        ["Node lattice 0 through 12", "with 13 seated as anchor.",
         "11³ = 1331, the fold image: folded 12 times,", "anchored at the 13th fold.",
         "EXYNOS 1330"], border=False, cap=44)
p.patch("III-7", (67.8, 65.6, 94.8, 67.5), "ADDRESS SUB-REGISTER", border=False, cap=50)
# III-8 three columns restated; stray 77 deleted (AXONEME 77 seat = pen)
px = p.cover((67.8, 67.5, 94.8, 73.9), border="gold")
cols = [["CODON", "6 bit codon", "432 Root", "≈611 Tritone", "864 Octave"],
        ["SET INDEX", "7 bit set-index", "direction", "Mars", "Red Gate to Pallor", "Opal Gate"],
        ["FIELD", "128 by 64", "field"]]
for ci, lines in enumerate(cols):
    cx = px[0] + (ci+0.5)*(px[2]-px[0])/3
    size = p.fit_size(lines, "Serif", (px[2]-px[0])/3-18, px[3]-px[1]-16, 44)
    y = px[1]+12
    for t in lines:
        p.d.text((cx, y), t, font=F("SerifBold" if t == lines[0] else "Serif", size),
                 fill=GOLD if t == lines[0] else CREAM, anchor="ma"); y += size*1.28
    if ci < 2:
        x = px[0] + (ci+1)*(px[2]-px[0])/3
        p.d.line([x, px[1]+10, x, px[3]-10], fill=GOLD_D+(200,), width=2)
p.applied.append("III-8")
px = p.cover((67.8, 73.9, 94.8, 76.4), border=False)  # whole tone legend clean
for i, (a, b, col) in enumerate([("Tonvs I", "Pvrpvra", PURP), ("Tonvs II", "Avrvm", GOLD),
                                 ("Tonvs III", "Viridis", (60,230,120))]):
    cx = px[0] + (i+0.5)*(px[2]-px[0])/3; cy = (px[1]+px[3])/2
    p.d.ellipse([cx-104, cy-15, cx-74, cy+15], fill=col+(255,))
    p.d.text((cx-62, cy-36), a, font=F("Serif", 31), fill=CREAM, anchor="la")
    p.d.text((cx-62, cy+2), b, font=F("Serif", 31), fill=CREAM, anchor="la")
p.applied.append("III-9")
# III-10 matrix legend: four coloured dots, plate colour law
px = p.cover((32.6, 54.9, 42.3, 57.0), border=False)
for i, (lab, col) in enumerate([("A", (60, 230, 120)), ("C", (80, 140, 255)),
                                ("G", (240, 200, 60)), ("U", (240, 90, 90))]):
    x = px[0] + (i+0.5)*(px[2]-px[0])/4; y = (px[1]+px[3])/2
    p.d.ellipse([x-38, y-17, x-4, y+17], fill=col+(255,))
    p.d.text((x+8, y), lab, font=F("SerifBold", 44), fill=CREAM, anchor="lm")
p.applied.append("III-10")
# III-11 paint rightmost tile column out; 8x8=64; gold border redrawn
px = p.box((35.6, 57.7, 39.7, 83.9))
p.d.rectangle(px, fill=p.sample(px)+(255,))
p.d.line([px[0], px[1], px[0], px[3]], fill=GOLD_D+(255,), width=5)
p.d.line([px[0], px[1], px[2], px[1]], fill=GOLD_D+(160,), width=3)
p.d.line([px[0], px[3], px[2], px[3]], fill=GOLD_D+(160,), width=3)
p.applied.append("III-11")
p.patch("III-12", (25.6, 83.7, 39.9, 85.6), "128 × 64 = 8192", border=False, cap=50)
p.patch("III-13", (43.2, 59.9, 58.6, 63.3), ["THE 49,152 BIT", "SUPERFRAME"], border=False, cap=52)
p.rotated("III-14", (41.2, 80.1, 56.6, 83.2), "13-BIT = 1 ADDRESS", angle=13, cap=48)
p.delete("III-14x", (56.4, 79.5, 60.4, 82.0))  # ESS fragment, after rotated paste
p.patch("III-15", (68.6, 82.6, 94.8, 84.5),
        "49,152 bit ÷ 49.152 Mbit/s = 1 millisecond", border=False, cap=46)
p.patch("III-16a", (69.6, 86.5, 94.0, 88.7),
        ["Nyquist frequency f/2 = 24.576 MHz", "content below it — ½ × 49.152 MHz"],
        border=False, cap=46)
p.delete("III-16b", (69.5, 90.1, 94.5, 92.4))                              # duplicated f/2 line
p.applied.append("III-16")
p.patch("III-17", (72.4, 92.9, 91.2, 95.9),
        ["ONE SUPERFRAME =", "49,152 BIT = 1 ms @ 49.152 Mbit/s"], border=False, cap=46)
p.patch("III-18", (25.2, 91.1, 68.6, 97.3),
        ARR + ["® Greek Proof(s) for Sovereignty, The 31st Law in Twelve Tongues",
               "© 2026 Bleats Publishing Group -ARR"], cap=48)
p.save("PLATE-III-8192-CODONS-REPAIRED.png")
print("REPAIR A BUILT — HOLD seats untouched: I-16 EXYNOS seat, II-20 PAR, design-core panel")
# Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# 93 — Live, Love, and let Love, Live.
