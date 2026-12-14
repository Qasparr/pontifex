#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Method of Science, Aim of Religion."
# BUILD_PLATES.PY — THE AFRICA CLAIM VS THE RECORD, Plates I-IV.
# House-drawn from the Africa leg record: 8 sources, 284 claims
# tallied in their MAGVS-AUDIT.md files; derivation chain from
# THE-HERCULES-HERACLIUS-SEAT.md. Nothing re-measured, none invented.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================
"""MECHANISM: PIL PNG twins + hand-emitted SVG of record, parchment
ground, serif type, gold rule (mirror-phonetics / psychic-healing
house dress). Glyph seats checked 2026-12-14 with fontTools:
NotoSerif lacks Tifinagh/Arabic/Ethiopic; NotoSansTifinagh,
NotoNaskhArabic (raqm shaping present in PIL) and NotoSansEthiopic
carry them — so true glyphs print, never tofu, transliteration
beside. DOCTRINE: a plate draws the record; partings print."""

import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
PLATES = HERE / "plates"
F = "/usr/share/fonts/truetype/noto/"
INK, GOLD, PAPER, RED = (26,26,46), (184,134,11), (247,242,231), (139,26,26)
GREEN, BLUE, GREY, TAN = (46,110,64), (44,84,140), (110,110,110), (196,164,110)
INKH, GOLDH, PAPERH, REDH = "#1a1a2e", "#b8860b", "#f7f2e7", "#8b1a1a"

# MECHANISM: tally read from each source MAGVS-AUDIT.md tally line.
# DOCTRINE: sums printed as seated — 284, not rounded to 8x36=288;
# Click sums 32, short of 36 in its audit tally line.
SOURCES = [  # name, V, P, D, NS, F
 ("1 Egyptian-Coptic",20,8,1,1,6), ("2 Ge'ez Henok/Kebra",12,13,3,1,7),
 ("3 Tifinagh-Amazigh",19,11,1,0,5), ("4 Yoruba Ifa",19,11,4,1,1),
 ("5 Mande-Dan",15,11,1,3,6), ("6 Hausa-Igbo",26,6,0,2,2),
 ("7 Swahili Tambuka",20,11,2,1,2), ("8 Click-Phonation",18,7,1,3,3)]
VERDICTS = [("VERIFIED",GREEN,"#2e6e40"),("PARTED",GOLD,"#b8860b"),
 ("DESCRIBED",BLUE,"#2c548c"),("NOT-SEATED",GREY,"#6e6e6e"),("FAILS",RED,"#8b1a1a")]

def font(size, style="Regular"):
    return ImageFont.truetype(F+f"NotoSerif-{style}.ttf", size)
def tif(size): return ImageFont.truetype(F+"NotoSansTifinagh-Regular.ttf", size)
def ara(size): return ImageFont.truetype(F+"NotoNaskhArabic-Regular.ttf", size)
def eth(size): return ImageFont.truetype(F+"NotoSansEthiopic-Regular.ttf", size)

