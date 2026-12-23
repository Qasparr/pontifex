#!/usr/bin/env python3
# 93 — Plates IV, V, VI Repaired In Place (original Meta art preserved)
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XXIII day of December, Dies Mercurii, Sol in Capricorn,
# Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion.
# Founder order 2026-12-23: "fix the garble dont just fail it" +
# "Fix all failures possible count remaining".
#
# MECHANISM: sources upscaled 2x Lanczos (1296x1616 -> 2592x3232).
#   Each inventory row (GARBLE-REPAIR-B.md, % coords) gets an opaque
#   obsidian patch fully covering the garble (no show-through), thin
#   gold/purple border on text blocks, Lex v4 proofed text fitted and
#   wrapped inside the box. Drawn counts are repaired by generated
#   overlays inside the existing rim/band/frame: IV exact 64-codon
#   ring (all distinct, first-base colour), IV+V 9-doublet discs
#   (9 at 40 deg + central pair), V 9-channel row 1-9 (tube 7 seated),
#   V 9 longitudinal capsules (9x96=864), VI Stradella panel swap
#   F-C-G. Arithmetic is computed/asserted, never typed on trust:
#   9*910+2=8192, 9*5460+12=49152, PAVORE addends sum 77,
#   432*sqrt(2)=610.94, 864=9*96=36*24.
# DOCTRINE: original art kept; only garble/count boxes patched.
#   HOLD claims (MHz clock, EXYNOS, named central codons, 144 BPM,
#   Greek-proof/31^3 footer clause, Trifolded wiring) are NOT seated
#   by the desk: the honest inventory patch is applied (claim removed
#   / exact form printed) and seating remains the founder's pen,
#   logged in research/REPAIR-LOG-B.md. Canonical ARR (SP-ARR-001
#   v1.2) byte-exact, (c)2026, plate numbers IV/V/VI; chord IV on VI
#   (subdominant) untouched. Nothing announced or pushed.
# Inputs: SOURCE-IV/V/VI plates + GARBLE-REPAIR-B inventory.
# Processes: patch, overlay, fit, read-back, iterate.
# Outputs: PLATE-IV-CIRCLE-REPAIRED.png, PLATE-V-AXONEME-REPAIRED.png,
#   PLATE-VI-PAVORE-REPAIRED.png (lossless).
# Tolerances: arithmetic exact; coords +-1.5% re-registered on read-back.
# 93 — Live, Love, and let Love, Live.
import math, os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTDIR = "/tmp/lexv4/fonts"
OBS, PANEL = (7, 5, 16), (16, 12, 30)
GOLD, PURP, GRN, CREAM, MUT = (212,175,55), (150,120,255), (46,230,168), (245,240,225), (200,195,210)
BASECOL = {"A": (46,200,110), "C": (70,140,255), "G": (230,185,60), "U": (235,80,80)}
ARR = ["All Rights Reserved without Prejudice.",
       "Under the Authority of the Living Man, standing in his Reservation."]
# --- computed law ---
assert 9*910+2 == 8192 and 9*5460+12 == 49152 and 128*64 == 8192
assert 16+1+22+15+18+5 == 77 and 6+15+18+20+25+6+15+21+18 == 144
assert 864 == 9*96 == 36*24 and 11**3 == 1331
TRITONE = f"{432*math.sqrt(2):.2f}"; assert TRITONE == "610.94"
CODONS64 = [a+b+c for a in "ACGU" for b in "ACGU" for c in "ACGU"]
assert len(set(CODONS64)) == 64

def F(name, size): return ImageFont.truetype(f"{FONTDIR}/LexStellarrvm-{name}.ttf", max(10, int(size)))

