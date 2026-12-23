#!/usr/bin/env python3
# 93 — Plates VII & VIII Repaired In Place, Meta art kept, garble patched.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe.
# Scientific Illuminism — Method of Science, Aim of Religion.
# MECHANISM: sources upscaled 2x (LANCZOS); each inventoried garble seat
#   (research/GARBLE-REPAIR-C.md, 27 patches) is covered by an opaque
#   obsidian/panel/cartouche-purple patch — no show-through — and re-lettered
#   in Lex Stellarrvm v4 (/tmp/lexv4/fonts) auto-fitted to its box. Missing
#   dial nodes 3/4/10 are overlay opal discs (radial gradient, gold rim) on
#   the ring line, restoring 13/13 without moving either gate. Lossless PNG.
# DOCTRINE: art, profiles, lotuses, scarabs, eye and gates are kept; only
#   garble is patched. ASPHERE -> PYRAMID • SPHERE is the printed default,
#   pen-seat flagged in research/REPAIR-LOG-C.md (coinage would override).
#   Dokkōdō gloss is labelled AND the literal precept printed. Footer ARR is
#   SP-ARR-001 v1.2 byte-exact, © 2026. No announce / push / MAGVS.
# Inputs: SOURCE-VII-TRVVTH.webp, SOURCE-VIII-CLEOPATRA.webp, GARBLE-REPAIR-C.
# Outputs: PLATE-VII-TRVVTH-REPAIRED.png, PLATE-VIII-CLEOPATRA-REPAIRED.png.
# Tolerances: text fitted inside its patch; patches opaque; art untouched
#   outside patch boxes.
import math, os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = "/tmp/lexv4/fonts"
# Palette from build_corrected_plates.py (MECHANISM: same house seats)
OBS, GOLD, PURP, GRN, CREAM, MUT, PANEL, RED = (7,5,16),(212,175,55),(150,120,255),(46,230,168),(245,240,225),(185,180,200),(18,14,34),(230,80,80)
CART = (34,18,66)      # cartouche purple ground
BOX  = (20,11,42)      # bottom-box panel ground
DARK = (14,9,30)       # scalar/footer panel ground

def font(name, size):
    return ImageFont.truetype(os.path.join(FONTS, f"LexStellarrvm-{name}.ttf"), size)