def canvas(w,h,title,sub):
    img=Image.new("RGB",(w,h),PAPER); d=ImageDraw.Draw(img)
    d.rectangle([24,24,w-24,h-24],outline=GOLD,width=3)
    d.rectangle([36,36,w-36,h-36],outline=INK,width=1)
    d.text((w//2,78),title,font=font(42,"Bold"),fill=INK,anchor="mm")
    d.text((w//2,126),sub,font=font(24,"Italic"),fill=INK,anchor="mm")
    d.text((w//2,h-58),"Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, "
           "All Rights Reserved, Without Prejudice",font=font(19),fill=INK,anchor="mm")
    d.text((w//2,h-86),"All Rights Reserved without Prejudice.  Under the Authority of the "
           "Living Man, standing in his Reservation.",font=font(17,"Italic"),fill=INK,anchor="mm")
    return img,d

def wrap(d,text,fnt,width):
    words,lines,cur=text.split(),[],""
    for w_ in words:
        t=(cur+" "+w_).strip()
        if d.textlength(t,font=fnt)>width and cur: lines.append(cur); cur=w_
        else: cur=t
    if cur: lines.append(cur)
    return lines

def block(d,x,y,text,fnt,width,fill=INK,lh=30,anchor="la"):
    for ln in wrap(d,text,fnt,width):
        d.text((x,y),ln,font=fnt,fill=fill,anchor=anchor); y+=lh
    return y

def arrow(d,p1,p2,fill=GOLD,width=4):
    d.line([p1,p2],fill=fill,width=width)
    a=math.atan2(p2[1]-p1[1],p2[0]-p1[0])
    for s in (2.65,-2.65):
        d.line([p2,(p2[0]+22*math.cos(a+s),p2[1]+22*math.sin(a+s))],fill=fill,width=width)

# ---------------- PNG plates ----------------
def plate1():
    img,d=canvas(1600,1150,"PLATE I — THE CLAIM VS THE RECORD",
                 "the loose world-claim, weighed at eight African coordinates")
    # left: claim column; right: record column
    d.rectangle([90,180,650,930],outline=RED,width=3)
    d.rectangle([760,180,1510,930],outline=GREEN,width=3)
    d.text((370,225),"THE CLAIM",font=font(34,"Bold"),fill=RED,anchor="mm")
    d.text((1135,225),"THE RECORD",font=font(34,"Bold"),fill=GREEN,anchor="mm")
    claims=["Africa enters history from outside — writing, canon and epic arrive imported.",
            "Oral tradition leaves no architecture to audit.",
            "Scripts die with their empires; nothing indigenous survives entire.",
            "The continent is one seat, one story."]
    y=300
    for c in claims:
        y=block(d,130,y,"•  "+c,font(26),480,lh=36)+34
    d.text((705,555),"=>",font=font(44,"Bold"),fill=GOLD,anchor="mm")
    recs=[("Nile 31E 27N","Pyramid Texts -> Coptic: one tongue, script succession, vowels seated late."),
          ("Ethiopia 39E 12N","Ge'ez Henok entire — a canon lost to the West, preserved in Africa."),
          ("Maghreb/Sahara 5E 28N","Tifinagh: ancient inscription to modern revival, continuity parted at coordinates."),
          ("SW Nigeria 4E 8N","Ifa: 256 Odu, binary architecture in oral canon."),
          ("Mali / Cote d'Ivoire","Sunjata in griot transmission; Dan vowel courses weighed."),
          ("N/SE Nigeria","Hausa Ajami/Boko beside Igbo oral corpus."),
          ("Pate/Lamu 41E 2S","Swahili epic, Ajami -> Latin dress, Indian Ocean relay."),
          ("Kalahari / Dinka","Click and phonation courses — the vowel ledger's highest seats.")]
    y=272
    for seat,note in recs:
        d.text((800,y),seat,font=font(23,"Bold"),fill=INK,anchor="la")
        y=block(d,800,y+30,note,font(21),670,lh=27)+8
    d.text((800,975),"ZERO POINT: the claim holds nowhere entire; it parts at every coordinate —",
           font=font(23,"Bold"),fill=INK,anchor="mm")
    d.text((800,1010),"eight sources, 284 claims, verdicts on Plate III.  Reasoning inline in the text.",
           font=font(22,"Italic"),fill=INK,anchor="mm")
    img.save(PLATES/"PLATE-I-THE-CLAIM-VS-THE-RECORD.png")

def plate2():
    img,d=canvas(1600,1150,"PLATE II — THE DERIVATION CHAINS",
                 "names and scripts travelling, each link attested or marked")
    d.text((800,190),"I.  THE NAME IN THE EPIC",font=font(28,"Bold"),fill=INK,anchor="mm")
    chain=[("HERAKLES","Greek hero; 'glory of Hera'"),("HERACLIUS","emperor r.610-641, theophoric throne name"),
           ("HIRAQL","Arabic dress, h-r-q-l frame"),("HIRQAL / HEREKALI","Swahili: frame kept / CV opened")]
    x=110
    for i,(name,note) in enumerate(chain):
        d.rounded_rectangle([x,240,x+330,390],radius=18,outline=GOLD,width=3)
        d.text((x+165,285),name,font=font(27,"Bold"),fill=INK,anchor="mm")
        block(d,x+165,325,note,font(19),300,lh=24,anchor="ma")
        if i<3: arrow(d,(x+338,315),(x+372,315))
        x+=372
    # true glyphs in their own fonts, transliteration beside — never tofu
    d.text((560,445),"هرقل",font=ara(54),fill=RED,anchor="mm")
    d.text((760,445),"= Hiraql (Arabic abjad 335)",font=font(24),fill=INK,anchor="lm")
    d.text((800,505),"Derivation, not reference: the epic names the emperor; the emperor's name seats the hero.",
           font=font(23,"Italic"),fill=INK,anchor="mm")
    d.text((430,575),"II.  AJAMI SURVIVAL",font=font(28,"Bold"),fill=INK,anchor="mm")
    d.text((1170,575),"III.  GE'EZ PRESERVATION",font=font(28,"Bold"),fill=INK,anchor="mm")
    d.rectangle([90,615,740,925],outline=BLUE,width=3)
    d.rectangle([860,615,1510,925],outline=GREEN,width=3)
    block(d,130,645,"Arabic script seated on African tongues — Hausa Ajami chronicles and poetry; "
          "Swahili Utendi wa Tambuka / Al-Inkishafi in Ajami, then Latin dress. The script travelled; "
          "the tongues stayed their own. Script succession is the claim-seat, partings printed.",
          font(24),570,lh=34)
    d.text((1040,680),"ሀኖክ",font=eth(52),fill=GREEN,anchor="mm")
    d.text((1240,680),"= Henok",font=font(26),fill=INK,anchor="lm")
    block(d,900,735,"1 Enoch entire in Ge'ez, with the Kebra Nagast: a book lost to the West "
          "survived entire in an African tongue. Preservation of the first rank — staked "
          "carefully, verdicts parted where the record parts.",font(24),570,lh=34)
    d.text((800,975),"ⴰⵎⴰⵣⵉⵖ",font=tif(44),fill=GOLD,anchor="mm")
    d.text((800,1025),"Amazigh in Tifinagh — the indigenous script seat of Plate I, drawn in its own glyphs.",
           font=font(21,"Italic"),fill=INK,anchor="mm")
    img.save(PLATES/"PLATE-II-THE-DERIVATION-CHAINS.png")

def plate3():
    img,d=canvas(1600,1150,"PLATE III — THE TALLY",
                 "eight sources, 284 claims, five verdicts — bars as seated")
    x0,x1,y=470,1420,215
    for name,*vals in SOURCES:
        d.text((450,y+16),name,font=font(23,"Bold"),fill=INK,anchor="rm")
        x=x0
        for v,(lab,col,_) in zip(vals,VERDICTS):
            w=(x1-x0)*v/36
            if v: d.rectangle([x,y,x+w,y+34],fill=col)
            if v>=3: d.text((x+w/2,y+17),str(v),font=font(19,"Bold"),fill=PAPER,anchor="mm")
            x+=w
        d.text((x+14,y+17),f"= {sum(vals)}",font=font(21),fill=INK,anchor="lm")
        y+=72
    tot=[sum(s[i+1] for s in SOURCES) for i in range(5)]
    d.text((450,y+16),"AFRICA ENTIRE",font=font(25,"Bold"),fill=RED,anchor="rm")
    x=x0
    for v,(lab,col,_) in zip(tot,VERDICTS):
        w=(x1-x0)*v/284
        d.rectangle([x,y,x+w,y+38],fill=col)
        d.text((x+w/2,y+19),str(v),font=font(20,"Bold"),fill=PAPER,anchor="mm"); x+=w
    d.text((x+14,y+19),"= 284",font=font(22,"Bold"),fill=RED,anchor="lm"); y+=80
    lx=180
    for lab,col,_ in VERDICTS:
        d.rectangle([lx,y,lx+34,y+24],fill=col)
        d.text((lx+44,y+12),lab,font=font(20),fill=INK,anchor="lm"); lx+=270
    block(d,800,y+55,"Totals VERIFIED 149 · PARTED 78 · DESCRIBED 13 · NOT-SEATED 12 · FAILS 32 = 284. "
          "Printed as seated: Click sums 32, short of 36 in its audit tally line — "
          "marked, never rounded up to 288.",font(21),1250,lh=29,anchor="ma")
    img.save(PLATES/"PLATE-III-THE-TALLY.png")

# MECHANISM: simplified house-drawn coastline polygon (lon,lat),
# schematic — seats at approximate coordinates, labelled as such.
COAST=[(-17,15),(-16,21),(-13,27),(-10,31),(-6,35),(0,36),(10,37),(11,34),
 (20,32),(30,31),(32,31),(34,28),(35,24),(37,22),(38,20),(40,15),(43,12),
 (48,11),(51,12),(51,10),(48,5),(42,-2),(40,-10),(39,-18),(36,-22),
 (33,-26),(31,-29),(27,-34),(20,-35),(18,-33),(15,-27),(13,-18),(12,-10),
 (13,-5),(9,0),(9,4),(4,6),(-2,5),(-8,5),(-13,8),(-17,12)]
SEATS=[("1 Egyptian-Coptic (Nile)",31,27),("2 Ge'ez (Ethiopia)",39,12),
 ("3 Tifinagh-Amazigh (Maghreb)",3,29),("4 Yoruba Ifa (SW Nigeria)",4,8),
 ("5 Mande-Dan (Mali/Cote d'Ivoire)",-6,11),("6 Hausa-Igbo (N/SE Nigeria)",8,10),
 ("7 Swahili (Pate/Lamu)",40.9,-2.2),("8a Click (Kalahari)",22,-24),
 ("8b Dinka (phonation)",30,8)]
def proj(lon,lat):  # map box x 330..1270, y 190..1010; lon -20..55, lat 42..-37
    return (330+(lon+20)/75*940, 190+(42-lat)/79*820)

def plate4():
    img,d=canvas(1600,1180,"PLATE IV — THE MAP",
                 "eight source seats on the continent — schematic coast, approximate coordinates")
    pts=[proj(*p) for p in COAST]
    d.polygon(pts,fill=(238,226,196),outline=INK,width=3)
    # derivation arc: Greece -> Constantinople -> Arabia -> coast
    arc=[proj(23,40),proj(29,41),proj(44,26),proj(42,8),proj(40.9,-2.2)]
    for a,b in zip(arc,arc[1:]): arrow(d,a,b,fill=RED,width=4)
    for (lab,(x,y)) in zip(["Herakles","Heraclius","Hiraql","","Hirqal"],arc):
        if lab: d.text((x+14,y-16 if lab!="Herakles" else y+26),lab,font=font(20,"Bold"),fill=RED,anchor="lm")
    # Ajami arc: Arabia across Sahara to Hausa, and down to Swahili coast
    aj=[proj(44,24),proj(30,22),proj(15,18),proj(8,12)]
    for a,b in zip(aj,aj[1:]): arrow(d,a,b,fill=BLUE,width=4)
    d.text((*proj(20,24),),"Ajami arc",font=font(21,"Bold"),fill=BLUE,anchor="mm")
    # seats: numbered pins, labels in margin columns to avoid collisions
    for i,(lab,lon,lat) in enumerate(SEATS):
        x,y=proj(lon,lat)
        d.ellipse([x-17,y-17,x+17,y+17],fill=GOLD,outline=INK,width=2)
        d.text((x,y),lab.split()[0],font=font(17,"Bold"),fill=INK,anchor="mm")
    lx,ly=80,250
    for lab,lon,lat in SEATS:
        d.text((lx,ly),lab,font=font(20),fill=INK,anchor="la"); ly+=38
    block(d,80,ly+16,"Red: Herakles -> Heraclius -> Hiraql -> Hirqal, to the Swahili coast. "
          "Blue: the Ajami arc. Coast house-drawn schematic; seats approximate — the record "
          "is in the audits, the map is its index.",font(19),300,lh=26)
    d.text((1380,520),"ⴰⵎⴰⵣⵉⵖ",font=tif(38),fill=GOLD,anchor="mm")
    d.text((1380,565),"Amazigh",font=font(20,"Italic"),fill=INK,anchor="mm")
    d.text((1380,650),"ሀኖክ",font=eth(42),fill=GREEN,anchor="mm")
    d.text((1380,698),"Henok",font=font(20,"Italic"),fill=INK,anchor="mm")
    img.save(PLATES/"PLATE-IV-THE-MAP.png")

# ---------------- SVG twins (of record) ----------------
def esc(s): return s.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")
def svg_plate(title,sub,body,w=1200,h=860):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
      f'<rect width="{w}" height="{h}" fill="{PAPERH}"/>'
      f'<rect x="18" y="18" width="{w-36}" height="{h-36}" fill="none" stroke="{GOLDH}" stroke-width="2"/>'
      f'<text x="{w//2}" y="60" text-anchor="middle" font-family="serif" font-size="32" font-weight="bold" fill="{INKH}">{esc(title)}</text>'
      f'<text x="{w//2}" y="94" text-anchor="middle" font-family="serif" font-size="18" font-style="italic" fill="{INKH}">{esc(sub)}</text>'
      f'{body}'
      f'<text x="{w//2}" y="{h-44}" text-anchor="middle" font-family="serif" font-size="13" font-style="italic" fill="{INKH}">All Rights Reserved without Prejudice. Under the Authority of the Living Man, standing in his Reservation.</text>'
      f'<text x="{w//2}" y="{h-22}" text-anchor="middle" font-family="serif" font-size="13" fill="{INKH}">Flagpole of Claim and Coinage: Johnathan \'Qasparr\' Monroe, ARR, All Rights Reserved, Without Prejudice</text></svg>\n')
def T(x,y,s,size=18,anchor="middle",fill=INKH,bold=False,italic=False):
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="serif" font-size="{size}" '
            f'fill="{fill}"{" font-weight=\"bold\"" if bold else ""}{" font-style=\"italic\"" if italic else ""}>{esc(s)}</text>')

def svg1():
    b=[f'<rect x="60" y="130" width="420" height="560" fill="none" stroke="{REDH}" stroke-width="2"/>',
       f'<rect x="580" y="130" width="560" height="560" fill="none" stroke="#2e6e40" stroke-width="2"/>',
       T(270,168,"THE CLAIM",24,fill=REDH,bold=True),T(860,168,"THE RECORD",24,fill="#2e6e40",bold=True)]
    y=215
    for c in ["Writing, canon and epic","arrive imported.","Oral tradition leaves no","architecture to audit.",
              "Scripts die with empires;","nothing survives entire.","One continent, one story."]:
        b.append(T(90,y,c,19,anchor="start")); y+=34
    recs=["Nile 31E 27N — Pyramid Texts -> Coptic","Ethiopia 39E 12N — Ge'ez Henok entire",
     "Maghreb 5E 28N — Tifinagh, parted continuity","SW Nigeria 4E 8N — Ifa, 256 Odu",
     "Mali/Cote d'Ivoire — Sunjata, Dan courses","N/SE Nigeria — Hausa Ajami, Igbo oral",
     "Pate/Lamu 41E 2S — Swahili Ajami -> Latin","Kalahari/Dinka — click & phonation courses"]
    y=215
    for r in recs: b.append(T(610,y,r,18,anchor="start")); y+=52
    b.append(T(530,420,"=>",30,fill=GOLDH,bold=True))
    b.append(T(600,740,"ZERO POINT: the claim parts at every coordinate — 8 sources, 284 claims.",17,bold=True))
    return svg_plate("PLATE I — THE CLAIM VS THE RECORD","the loose world-claim, weighed at eight African coordinates","\n".join(b))

def svg2():
    b=[T(600,140,"I. THE NAME IN THE EPIC",20,bold=True)]
    x=50
    for i,name in enumerate(["HERAKLES","HERACLIUS","HIRAQL","HIRQAL / HEREKALI"]):
        b.append(f'<rect x="{x}" y="170" width="250" height="90" rx="14" fill="none" stroke="{GOLDH}" stroke-width="2"/>')
        b.append(T(x+125,222,name,20,bold=True))
        if i<3: b.append(T(x+262,222,"->",22,fill=GOLDH,bold=True))
        x+=285
    b.append(T(600,320,"هرقل = Hiraql (Arabic abjad 335) — derivation, not reference",19,fill=REDH))
    b.append(T(310,390,"II. AJAMI SURVIVAL",20,bold=True)); b.append(T(890,390,"III. GE'EZ PRESERVATION",20,bold=True))
    b.append(f'<rect x="60" y="415" width="500" height="220" fill="none" stroke="#2c548c" stroke-width="2"/>')
    b.append(f'<rect x="640" y="415" width="500" height="220" fill="none" stroke="#2e6e40" stroke-width="2"/>')
    for i,s in enumerate(["Hausa Ajami chronicles & poetry;","Swahili Tambuka/Inkishafi Ajami -> Latin.","Script travelled; tongues stayed their own."]):
        b.append(T(310,475+i*40,s,18))
    for i,s in enumerate(["ሀኖክ = Henok, 1 Enoch entire in Ge'ez,","with the Kebra Nagast — lost to the West,","preserved entire in an African tongue."]):
        b.append(T(890,475+i*40,s,18))
    b.append(T(600,700,"ⴰⵎⴰⵣⵉⵖ — Amazigh in Tifinagh, its own glyphs",20,fill=GOLDH))
    return svg_plate("PLATE II — THE DERIVATION CHAINS","names and scripts travelling, each link attested or marked","\n".join(b))

def svg3():
    b=[]; y=150
    for name,*vals in SOURCES:
        b.append(T(340,y+16,name,17,anchor="end",bold=True)); x=355
        for v,(lab,_,hexcol) in zip(vals,VERDICTS):
            w=620*v/36
            if v: b.append(f'<rect x="{x:.0f}" y="{y}" width="{w:.0f}" height="24" fill="{hexcol}"/>')
            if v>=3: b.append(T(x+w/2,y+17,str(v),14,fill=PAPERH,bold=True))
            x+=w
        b.append(T(x+10,y+17,f"= {sum(vals)}",16,anchor="start")); y+=52
    tot=[sum(s[i+1] for s in SOURCES) for i in range(5)]
    b.append(T(340,y+16,"AFRICA ENTIRE",18,anchor="end",fill=REDH,bold=True)); x=355
    for v,(lab,_,hexcol) in zip(tot,VERDICTS):
        w=620*v/284; b.append(f'<rect x="{x:.0f}" y="{y}" width="{w:.0f}" height="26" fill="{hexcol}"/>')
        b.append(T(x+w/2,y+18,str(v),14,fill=PAPERH,bold=True)); x+=w
    b.append(T(x+10,y+18,"= 284",17,anchor="start",fill=REDH,bold=True)); y+=60
    lx=90
    for lab,_,hexcol in VERDICTS:
        b.append(f'<rect x="{lx}" y="{y}" width="26" height="18" fill="{hexcol}"/>')
        b.append(T(lx+34,y+14,lab,15,anchor="start")); lx+=205
    b.append(T(600,y+55,"149 · 78 · 13 · 12 · 32 = 284 — Click (32) as seated, never rounded to 288.",15,italic=True))
    return svg_plate("PLATE III — THE TALLY","eight sources, 284 claims, five verdicts — bars as seated","\n".join(b))

def svg4():
    def P(lon,lat): return (300+(lon+20)/75*620,120+(42-lat)/79*620)
    pts=" ".join(f"{x:.0f},{y:.0f}" for x,y in (P(*p) for p in COAST))
    b=[f'<polygon points="{pts}" fill="#eee2c4" stroke="{INKH}" stroke-width="2"/>']
    arc=[P(23,40),P(29,41),P(44,26),P(42,8),P(40.9,-2.2)]
    b.append('<polyline points="'+" ".join(f"{x:.0f},{y:.0f}" for x,y in arc)+f'" fill="none" stroke="{REDH}" stroke-width="3"/>')
    aj=[P(44,24),P(30,22),P(15,18),P(8,12)]
    b.append('<polyline points="'+" ".join(f"{x:.0f},{y:.0f}" for x,y in aj)+'" fill="none" stroke="#2c548c" stroke-width="3"/>')
    for lab,(x,y) in zip(["Herakles","Heraclius","Hiraql هرقل","","Hirqal"],arc):
        if lab: b.append(T(x+10,y-8,lab,15,anchor="start",fill=REDH,bold=True))
    b.append(T(*P(20,25),"Ajami arc",16,fill="#2c548c",bold=True))
    for lab,lon,lat in SEATS:
        x,y=P(lon,lat)
        b.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="13" fill="{GOLDH}" stroke="{INKH}"/>')
        b.append(T(x,y+5,lab.split()[0],12,bold=True))
    y=190
    for lab,lon,lat in SEATS: b.append(T(45,y,lab,15,anchor="start")); y+=32
    b.append(T(600,775,"Schematic coast, approximate seats — the map is the index, the audits are the record.",15,italic=True))
    return svg_plate("PLATE IV — THE MAP","eight source seats — derivation and Ajami arcs","\n".join(b),h=880)

def main():
    PLATES.mkdir(exist_ok=True)
    plate1(); plate2(); plate3(); plate4()
    for name,svg in [("PLATE-I-THE-CLAIM-VS-THE-RECORD.svg",svg1()),
                     ("PLATE-II-THE-DERIVATION-CHAINS.svg",svg2()),
                     ("PLATE-III-THE-TALLY.svg",svg3()),
                     ("PLATE-IV-THE-MAP.svg",svg4())]:
        (PLATES/name).write_text(svg,encoding="utf-8"); print("wrote",name)
    print("wrote 4 PNG twins")

# Method of Science. Aim of Religion.
if __name__=="__main__":
    main()