class Plate:
    def __init__(self, src):
        im = Image.open(os.path.join(HERE, src)).convert("RGB")
        self.img = im.resize((im.width*2, im.height*2), Image.LANCZOS)
        self.W, self.H = self.img.size
        self.d = ImageDraw.Draw(self.img)
    def box(self, b):  # % -> px
        return [b[0]/100*self.W, b[1]/100*self.H, b[2]/100*self.W, b[3]/100*self.H]
    def pt(self, x, y): return (x/100*self.W, y/100*self.H)
    def patch(self, b, fill=OBS, border=GOLD, radius=10, pad=0.25):
        x0,y0,x1,y1 = self.box((b[0]-pad, b[1]-pad*0.8, b[2]+pad, b[3]+pad*0.8))
        self.d.rounded_rectangle([x0,y0,x1,y1], radius=radius, fill=fill,
                                 outline=border, width=3 if border else 1)
        return [x0,y0,x1,y1]
    def text(self, b, lines, name="Sans", size=44, fill=CREAM, align="c",
             border=GOLD, bg=OBS, pad=0.25, leading=1.18):
        if isinstance(lines, str): lines = lines.split("\n")
        x0,y0,x1,y1 = self.patch(b, fill=bg, border=border, pad=pad)
        w, h = x1-x0-16, y1-y0-10
        # wrap long lines
        def wrap(sz):
            out=[]
            for ln in lines:
                cur=""
                for wd in ln.split():
                    t=(cur+" "+wd).strip()
                    if self.d.textlength(t, font=F(name,sz))>w and cur: out.append(cur); cur=wd
                    else: cur=t
                out.append(cur)
            return out
        sz=size
        while sz>16:
            ls=wrap(sz)
            if len(ls)*sz*leading<=h and all(self.d.textlength(l,font=F(name,sz))<=w for l in ls): break
            sz-=2
        ls=wrap(sz); total=len(ls)*sz*leading; y=(y0+y1)/2-total/2
        for ln in ls:
            if align=="c": self.d.text(((x0+x1)/2,y),ln,font=F(name,sz),fill=fill,anchor="ma")
            else: self.d.text((x0+14,y),ln,font=F(name,sz),fill=fill,anchor="la")
            y+=sz*leading
        return ls
    def blank(self, b, fill=OBS, pad=0.2):
        x0,y0,x1,y1=self.box((b[0]-pad,b[1]-pad*0.8,b[2]+pad,b[3]+pad*0.8))
        self.d.rectangle([x0,y0,x1,y1],fill=fill)
    def vtext(self, b, txt, size=40, fill=CREAM):
        x0,y0,x1,y1=self.patch(b,border=GOLD)
        w,h=int(x1-x0),int(y1-y0)
        strip=Image.new("RGB",(h,w),OBS); sd=ImageDraw.Draw(strip)
        sz=size
        while sz>16 and sd.textlength(txt,font=F("Sans",sz))>h-16: sz-=2
        sd.text((h/2,w/2),txt,font=F("Sans",sz),fill=fill,anchor="mm")
        self.img.paste(strip.rotate(90,expand=True),(int(x0),int(y0)))
        self.d=ImageDraw.Draw(self.img)
        self.d.rounded_rectangle([x0,y0,x1,y1],radius=10,outline=GOLD,width=3)
    def disc9(self, cxp, cyp, rp, tube_len=None, label=None):
        """9 doublets at 40deg + central pair inside existing rim.
        rp = radius in % of width. Obsidian disc fully covers 12-tube art."""
        cx,cy=self.pt(cxp,cyp); R=rp/100*self.W
        self.d.ellipse([cx-R,cy-R,cx+R,cy+R],fill=(10,8,22),outline=GOLD,width=5)
        self.d.ellipse([cx-R*0.92,cy-R*0.92,cx+R*0.92,cy+R*0.92],outline=(120,95,30),width=2)
        tl = tube_len or R*0.50; tw = R*0.095
        for i in range(9):
            a=-math.pi/2+i*2*math.pi/9
            # spoke
            self.d.line([cx+R*0.30*math.cos(a),cy+R*0.30*math.sin(a),
                         cx+R*0.88*math.cos(a),cy+R*0.88*math.sin(a)],fill=(150,125,60),width=3)
            # doublet: two parallel capsules offset perpendicular
            for s,col in [(-1,(105,80,175)),(1,(45,150,135))]:
                px,py=-math.sin(a)*s*tw*0.55, math.cos(a)*s*tw*0.55
                x1,y1=cx+R*0.86*math.cos(a)+px, cy+R*0.86*math.sin(a)+py
                x2,y2=x1-tl*math.cos(a), y1-tl*math.sin(a)
                self.d.line([x1,y1,x2,y2],fill=col,width=int(tw))
                self.d.ellipse([x1-tw/2,y1-tw/2,x1+tw/2,y1+tw/2],fill=(240,215,140),outline=GOLD,width=2)
                self.d.ellipse([x2-tw/2,y2-tw/2,x2+tw/2,y2+tw/2],fill=col,outline=GOLD,width=2)
        # central pair
        cw,ch=R*0.13,R*0.46
        for s,col in [(-1,(130,105,205)),(1,(65,175,155))]:
            x=cx+s*cw*0.62
            self.d.rounded_rectangle([x-cw/2,cy-ch/2,x+cw/2,cy+ch/2],radius=max(2,int(cw/2)-2),
                                     fill=col,outline=GOLD,width=3)
        if label:
            self.d.text((cx,cy+R*0.80),label,font=F("Sans",int(R*0.14)),fill=GOLD,anchor="mm")
    def save(self,name):
        self.img.save(os.path.join(HERE,name)); print(name,self.img.size)

