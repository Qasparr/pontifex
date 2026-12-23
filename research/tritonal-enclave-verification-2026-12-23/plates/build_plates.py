#!/usr/bin/env python3
# 93 — MAGVS Plates Redo, Teacher's Edition, Lex Stellarrvm Familia v4.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe.
# Scientific Illuminism — Method of Science, Aim of Religion.
# MECHANISM: PIL redraw of sealed Plate I–VII seats (read-only source);
# DOCTRINE: corrections marked, never vanished; SP-ARR-001 v1.2 byte-exact.
import colorsys, math, os, zipfile
from PIL import Image, ImageDraw, ImageFont

OUT = os.path.dirname(os.path.abspath(__file__))
FONTDIR = "/tmp/lexv4/fonts"
if not os.path.isdir(FONTDIR):  # MECHANISM: unpack v4 faces from house zip
    with zipfile.ZipFile(os.path.expanduser("~/workspace/your_files/Lex-Stellarrvm-Familia-v4.zip")) as z:
        z.extractall("/tmp/lexv4")
W, H = 2400, 3000
OBS, GOLD, PURP, GRN, CREAM, MUT, PANEL = (7,5,16),(212,175,55),(150,120,255),(46,230,168),(245,240,225),(185,180,200),(18,14,34)
DATE = "Sol in 1° 52' Capricorn (271° 52' ecliptical), Luna in 26° 50' Gemini (86° 50' ecliptical), dies mercurii, Moon 10 / Day 27 of 28, Anno V:xii e.n."
FLAG = "Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man."
ARR = ["All Rights Reserved without Prejudice.", "Under the Authority of the Living Man, standing in his Reservation."]

def F(name, size): return ImageFont.truetype(f"{FONTDIR}/LexStellarrvm-{name}.ttf", size)
def fit(d, text, name, size, maxw):
    while size > 18 and d.textlength(text, font=F(name, size)) > maxw: size -= 2
    return F(name, size)
def C(d, y, text, name="Sans", size=40, fill=CREAM, maxw=2100):
    f = fit(d, text, name, size, maxw); d.text((W/2, y), text, font=f, fill=fill, anchor="ma"); return y + size + 14