class Plate:
    """Percent-coordinate patching surface over a 2x-upscaled source."""
    def __init__(self, src):
        im = Image.open(os.path.join(HERE, src)).convert("RGB")
        self.im = im.resize((im.width*2, im.height*2), Image.LANCZOS)
        self.d = ImageDraw.Draw(self.im)
        self.W, self.H = self.im.size
    def box(self, x0,y0,x1,y1):
        return [self.W*x0/100, self.H*y0/100, self.W*x1/100, self.H*y1/100]
    def patch(self, x0,y0,x1,y1, fill=OBS, outline=None, width=2):
        b = self.box(x0,y0,x1,y1)
        self.d.rectangle(b, fill=fill, outline=outline, width=width)
        return b
    def poly(self, pts, fill=OBS):
        self.d.polygon([(self.W*x/100, self.H*y/100) for x,y in pts], fill=fill)
    def fit(self, text, name, max_w, start):
        s = start
        while s > 10 and self.d.textlength(text, font=font(name,s)) > max_w:
            s -= 2
        return font(name, s)
    def center(self, cx, cy, text, name, size, fill, max_w_pct=None):
        """Centred text at percent centre; auto-fit to max_w_pct if given."""
        f = self.fit(text, name, self.W*max_w_pct/100, size) if max_w_pct else font(name,size)
        self.d.text((self.W*cx/100, self.H*cy/100), text, font=f, fill=fill, anchor="mm")
        return f.size
    def lines(self, cx, y0, y1, rows):
        """rows: (text, fontname, size, fill, max_w_pct) evenly seated y0..y1."""
        n = len(rows)
        for i,(t,name,size,fill,mw) in enumerate(rows):
            cy = y0 + (y1-y0)*(i+0.5)/n
            self.center(cx, cy, t, name, size, fill, mw)
    def vertical(self, cx, cy, text, size, fill, max_h_pct):
        """Rotated vertical lettering (cartouche columns), fitted to height."""
        f = self.fit(text, "Serif", self.H*max_h_pct/100, size)
        w = int(self.d.textlength(text, font=f)) + 20
        layer = Image.new("RGBA", (w, f.size*2), (0,0,0,0))
        ImageDraw.Draw(layer).text((w/2, f.size), text, font=f, fill=fill+(255,), anchor="mm")
        layer = layer.rotate(90, expand=True)  # reads bottom-to-top, as printed
        self.im.paste(layer, (int(self.W*cx/100-layer.width/2),
                              int(self.H*cy/100-layer.height/2)), layer)
        self.d = ImageDraw.Draw(self.im)
    def opal_node(self, cx, cy, label):
        """Overlay disc matching nodes 2/5: opal face, gold rim, dark numeral."""
        r = self.W*0.024
        x, y = self.W*cx/100, self.H*cy/100
        disc = Image.new("RGBA", (int(r*2), int(r*2)), (0,0,0,0))
        dd = ImageDraw.Draw(disc)
        # radial opal gradient: cream core -> pink/blue/lavender rim
        stops = [(240,232,214),(232,198,216),(186,198,232),(158,138,210)]
        for i in range(int(r), 0, -1):
            t = i/r
            seg = min(2, int((1-t)*3)); u = (1-t)*3-seg
            col = tuple(int(stops[seg][k]+(stops[seg+1][k]-stops[seg][k])*u) for k in range(3))
            dd.ellipse([r-i, r-i, r+i, r+i], fill=col+(255,))
        dd.ellipse([2,2,r*2-3,r*2-3], outline=GOLD+(255,), width=7)
        dd.ellipse([10,10,r*2-11,r*2-11], outline=(120,95,30,255), width=2)
        self.im.paste(disc, (int(x-r), int(y-r)), disc)
        self.d = ImageDraw.Draw(self.im)
        self.center(cx, cy, label, "Serif", 64, (30,20,50))
    def star(self, cx, cy, r_pct, fill=GOLD):
        x, y, r = self.W*cx/100, self.H*cy/100, self.W*r_pct/100
        pts = []
        for i in range(8):
            a = math.pi/4*i - math.pi/2; rr = r if i%2==0 else r*0.32
            pts.append((x+rr*math.cos(a), y+rr*math.sin(a)))
        self.d.polygon(pts, fill=fill)
    def save(self, name):
        p = os.path.join(HERE, name)
        self.im.save(p)  # PNG lossless
        print(p, self.im.size)

ARR = ["All Rights Reserved without Prejudice.",
       "Under the Authority of the Living Man, standing in his Reservation.",
       "Greek Proof for Sovereignty — The 31³ Law in Twelve Tongues",
       "© 2026 Bleats Publishing Group -ARR"]

# ================= Plate VII — TRVVTH (7 patches) =================
p = Plate("SOURCE-VII-TRVVTH.webp")
# VII-1/2/3/4 one block seat (attribution kept verbatim, re-lettered so no
# show-through): Tarver period, Dokkōdō macrons, gloss LABELLED + literal
# precept printed, true arrows
p.patch(12,66.2,88,77.6)
p.lines(50,66.2,77.6,[
    ("ATTRIBUTION: UNBUILT AS MUSASHI","Sans",50,(168,110,255),70),
    ("Line traced to D. E. Tarver interpretation.","Oblique",48,CREAM,62),
    ("ANCHOR: Dokkōdō 1 — popular gloss","Sans",52,GRN,70),
    ('"Accept everything just the way it is."',"Oblique",54,(232,196,110),72),
    ('Literal: "Do not turn your back on the various Ways of this world."',"Oblique",40,CREAM,76),
    ("MEASURE → SIGN → VERIFY","Sans",54,CREAM,46),
])
# VII-5 tritone rounding labelled (432√2 = 610.94…)
p.patch(32.0,86.2,43.0,88.5,fill=DARK)
p.center(37.5,87.35,"• ≈611 Tritone","Serif",42,CREAM,10.6)
# VII-6+7 footer: canonical ARR byte-exact, © 2026, hedge/template struck
p.patch(9,91.2,91,97.3)
p.lines(50,91.2,97.3,[
    (ARR[0],"Serif",46,CREAM,80),
    (ARR[1],"Serif",46,CREAM,80),
    (ARR[2],"Serif",44,GOLD,80),
    (ARR[3],"Serif",44,CREAM,80),
])
p.save("PLATE-VII-TRVVTH-REPAIRED.png")