# ================= PLATE IV =================
p=Plate("SOURCE-IV-CIRCLE.webp")
# IV-07 full ring overlay FIRST (under later text patches): annulus + 64 exact
cx,cy=p.pt(50.5,43.0); R=35.0/100*p.W
_rin=int(R-175); _inner=p.img.crop((int(cx-_rin),int(cy-_rin),int(cx+_rin),int(cy+_rin)))
_mask=Image.new("L",(_rin*2,_rin*2),0); ImageDraw.Draw(_mask).ellipse([0,0,_rin*2,_rin*2],fill=255)
for rr,wd,col in [(R,235,OBS),(R+118,4,GOLD),(R-118,4,GOLD)]:
    p.d.ellipse([cx-rr,cy-rr,cx+rr,cy+rr],outline=col,width=wd)
p.d.pieslice([cx-R-118,cy-R-118,cx+R+118,cy+R+118],start=-35,end=215,fill=OBS)  # cover original tokens bottom/sides
p.img.paste(_inner,(int(cx-_rin),int(cy-_rin)),_mask); p.d=ImageDraw.Draw(p.img)
p.d.ellipse([cx-R-118,cy-R-118,cx+R+118,cy+R+118],outline=GOLD,width=4)
p.d.ellipse([cx-_rin,cy-_rin,cx+_rin,cy+_rin],outline=GOLD,width=3)
for i,cod in enumerate(CODONS64):
    a=-math.pi/2+i*2*math.pi/64
    x,y=cx+R*math.cos(a),cy+R*math.sin(a); r=46
    p.d.ellipse([x-r,y-r*1.12,x+r,y+r*1.12],fill=BASECOL[cod[0]],outline=GOLD,width=3)
    p.d.text((x,y),cod,font=F("Sans",34),fill=(10,8,20),anchor="mm")