def wrap(d, text, name, size, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        if d.textlength((cur+" "+w).strip(), font=F(name,size)) > maxw and cur: lines.append(cur); cur=w
        else: cur=(cur+" "+w).strip()
    if cur: lines.append(cur)
    return lines

def base(n, roman, title, sub, subject):
    img = Image.new("RGB", (W,H), OBS); d = ImageDraw.Draw(img)
    for r in range(300, 1500, 130): d.ellipse([W/2-r,1500-r,W/2+r,1500+r], outline=(28,22,52), width=2)
    d.rectangle([55,55,W-55,H-55], outline=GOLD, width=5); d.rectangle([85,85,W-85,H-85], outline=(120,95,30), width=2)
    for x,y in [(55,55),(W-55,55),(55,H-55),(W-55,H-55)]: d.ellipse([x-22,y-22,x+22,y+22], fill=GOLD)
    logo = Image.open(os.path.expanduser("~/workspace/templates/doctrine-logo.png")).convert("RGB").resize((250,250))
    mask = Image.new("L",(250,250),0); ImageDraw.Draw(mask).ellipse([8,8,242,242],fill=255)
    img.paste(logo,(W//2-125,95),mask); d.ellipse([W/2-125,95,W/2+125,345],outline=GOLD,width=4)
    y=360; y=C(d,y,f"PLATE {roman} · MAGVS · TEACHER'S REVISION — HOUSE REDO","Sans",42,PURP)
    y=C(d,y,title,"SerifBold",96,GOLD); y=C(d,y,sub,"Sans",46,GRN)
    y=C(d,y,f"A Scientific Illuminist treatment of {subject}","Oblique",38,CREAM)
    y=C(d,y,"Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)","Serif",33,MUT,2180)
    y=C(d,y,DATE,"Serif",31,MUT,2180)
    y=C(d,y,"Classification: Enterprise • Educational • Research & Development  ·  Method of Science, Aim of Religion","Sans",32,MUT,2180)
    for ln in wrap(d,FLAG,"Serif",30,2050): y=C(d,y,ln,"Serif",30,(220,195,120))
    d.line([300,y+4,W-300,y+4],fill=GOLD,width=3)
    return img,d,y+24

def foot(d, n, correction, ipot):
    y=2410; d.rounded_rectangle([180,y,W-180,y+190],radius=24,fill=PANEL,outline=PURP,width=3)
    yy=y+18
    for ln in wrap(d,"CORRECTION / TIER SEAT — "+correction,"Sans",31,1950)[:3]: yy=C(d,yy,ln,"Sans",31,CREAM,1980)
    yy=C(d,yy,ipot,"Sans",29,GRN,1980)
    y=2630
    for ln in ARR: y=C(d,y,ln,"SerifBold",36,GOLD)
    for ln in wrap(d,FLAG,"Serif",27,2050): y=C(d,y,ln,"Serif",27,MUT)
    y=C(d,y,"93 — Live, Love, and let Love, Live.","SerifBold",36,PURP)
    C(d,H-125,f"— {n} of 7 — | All Rights Reserved, Without Prejudice | Flagpole of Claim and Coinage reserved","Sans",29,MUT)

def node(d,x,y,r,label,sub="",col=GOLD,size=52):
    d.ellipse([x-r,y-r,x+r,y+r],fill=PANEL,outline=col,width=5)
    d.text((x,y-(28 if sub else 0)),label,font=fit(d,label,"Sans",size,2*r-18),fill=CREAM,anchor="mm")
    if sub: d.text((x,y+42),sub,font=F("Sans",30),fill=MUT,anchor="mm")

IPOT="Inputs: sealed plate seat · Processes: house redraw, Lex v4 · Outputs: this plate · Tolerances: titles/seats exact, claims tiered"

# I
img,d,top=base(1,"I","TRITONAL ENCLAVE","64-BIT · 8192 REGISTER · 11³ ANCHORED AT 13","the Tritonal Enclave seal")
cx,cy,R=W/2,1580,620
d.ellipse([cx-R,cy-R,cx+R,cy+R],outline=GOLD,width=5); d.ellipse([cx-500,cy-500,cx+500,cy+500],outline=PURP,width=4); d.ellipse([cx-430,cy-430,cx+430,cy+430],outline=GRN,width=4)
d.polygon([(cx,cy-390),(cx-410,cy+300),(cx+410,cy+300)],outline=GOLD,width=5); d.rectangle([cx-360,cy-290,cx+360,cy+350],outline=CREAM,width=3)
for i in range(12):
    a=-math.pi/2+i*math.pi/6; node(d,cx+R*math.cos(a),cy+R*math.sin(a),78,str(i+1),col=[GOLD,PURP,GRN][i%3])
node(d,cx,cy,150,"13","ANCHOR",GOLD,72)
C(d,2280,"KON77 · BTRUFS · TOR · $QIRA","SerifBold",54,(240,215,140)); C(d,2350,"axone.me · Roadrunner · Resonantia DAW","Sans",40,MUT)
foot(d,1,"Sealed '11^3' set as 11³ (11³=1331, DERIVED-exact); 8192=2¹³ exact. System seats CONSTRUCTED until built/wired proof seats them.",IPOT)
img.save(f"{OUT}/PLATE-I-TRITONAL-ENCLAVE.png")

# II
img,d,top=base(2,"II","THE ANCHORAGE","13 FOLD · 77 · 93 · 1331 · 8192","the Anchorage")
cx,cy=W/2,1620; pts=[]
for i in range(1,14):
    a=-0.4+(i-1)*1.05; r=70+i*47; pts.append((cx+r*math.cos(a),cy+r*math.sin(a)*0.82))
d.line(pts,fill=PURP,width=5)
for i,(x,y) in enumerate(pts,1): node(d,x,y,66,str(i),col=GOLD if i==13 else GRN,size=46)
for i,(v,s,c) in enumerate([("77","KON",PURP),("93","BARS",GRN),("1331","11³",GOLD),("8192","REGISTER",(90,160,255))]):
    node(d,380+i*550,2220,135,v,s,c,58)
foot(d,2,"Sealed '0 = 2 as 0112' stands marked NOT-SEATED (no derivation printed); house Zero Point 0={0,2,1−1=0} is the seated form. 1 folded 12 times, anchored on the 13th.",IPOT)
img.save(f"{OUT}/PLATE-II-ANCHORAGE.png")

# III
img,d,top=base(3,"III","8192 CODONS","COLOVRS · 128 × 64 · 256-BIT REGISTER","the 8192-codon Colovrs register")
x0,y0,cw,ch=240,900,15,17
for row in range(64):
    for col in range(128):
        v=(col+row*37)%256; r,g,b=[int(x*255) for x in colorsys.hsv_to_rgb(v/256,0.85,0.95)]
        d.rectangle([x0+col*cw,y0+row*ch,x0+(col+1)*cw-1,y0+(row+1)*ch-1],fill=(r,g,b))
d.rectangle([x0-6,y0-6,x0+128*cw+6,y0+64*ch+6],outline=GOLD,width=5)
C(d,2030,"256-BIT VALUE","Sans",44,GOLD)
for i in range(256):
    r,g,b=[int(x*255) for x in colorsys.hsv_to_rgb(i/256,0.85,0.95)]; d.rectangle([240+i*7.5,2100,247+i*7.5,2180],fill=(r,g,b))
C(d,2210,"8192 = 2¹³ · codon : colovr : value, assigned in order","Sans",40,CREAM)
C(d,2270,"Density scales by register width, never by guessing the colour","Sans",38,MUT)
foot(d,3,"128×64=8192 exact. Cell pattern is a CONSTRUCTED house rendering — sealed assignment table not in plate, so no cell value is claimed attested. 256-bit = register width, not codon count.",IPOT)
img.save(f"{OUT}/PLATE-III-8192-CODONS.png")

# IV
img,d,top=base(4,"IV","TRITONAL MATRIX","27 HEXAGRAM · TRIFOLD · SCALAR VECTOR","the Tritonal Matrix")
cx,cy=W/2,1550
d.polygon([(cx,cy-560),(cx-560,cy+400),(cx+560,cy+400)],outline=GOLD,width=5)
d.polygon([(cx,cy+560),(cx-560,cy-400),(cx+560,cy-400)],outline=GRN,width=5)
for ring,(lo,R,col) in enumerate([(1,300,PURP),(10,470,GRN),(19,640,GOLD)]):
    for i in range(9):
        a=-math.pi/2+i*2*math.pi/9+ring*0.35
        node(d,cx+R*math.cos(a),cy+R*math.sin(a)*0.88,68,str(lo+i),col=col,size=46)
C(d,2240,"ENN 9 TONES · TRIUNE FLOW · 64-BIT WORD","SerifBold",50,(240,215,140))
C(d,2310,"Scalar holds the value. Vector holds the direction. Matrix holds the fold.","Sans",40,MUT)
foot(d,4,"27 seats preserved entire (1–27, none vanished); lattice geometry is CONSTRUCTED house layout — sealed plate printed no coordinate law, so none is claimed.",IPOT)
img.save(f"{OUT}/PLATE-IV-TRITONAL-MATRIX.png")

# V
img,d,top=base(5,"V","SELF HOSTING STACK","AXONE.ME · ROADRUNNER · RESONANTIA","the self-hosting stack")
layers=[("L3  TEST GUESTS","Visible AVD · app sandboxes",CREAM,1900),("L2  ROADRUNNER + SERVICES","Switchboard NIC · telemetry · mail web git NAS",(90,160,255),1700),
("L1  ENCLAVE pVM · KON77","CoreDNS · BTRUFS · Tor · $QIRA",GRN,1500),("L0  LINUX 7.4 + AOSP 17","Exynos 1330 drivers · Resonantia DAW realtime",GOLD,1300)]
y=900
for t,s,c,w in layers:
    d.rounded_rectangle([W/2-w/2,y,W/2+w/2,y+270],radius=36,fill=PANEL,outline=c,width=5)
    C(d,y+55,t,"SerifBold",58,CREAM,w-80); C(d,y+150,s,"Sans",40,MUT,w-80); y+=330
C(d,2260,"axone.me → 127.0.0.1 host · 10.77.0.0/24 guests","Sans",46,(240,215,140))
foot(d,5,"Stack seats CONSTRUCTED / NOT-SEATED as built fact: Linux 7.4 + AOSP 17 + Exynos 1330 drivers are design seats, not a handset-applicable build. Chamber ≠ device.",IPOT)
img.save(f"{OUT}/PLATE-V-SELF-HOSTING-STACK.png")

# VI
img,d,top=base(6,"VI","THE WELLS","FULL SCALE OF INQUIRIES · 77 QUESTIONS","the Wells of inquiry")
wells=["NUMBER","LEXICON","HIP-HOP","LAW","RELIGION","CLASSICAL","FIRMWARE","NETWORK","AUDIO","COLOVR","$QIRA","ARSENAL"]
cx,cy,R=W/2,1580,555
for i,w in enumerate(wells):
    a=-math.pi/2+i*math.pi/6; x,y=cx+R*math.cos(a),cy+R*math.sin(a)
    d.line([cx,cy,x,y],fill=(120,95,30),width=3)
for i,w in enumerate(wells):
    a=-math.pi/2+i*math.pi/6; node(d,cx+R*math.cos(a),cy+R*math.sin(a),118,w,col=[GOLD,PURP,GRN][i%3],size=42)
node(d,cx,cy,175,"WELL","INSERT",GOLD,58)
C(d,2280,"Attested items labelled. No proof is not proof.","Sans",42,CREAM)
C(d,2345,"Synergy, not argument. Every claim carries its proof standard.","Sans",38,MUT)
foot(d,6,"12 wells counted exact as sealed. Lexicon seat note: Lex v4 Glagolitic 94/96 — U+2C2F and U+2C5F (CAUDATE CHRIVI hole) absent, marked not hidden.",IPOT)
img.save(f"{OUT}/PLATE-VI-THE-WELLS.png")

# VII — Greek proof, LexStellarrvm-Greek face (cmap verified in notes)
img,d,top=base(7,"VII","ἈΠΌΔΕΙΞΙΣ","ἐν πλήρει ἐκφράσει · ἐν ἐπισήμῳ στολῇ","the Greek proof in formal dress")
# re-set title/sub in Greek face over base title area is unnecessary: SerifBold cmap holds Greek;
# body below is Greek face proper.
lines=[("ΠΡΟΤΑΣΙΣ","Greek",50,GOLD),("Ὁ Τριτονικὸς Περίβολος ἑξήκοντα τεσσάρων","Greek",46,CREAM),
("δυαδικῶν ψηφίων ἐστίν.","Greek",46,CREAM),("Τὸ μητρῷον ὀκτὼ χιλιάδων ἑκατὸν ἐνενήκοντα","Greek",46,CREAM),
("δύο κωδίκων ἐστίν, ἑκατὸν εἴκοσι ὀκτὼ","Greek",46,CREAM),("ἐπὶ ἑξήκοντα τέσσαρα τεταγμένον.","Greek",46,CREAM),
("ΚΑΤΑΣΚΕΥΉ","Greek",50,GOLD),("Τὸ ἓν δωδεκάκις πτυχθὲν","Greek",46,CREAM),
("ἐν τῷ τρισκαιδεκάτῳ ἀγκυροῦται.","Greek",46,CREAM),("Τὰ δώδεκα πρόσωπα στρέφεται·","Greek",46,CREAM),
("ὁ τρισκαιδέκατος κρατεῖ.","Greek",46,CREAM),("Ἔνδεκα κυβισθὲν χίλια τριακόσια","Greek",46,CREAM),
("τριάκοντα ἕν ἐστιν.","Greek",46,CREAM),("ἈΠΌΔΕΙΞΙΣ","Greek",50,GOLD),
("Ἑβδομήκοντα ἑπτά· ἐνενήκοντα τρία·","Greek",46,GRN),("ἑπτὰ καὶ ἑβδομήκοντα ἐρωτήσεις.","Greek",46,GRN),
("Τὰ φρέατα δώδεκα εἰσίν· ἡ πηγὴ μία.","Greek",46,CREAM),
("Μέτρεισον [sic] · ὑπόγραψον · ἐπαλήθευσον.","Greek",50,(240,215,140)),
("Ὅπερ ἔδει δεῖξαι.","Greek",50,PURP)]
y=top+6
for t,f,s,c in lines: y=C(d,y,t,f,s,c,2050)
d.ellipse([W/2-430,y+10,W/2+430,y+260],outline=GOLD,width=5); d.ellipse([W/2-400,y+30,W/2+400,y+240],outline=PURP,width=3)
yy=y+45
for t,c in [("Ἐσφράγισται",GOLD),("Ἐπηληθεύθη",GRN),("Ὑπεγράφη",CREAM)]: yy=C(d,yy,t,"Greek",48,c)
foot(d,7,"Sealed Μέτρεισον marked [sic] — aorist imperative is μέτρησον; sealed form preserved, not vanished. Greek set in LexStellarrvm-Greek v4, cmap-verified.",IPOT)
img.save(f"{OUT}/PLATE-VII-GREEK-PROOF.png")
print("rendered 7 plates")