# ================= Plate VIII — CLEOPATRA (20 patches) =================
p = Plate("SOURCE-VIII-CLEOPATRA.webp")
# VIII-2 template residue struck
p.patch(20.8,1.3,43.2,3.3)
p.center(32,2.3,"SCALAR VECTOR MATRIX ENCLAVE","Sans",36,CREAM,22)
# VIII-3 ASPHERE -> PYRAMID • SPHERE (pen-seat default, flagged in log)
p.patch(42.8,3.9,57.2,5.8,fill=DARK)
p.center(50,4.85,"PYRAMID • SPHERE","Sans",38,GOLD,14)
# VIII-1 left title arc letter-salad blanked, star ornament only
p.poly([(16.8,11.0),(17.5,6.5),(19.5,4.0),(24.6,3.2),(25.1,4.3),
        (21.0,5.8),(19.0,8.8),(18.2,11.3)])
p.patch(20.5,3.3,25.6,4.7)
p.star(19.6,7.6,0.55)
# VIII-5/7 pseudo-hieroglyph columns blanked to cartouche purple
# (profiles, scarabs, lotuses kept — patches are the glyph columns only)
for x0,y0,x1,y1 in [(2.9,6.8,6.6,11.2),(2.9,18.3,7.0,22.7),
                    (93.0,6.8,97.0,11.2),(92.8,18.3,97.0,22.7),
                    (11.6,18.3,15.4,22.7),(84.6,18.3,87.9,22.7),
                    (2.9,22.7,7.0,23.6),(11.0,22.7,15.4,23.6),
                    (84.6,22.7,89.0,23.6),(93.0,22.7,97.0,23.6)]:
    p.patch(x0,y0,x1,y1,fill=CART)
# VIII-4/6 vertical cartouche columns re-lettered clean
p.patch(12.2,6.8,15.1,21.7,fill=CART)
p.vertical(13.65,14.25,"LEX STELLARRVM FAMILIA",40,GOLD,14.2)
p.patch(84.9,6.8,87.8,21.7,fill=CART)
p.vertical(86.35,14.25,"LEX STELLARRVM FAMILIA",40,GOLD,14.2)
# VIII-8/9/10 missing nodes restored on the ring: 13/13
p.opal_node(82.0,42.0,"3")
p.opal_node(80.0,52.0,"4")
p.opal_node(17.0,45.0,"10")
# VIII-11 ABRAHADABRA kept letter-exact, re-spaced so apex falls in H–A gap;
# clean double rule arcs replace the pseudo-notation band at this seat
p.patch(44.0,31.7,56.0,34.2)
p.d.arc(p.box(34,32.8,66,60.2),start=250,end=290,fill=GOLD,width=3)
p.d.arc(p.box(33.4,32.2,66.6,60.8),start=250,end=290,fill=GOLD,width=2)
p.center(50,32.95,"ABRAH  ADABRA","Serif",38,GOLD,11.5)
# VIII-12 centre ASPHERE seat, same default as VIII-3
p.patch(51.5,52.1,63.5,55.9,fill=OBS,outline=(120,95,30))
p.lines(57.5,52.1,55.9,[
    ("PYRAMID • SPHERE","Sans",36,GOLD,12.8),
    ("STAR","Sans",36,CREAM,12.8),
])
# VIII-13 east arrow mirrored: stream runs leftward into the dial
p.patch(85.8,52.6,97.8,58.0)
p.lines(91.8,52.6,58.0,[
    ("VECTOR","Serif",44,CREAM,11.5),
    ("← Liquid Codon","Serif",38,CREAM,11.5),
    ("Streams","Serif",38,CREAM,11.5),
])
# VIII-14 ankh re-seated clean + ≈611 rounding in the SCALAR box
p.patch(2.0,60.2,4.6,63.0,fill=DARK)
p.center(3.3,61.5,"☥","Sans",72,GOLD)
p.patch(5.6,66.3,13.2,71.3,fill=DARK)
p.lines(9.4,66.3,71.3,[
    ("Root","Serif",36,CREAM,7.2),
    ("≈611","Serif",56,CREAM,7.2),
    ("Tritone","Serif",38,CREAM,7.2),
])
# VIII-15 four bases, four dots (G no longer doubled)
p.patch(6.4,87.1,17.6,89.9,fill=BOX)
for i,(lab,col) in enumerate([("A",(220,90,160)),("C",GRN),("G",(90,140,255)),("U",GOLD)]):
    cx = 8.3 + i*2.45
    # legend colours as printed in the stream: A green C blue G gold U red —
    # dots here follow the box's own printed dot colours seat-for-seat
    col = [GRN,(90,140,255),GOLD,RED][i]
    b = p.box(cx-0.85,87.65,cx+0.85,89.35)
    p.d.ellipse(b,fill=col)
    p.center(cx,88.5,lab,"Sans",34,(15,10,30))