# IV-11 centre 9+2 disc (12 tubes -> 9)
p.disc9(50.5,43.0,10.4)
# IV-12 orbs D1..D9 clockwise from top (computed 40deg seats, r~18.5%w)
# text/template patches
p.text((4.0,10.1,16.0,11.8),"PLATE IV — OBSIDIAN",size=40,fill=GOLD)
p.text((83.0,10.1,97.5,11.8),"REVISION No. IV / 8192",size=40,fill=CREAM)
p.text((79.5,97.0,97.5,98.6),"FIG. IV — 8192 → 49,152",size=38,fill=CREAM)
p.blank((46.4,5.6,50.8,7.9))  # IV-04 small OF only, above TRANSFORMATION                                   # IV-04 duplicate OF
p.text((32.5,12.1,68.5,14.0),"8192 CODONS — 49,152 BIT TOTAL",size=46,fill=CREAM)  # IV-05 honest
p.text((12.5,14.6,27.8,18.7),"OUTER RING — 64 CODON TYPES\nEACH 5.625°",size=36,fill=CREAM)  # IV-06 (full ring done)
p.text((62.5,18.4,90.5,20.8),"384 BIT — 64 CODONS × 6 BIT",size=40,fill=GOLD)     # IV-08
p.text((68.5,60.5,83.5,63.5),"384 BIT — 64 CODONS",size=40,fill=GOLD)             # IV-09 false-eq
p.vtext((11.9,38.0,14.9,57.0),"128 SETS × 64 CODONS = 8192",size=42)               # IV-10
p.text((39.0,58.4,62.0,62.6),"CENTRAL PAIR — 2 CODONS · 12 BIT\nTWO CENTRAL POINTS",size=40,fill=CREAM,bg=PANEL)  # IV-13 honest
p.text((2.2,28.6,12.8,32.4),"ENTER • ACTIVATE\nVECTOR • HEAT • MOTION",size=34,fill=CREAM)           # IV-14
p.vtext((77.3,65.5,81.3,76.6),"TRANSFORMATION",size=40)                            # IV-15
p.text((83.8,75.0,95.2,78.0),"49,152 BIT FRAME",size=40,fill=CREAM)                # IV-16 honest
p.text((41.0,90.5,67.0,93.1),f"SCALAR: 432 ROOT • {TRITONE} TRITONE • 864 OCTAVE\nMATRIX: 128 × 64 FIELD",size=36,fill=CREAM,bg=PANEL)  # IV-17
p.text((58.0,87.6,72.8,90.4),"{ D1 • D2 • D3 •···• D9 }",size=40,fill=GOLD,bg=PANEL)  # IV-18
p.text((75.2,90.0,97.8,94.4),"NODES 0–12 · ANCHOR = 13th SEAT",size=38,fill=CREAM,bg=PANEL)  # IV-19 honest
p.text((26.5,93.3,76.0,96.8),ARR+["© 2026 Bleats Publishing Group — ARR"],name="Serif",size=40,fill=GOLD)  # IV-20
p.text((27.5,97.1,79.0,98.8),"SCIENTIFIC ILLVMINISM · LEX STELLARRVM FAMILIA · OBSIDIAN DOCTRINE",size=34,fill=CREAM)  # IV-21
p.text((3.5,92.7,23.0,93.9),"drops schematic — not to count",size=32,fill=MUT,bg=PANEL)  # IV-22
p.disc9(36.0,87.6,3.4)                                                             # IV-23 mini icon
p.text((75.2,79.9,97.8,82.2),"BASE COLOUR KEY — 64 TYPES",size=40,fill=CREAM,bg=PANEL)  # IV-24 (full ring)
for i in range(9):
    a=-math.pi/2+i*2*math.pi/9
    x=50.5+17.6*math.cos(a); y=43.0+17.6*math.sin(a)*(p.W/p.H)
    px,py=p.pt(x,y); r=52
    p.d.ellipse([px-r,py-r,px+r,py+r],fill=PANEL,outline=GOLD,width=3)
    p.d.text((px,py),f"D{i+1}",font=F("SerifBold",44),fill=GOLD,anchor="mm")
# FIX PASS (coordinator readback): whole-block garble replacements
p.blank((61.5,21.2,79.5,24.2))  # inner right arc garble
p.text((61.5,21.2,79.5,24.2),"384 BIT — 64 CODONS × 6 BIT",size=36,fill=GOLD)
p.blank((19.6,38.0,23.2,56.0))  # inner left arc micro-garble (inside ring band)
p.text((2.2,28.6,12.8,33.1),"ENTER • ACTIVATE\nVECTOR • HEAT • MOTION",size=34,fill=CREAM)
p.vtext((76.7,65.5,81.3,76.6),"TRANSFORMATION",size=40)
p.text((75.3,82.2,97.7,90.3),["A — ADENINE — GREEN","C — CYTOSINE — BLUE","G — GUANINE — GOLD",
  "U — URACIL — RED","EACH CODON — 3 BASES · 6 BIT","ADDRESS: 7 BIT FRAME + 6 BIT CODON = 13 BIT"],
  size=36,fill=CREAM,bg=PANEL,align="l")  # base-key whole block
p.text((42.3,85.0,72.8,93.2),["9+2 AXONEME — CORE DOCTRINE","NINE OUTER DOUBLETS — 910 CODONS EACH","CENTRAL PAIR — TWO POINTS OF ORIGIN",
  "5,460 BIT PER DOUBLET · 12 BIT CENTRAL PAIR","9 × 910 + 2 = 8192 CODONS  { D1 • D2 • D3 •···• D9 }",
  f"SCALAR: 432 ROOT • {TRITONE} TRITONE • 864 OCTAVE","MATRIX: 128 × 64 FIELD"],
  size=36,fill=CREAM,bg=PANEL)  # core-doctrine whole block
p.text((43.0,54.4,58.0,56.7),"9+2 AXONEME\nNINE DOUBLETS + CENTRAL PAIR",size=34,fill=GOLD)
p.blank((45.0,56.8,56.0,58.3))
for _lab,_x in [("D6",43.5),("D5",57.5)]:  # redraw bottom orb labels over caption seam
    _px,_py=p.pt(_x,57.7); p.d.ellipse([_px-52,_py-52,_px+52,_py+52],fill=PANEL,outline=GOLD,width=3)
    p.d.text((_px,_py),_lab,font=F("SerifBold",44),fill=GOLD,anchor="mm")
p.blank((46.5,98.7,53.5,99.9))
p.save("PLATE-IV-CIRCLE-REPAIRED.png")

# ================= PLATE V =================
p=Plate("SOURCE-V-AXONEME.webp")
p.disc9(29.5,35.6,19.8)                                                            # V-04 transverse 12->9
# V-05 channel row 1-9 incl. tube 7
x0,y0,x1,y1=p.patch((60.2,46.2,84.8,56.8),fill=PANEL,border=PURP)
cols=[BASECOL[b] for b in "ACGUACGUA"]
for i in range(9):
    cx=x0+(i+0.5)*(x1-x0)/9; tw=(x1-x0)/9*0.52
    p.d.ellipse([cx-34,y0+14,cx+34,y0+82],fill=OBS,outline=GOLD,width=3)
    p.d.text((cx,y0+48),str(i+1),font=F("SerifBold",44),fill=CREAM,anchor="mm")
    p.d.rounded_rectangle([cx-tw/2,y0+96,cx+tw/2,y1-16],radius=max(2,int(tw/2)-2),
                          fill=cols[i],outline=GOLD,width=3)
    p.d.line([cx,y0+110,cx,y1-30],fill=(255,255,255),width=3)
# V-10 longitudinal 9 capsules inside frame
x0,y0,x1,y1=p.patch((15.2,64.2,88.3,77.8),fill=(12,9,26),border=GOLD)
seg=(x1-x0)/9
for i in range(9):
    sx=x0+i*seg
    p.d.line([sx,y0+10,sx,y1-10],fill=(150,125,60),width=3)
    for j,col in enumerate([(150,110,230),(70,160,255) if i%2 else (70,200,170)]):
        yy=y0+(y1-y0)*(0.16 if j==0 else 0.58); hh=(y1-y0)*0.26
        p.d.rounded_rectangle([sx+14,yy,sx+seg-14,yy+hh],radius=max(2,int(hh/2)-2),fill=col,outline=GOLD,width=3)
    p.d.text((sx+seg/2,y0+34),str(i+1),font=F("Sans",36),fill=GOLD,anchor="mm")