# VIII-16 digit salad struck; clean bracket frame, 7 + 6 = 13 centred
p.patch(21.9,84.6,41.0,89.8,fill=BOX)
p.d.rectangle(p.box(25.5,86.0,37.5,89.2),outline=GOLD,width=3)
p.center(31.5,87.6,"7 + 6 = 13","Serif",64,GOLD,11.5)
# VIII-17 three clean 8-bit block icons, labelled
p.patch(43.8,85.2,57.7,89.8,fill=BOX)
for i in range(3):
    cx = 46.4 + i*4.4
    p.d.rectangle(p.box(cx-1.5,85.9,cx+1.5,88.1),outline=GOLD,width=3)
    for k in range(8):  # eight bit cells, 4x2
        bx = cx-1.5 + (k%4)*0.75; by = 85.9 + (k//4)*1.1
        p.d.rectangle(p.box(bx+0.08,by+0.1,bx+0.67,by+1.0),
                      fill=[PURP,GOLD,GRN,(90,140,255)][k%4])
    p.center(cx,88.95,"8 bit","Sans",34,CREAM,4.0)
# VIII-18 bits->MHz step labelled; axis numerals cleaned
p.patch(59.3,80.2,76.7,86.3,fill=BOX)
p.lines(68,80.2,86.3,[
    ("49.152 Mbit/s","Serif",50,CREAM,16.8),
    ("1 ms frame · 1 bit/cycle","Serif",42,CREAM,16.8),
    ("Nyquist 24.576 MHz","Serif",46,CREAM,16.8),
])
p.patch(59.3,86.3,62.0,89.8,fill=BOX)
p.center(60.65,87.0,"49.152","Sans",28,MUT,2.5)
p.center(60.65,88.2,"24.576","Sans",28,MUT,2.5)
p.center(60.65,89.3,"0","Sans",30,MUT,2.5)
# VIII-19 withheld anchor stated: 1331 − 1 = 1330, cube kept as drawn lines
p.patch(79.3,80.2,97.7,89.8,fill=BOX)
p.lines(88.5,80.2,84.6,[
    ("11³ folded 12 times","Serif",46,CREAM,17.8),
    ("anchored at the 13th fold","Serif",42,CREAM,17.8),
    ("1331 − 1 = 1330","SerifBold",48,GOLD,17.8),
])
# isometric cube, clean line work
cx,cy,s = p.W*0.885, p.H*0.867, p.W*0.021
def pt(dx,dy): return (cx+dx*s, cy+dy*s)
front=[pt(-1,-0.7),pt(1,-0.7),pt(1,1.1),pt(-1,1.1)]
back=[pt(-0.45,-1.45),pt(1.55,-1.45),pt(1.55,0.35),pt(-0.45,0.35)]
for poly in (front,back):
    p.d.line(poly+[poly[0]],fill=GOLD,width=3)
for a,b in zip(front,back):
    p.d.line([a,b],fill=GOLD,width=3)
p.center(88.5,89.15,"EXYNOS 1330","Serif",50,GOLD,17.8)
# VIII-20 footer canonical ARR byte-exact, © 2026 (ankh/scarab art kept)
p.patch(15.5,91.2,89.2,97.7)
p.patch(10.5,91.2,15.5,93.8)  # footer line-start fragment, ankh below kept
p.lines(52.3,91.2,97.7,[
    (ARR[0],"Serif",44,CREAM,72),
    (ARR[1],"Serif",44,CREAM,72),
    (ARR[2],"Serif",42,GOLD,72),
    (ARR[3],"Serif",42,CREAM,72),
])
p.save("PLATE-VIII-CLEOPATRA-REPAIRED.png")
print("93 — Live, Love, and let Love, Live.")