p.d.line([x1-2,y0+10,x1-2,y1-10],fill=(150,125,60),width=3)
# text patches
p.text((11.2,2.3,37.5,4.7),"MAGVS TEACHER'S REVISION PLATE · PLATE V",size=38,fill=CREAM,align="l")  # V-01
p.text((23.0,11.7,77.0,14.3),"AXONEME OF THAT SCALE — 49,152 BIT TOTAL",size=44,fill=CREAM)  # V-02 honest
p.text((1.0,22.6,13.8,29.0),"A-TUBULE:\n13 protofilaments\nB-TUBULE:\n10 protofilaments",size=36,fill=CREAM,align="l")     # V-03
p.text((85.2,43.0,97.3,57.6),["9 CHANNELS · 9 DOUBLETS","910 CODONS","PER DOUBLET","2,730 BASES","PER DOUBLET","5,460 BIT","PER CHANNEL","+2 CENTRAL · 12 BIT"],
       size=38,fill=CREAM,bg=PANEL)                                                # V-06/V-21
p.text((60.2,56.8,84.8,59.0),"49,152 BIT TOTAL = 9 × 5,460 + 12 CENTRAL",size=42,fill=GOLD,bg=PANEL)  # V-08 false-eq
p.text((38.4,79.0,46.6,81.6),"864 nm",size=52,fill=CREAM)                          # V-09
# V-11 keep title (9 capsules now true) — no patch
p.text((71.0,80.0,95.5,83.8),"864 nm = 9 × 96 nm REPEATS\n864 nm = 36 × 24 nm DYNEIN STEPS",size=40,fill=CREAM,bg=PANEL)  # V-12
p.text((3.8,64.8,14.8,77.8),["96 nm REPEAT","radial spoke /","dynein periodicity","","repeat along","shaft →"],size=36,fill=CREAM,bg=PANEL)  # V-13
p.text((36.5,60.2,54.0,63.4),"24 nm DYNEIN STEP (schematic)\nouter dynein arm spacing",size=36,fill=CREAM)  # V-14 fallback text
p.text((38.8,84.3,63.2,94.4),["8192 codons — 910/doublet + 2 central","2,730 bases — per doublet",
       "5,460 bit — per channel","49,140 + 12 = 49,152 bit total",f"Scalar 432 Root · {TRITONE} Tritone · 864 Octave",
       "Vector — Mars to Pallor","Matrix 128 × 64","7 bit frame + 6 bit codon = 13 bit"],
       size=38,fill=CREAM,bg=PANEL,align="l")                                      # V-15
p.text((45.5,17.8,56.5,23.2),"CENTRAL PAIR\n2 singlets ·\n13 protofilaments\neach",size=38,fill=CREAM,align="l")  # V-17
p.text((13.0,94.3,89.0,98.8),ARR+["© 2026 Bleats Publishing Group — ARR"],name="Serif",size=42,fill=GOLD)  # V-19
# FIX PASS: entire right stat box + entire Scale Mapping box, titles restored
p.text((85.0,42.4,97.6,58.2),["8192 ACCOUNT","9 CHANNELS · 9 DOUBLETS","910 CODONS PER DOUBLET",
  "2,730 BASES PER DOUBLET","5,460 BIT PER CHANNEL","+2 CENTRAL · 12 BIT",
  "49,140 + 12 = 49,152 BIT"],size=38,fill=CREAM,bg=PANEL)
p.text((38.5,83.6,63.6,94.3),["SCALE MAPPING","8192 codons — 910/doublet + 2 central",
  "2,730 bases — per doublet","5,460 bit — per channel","49,140 + 12 = 49,152 bit total",
  f"Scalar 432 Root · {TRITONE} Tritone · 864 Octave","Vector — Mars to Pallor",
  "Matrix 128 × 64","7 bit frame + 6 bit codon = 13 bit"],size=37,fill=CREAM,bg=PANEL,align="l")
p.save("PLATE-V-AXONEME-REPAIRED.png")

# ================= PLATE VI =================
p=Plate("SOURCE-VI-PAVORE.webp")
# VI-11 Stradella swap C<->F panel blocks (incl. markers+captions) -> F|C|G
def cropbox(b):
    x0,y0,x1,y1=[int(v) for v in p.box(b)]; return (x0,y0,x1,y1),p.img.crop((x0,y0,x1,y1))
(bc,cc)=cropbox((19.2,83.2,39.6,92.9)); (bf,cf)=cropbox((39.9,83.2,60.3,92.9))
p.img.paste(cf.resize((bc[2]-bc[0],bc[3]-bc[1])),(bc[0],bc[1]))
p.img.paste(cc.resize((bf[2]-bf[0],bf[3]-bf[1])),(bf[0],bf[1]))
p.d=ImageDraw.Draw(p.img)
# V marker over G panel + blank stray C glyph + schematic caption
pass  # V marker drawn after MATRIX patch below
p.blank((79.5,87.5,82.5,90.5))
p.text((37.0,93.5,63.0,94.4),"SCHEMATIC — 2 OF 6 STRADELLA ROWS",size=32,fill=MUT)
# VI-22 seal overlay
sx,sy=p.pt(9.0,7.8); sr=6.0/100*p.W
p.d.ellipse([sx-sr,sy-sr,sx+sr,sy+sr],fill=PANEL,outline=GOLD,width=4)
p.d.ellipse([sx-sr*0.72,sy-sr*0.72,sx+sr*0.72,sy+sr*0.72],outline=PURP,width=3)
p.d.text((sx,sy-sr*0.42),"LEX STELLARRVM",font=F("Sans",26),fill=GOLD,anchor="mm")
p.d.text((sx,sy),"L · F",font=F("SerifBold",54),fill=CREAM,anchor="mm")
p.d.text((sx,sy+sr*0.44),"FAMILIA",font=F("Sans",30),fill=GOLD,anchor="mm")
# VI-17 reed stamps -> plain metal patches
for b in [(80.2,33.6,82.4,34.8),(85.4,36.2,87.2,37.2)]:
    x0,y0,x1,y1=p.box(b); p.d.rounded_rectangle([x0,y0,x1,y1],radius=12,fill=(168,163,168),outline=(110,108,115),width=2)
# text patches
p.text((19.2,92.1,39.6,93.3),"F SUBDOMINANT",size=34,fill=CREAM)
p.text((39.9,92.1,60.3,93.3),"C MAJOR TONIC",size=34,fill=CREAM)
p.text((60.6,92.1,81.0,93.3),"G DOMINANT",size=34,fill=CREAM)
p.text((9.5,93.7,29.5,94.9),"PLATE VI • FOVR • REVISION",size=40,fill=CREAM)       # VI-01
p.vtext((95.0,5.5,97.6,22.6),"DOCTRINA • REVISIO • PAVORE • VI",size=40)           # VI-02
p.text((73.5,93.7,91.5,94.9),"PAVORE • MMXXVI",size=40,fill=CREAM)                 # VI-03
p.text((65.8,77.4,84.8,80.3),"16+1+22+15+18+5 = 77",size=46,fill=CREAM,bg=PANEL)   # VI-04 false-eq
p.text((11.5,77.7,25.5,79.4),"ROOT • THIRD • FIFTH",size=38,fill=CREAM,bg=PANEL)   # VI-05
p.text((67.2,66.6,88.6,69.0),"NUMEROLOGY — A1Z26",size=42,fill=CREAM)              # VI-06
p.text((15.9,25.4,21.6,28.6),"3\nBELLOWS\nFOLDS",size=34,fill=CREAM)               # VI-07
p.text((2.5,20.6,24.0,21.9),"FOLDS 1–4 OF 12 SHOWN",size=34,fill=GOLD)             # VI-08
p.text((39.2,80.2,57.8,83.3),"8192 ACCOUNT — 9 × 910 + 2",size=40,fill=CREAM,bg=PANEL)  # VI-09
p.text((59.8,84.7,68.2,86.5),"MATRIX / TONNETZ",size=34)
p.text((69.5,83.3,73.5,85.9),"V",name="SerifBold",size=56,fill=GOLD)  # VI-11 V marker
p.text((40.2,83.5,48.2,86.1),f"432 Root\n{TRITONE} Tritone",size=34,fill=CREAM)    # VI-12 (now over F panel head)
p.text((26.8,68.0,37.2,74.6),["144 = 12² · 12 folds","11³ = 1331 folded","13th seat = Anchor","Nodes 0 through 12"],
       size=36,fill=CREAM,bg=PANEL,align="l")                                      # VI-13 honest
p.text((26.8,74.6,37.2,81.9),["Tonvs I · II · III","F · A · C","pitch colours ≠","base colours"],
       size=36,fill=CREAM,bg=PANEL,align="l")                                      # VI-14
# VI-15 chord letters recoloured C blue / F gold / A green
x0,y0,x1,y1=p.patch((10.6,68.9,25.4,72.9),fill=PANEL,border=GOLD)
p.d.text(((x0+x1)/2,(y0+y1)/2),"IV = ",font=F("SerifBold",64),fill=CREAM,anchor="rm")
# draw F A C individually right of centre
xx=(x0+x1)/2+10
for ch,col in [("F ",GOLD),("A ",GRN),("C",BASECOL["C"])]:
    p.d.text((xx,(y0+y1)/2),ch,font=F("SerifBold",64),fill=col,anchor="lm")
    xx+=p.d.textlength(ch,font=F("SerifBold",64))
p.blank((48.6,50.8,50.9,52.7),fill=(95,45,140))                                                     # VI-16 second IV
p.text((71.5,30.9,95.5,32.3),"screws (3 of 6 labelled)",size=36,fill=CREAM)  # VI-18
p.text((10.0,95.1,90.0,98.8),ARR+["© 2026 Bleats Publishing Group — ARR"],name="Serif",size=42,fill=GOLD)  # VI-21
# FIX PASS: bellows label row whole-block, peeks, margin tail, seal fit
for _i,_x in enumerate([2.5,8.0,13.5,19.0]):
    p.text((_x,24.2,_x+5.5,29.8),f"{_i+1}\nBELLOWS\nFOLDS",size=32,fill=CREAM)
p.text((26.8,74.6,37.2,82.5),["Tonvs I · II · III","F · A · C","pitch colours ≠","base colours"],
       size=36,fill=CREAM,bg=PANEL,align="l")
p.blank((94.9,22.6,97.7,24.8))
p.blank((27.8,26.1,32.4,29.8),pad=0)  # original bellows-4 label peek
p.d.ellipse([sx-sr,sy-sr,sx+sr,sy+sr],fill=PANEL,outline=GOLD,width=4)
p.d.ellipse([sx-sr*0.72,sy-sr*0.72,sx+sr*0.72,sy+sr*0.72],outline=PURP,width=3)
p.d.text((sx,sy-sr*0.42),"LEX STELLARRVM",font=F("Sans",22),fill=GOLD,anchor="mm")
p.d.text((sx,sy),"L · F",font=F("SerifBold",54),fill=CREAM,anchor="mm")
p.d.text((sx,sy+sr*0.44),"FAMILIA",font=F("Sans",26),fill=GOLD,anchor="mm")
_x0,_y0,_x1,_y1=p.box((48.4,50.6,51.1,52.9))
p.d.ellipse([_x0,_y0,_x1,_y1],fill=(95,45,140))
p.save("PLATE-VI-PAVORE-REPAIRED.png")
print("done")
