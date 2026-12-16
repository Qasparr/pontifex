#!/usr/bin/env python3
# 93 — LAVEY PAYLOADS, marked addition builder.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# XV day of December, Dies Martis, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism: Method of Science, Aim of Religion.
# Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights
# Reserved, Without Prejudice. Right of claim hereby reserved and coined under
# the authority of the Living Man.
# MECHANISM: recomputes payload Tabvla ordinal seats, refuses shipment on
# mismatch; draws Plates IV-VI with PIL; extends audit.json with payloads
# seat; re-renders Teacher PDF entire, Plates I-VI appended, resolving
# footers, new_x=LMARGIN (fpdf2 pen law).
# DOCTRINE: payloads itemized fragment + paraphrase + verdict, excerpt scale,
# object examined, commentary dominant; Rules 1967 / Sins 1987 boundary held;
# flanks never rounded; summary in groups is not seating.
# WELLS: Church of Satan canonical lists, Barton/Gilmore dating, Lewis,
# Gallagher, contents listings; prior audit Sections I-XII untouched.
# INQUIRIES: Who founder order 21:30 EST. What LaVey payloads entire.
# Where companion-shadows-lavey-audits. When 2026-12-15. Why summary was
# not seating. How three payload courts, marked addition XIII-XVII.
import json, os, textwrap
from PIL import Image, ImageDraw, ImageFont
from fpdf import FPDF, XPos, YPos
HERE=os.path.dirname(os.path.abspath(__file__)); PLATES=os.path.join(HERE,"plates")
def weigh(w): return sum(ord(c)-64 for c in w.upper() if "A"<=c<="Z")
TABVLA={"PAYLOADS":93,"PAYLOAD":74,"RAGING":56,"WATER":67,"SATANIC":67,
"GARDNER":67,"INFERNAL":79,"SELFDECEIT":88,"CONSENT":90,"PRIDE":52,
"NAMES":52,"EARTH":52,"RULES":75,"SINS":61,"EGO":27,"BELIAL":41,
"FIRE":38,"DEATH":38,"BOUNDARY":100,"COMPANION":100,"LAVEY":65,
"VENGEANCE":76,"INDULGENCE":94,"LEVIATHAN":92,"LUCIFER":74,"SATAN":55}
for w,e in TABVLA.items():
    g=weigh(w); assert g==e,f"TABVLA PARTS {w} {g}!={e}"
audit=json.load(open(os.path.join(HERE,"audit.json")))
audit["payloads_marked_addition"]={
"founder_order":"Still no payloads from the Satanic Bible of LaVay's Sect? (2026-12-15 21:30 EST)",
"gate":"excerpt/citation scale, object examined, proportionate, commentary dominant; lift licensed full text",
"statements_1969":"9 itemized DESCRIBED5 PARTED4; front matter to whole volume, not Book of Lucifer",
"rules_1967":"11 itemized; membership-issued, NOT in 1969 book; consent governs entry, violation licenses retaliation",
"sins_1987":"9 itemized; Cloven Hoof, NOT in 1969 book; stupidity cardinal",
"offices":"16 courted HOLDS3 PARTS10 FAILS1 DESCRIBED2; strongest bounded: consent, indulgence-not-compulsion, symbolic sacrifice, children protected",
"tabvla_payloads":TABVLA,
"vestigator":f"{len(TABVLA)}/{len(TABVLA)} payload seats recompute exact; PAYLOADS 93"}
json.dump(audit,open(os.path.join(HERE,"audit.json"),"w"),indent=2)
BG,INK,GOLD,GREEN,RED,MUTED=(247,243,234),(28,24,38),(176,132,32),(38,110,62),(150,42,42),(96,90,104)
SERIF="/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"; SERIF_B="/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
def font(s,b=False): return ImageFont.truetype(SERIF_B if b else SERIF,s)
def plate(fname,title,rows,footer):
    img=Image.new("RGB",(1400,1750),BG); d=ImageDraw.Draw(img)
    d.rectangle([28,28,1372,1722],outline=GOLD,width=4); y=70
    for line in textwrap.wrap(title,34):
        d.text((700,y),line,font=font(54,True),fill=INK,anchor="ma"); y+=66
    y+=26
    for label,color,head,sub in rows:
        d.text((80,y),label,font=font(36,True),fill=color); hy=y
        for line in textwrap.wrap(head,34):
            d.text((380,hy),line,font=font(40,True),fill=INK); hy+=50
        for line in textwrap.wrap(sub,50):
            d.text((380,hy),line,font=font(32),fill=MUTED); hy+=42
        y=hy+34
    d.text((700,1635),footer,font=font(30,True),fill=INK,anchor="ma")
    d.text((700,1680),"93 — Live, Love, and let Love, Live. $axoneme",font=font(28),fill=MUTED,anchor="ma")
    img.save(os.path.join(PLATES,fname)); print(fname,"drawn")
plate("PLATE-IV-NINE-STATEMENTS.png","PLATE IV — NINE STATEMENTS, 1969",[
 ("1-3",GREEN,"Indulgence, existence, wisdom","Pleasure over abstinence, vital life over pipe dreams, undefiled wisdom over self-deceit. DESCRIBED, bounded in volume."),
 ("4-6",GOLD,"Desert, vengeance, responsibility","Kindness earned, cheek unturned, responsible answered. DESCRIBED, PARTED at criterion and proportionality."),
 ("7-9",RED,"Animal, sins, best friend","Man another animal, sins as gratification, Satan Church benefactor. PARTED: superlatives unmeasured."),
 ("SEAT",INK,"Front matter entire","Before all four books, table of values. Rand paraphrase PARTED, borrowing NOT-SEATED. PAYLOADS 93."),
],"Creed in aphorism form — seated as such")
plate("PLATE-V-RULES-SINS.png","PLATE V — RULES 1967, SINS 1987",[
 ("RULES",INK,"Boundary, then retaliation","Consent governs entry: invitation, lair, signal, property. Violation licenses cruelty, destroy. PARTS at scale."),
 ("PROTECT",GREEN,"Children categorical","Do not harm little children, no exception. Animals conditional: attacked or food. Sacrifice caricature FAILS."),
 ("SINS",GOLD,"Stupidity cardinal","Pretentiousness, solipsism, self-deceit, herd, perspective, orthodoxies, pride, aesthetics. Avoidable faults."),
 ("BOUNDARY",RED,"Neither list in the book","Rules membership 1967, Sins Cloven Hoof 1987. Bundling into 1969 Bible is the popular error, refused."),
],"Dating held with proof — tiers true")
plate("PLATE-VI-OFFICES-TABVLA.png","PLATE VI — OFFICES AND TABVLA",[
 ("HOLDS",GREEN,"Bounded payloads strongest","Sex by consent, indulgence not compulsion, decompression chamber as psychodrama. Permission + boundary together."),
 ("PARTS",GOLD,"Fire Redbeard, Air LaVey","Beatitudes inverted, talionis, ego-god, vampire, legacy death. Earth psychodrama, literal seam open."),
 ("FAILS",RED,"Enochian accuracy","English Satanized, Enochian carries God-names. Borrowed authority. Sacrifice symbolic, literal condemned."),
 ("93/56",INK,"PAYLOADS 93, RAGING 56","PAYLOAD 74 jury register. CONSENT 90 flank of 91. INFERNAL 79. SELFDECEIT 88. Flanks unrounded."),
],"Numbers witness — texts carry evidence")

plate("PLATE-VII-WELLS-INQUIRIES.png","PLATE VII — WELLS AND INQUIRIES",[
 ("WELLS",INK,"Drawn entire","Text 1969, Church canonical lists, Redbeard 1896, Dee-Crowley, Rand-Nietzsche, Dyrendal-Lewis-Petersen, Gallagher."),
 ("WHO/WHAT",GREEN,"LaVey, four books","Born Levey 1930, Church 1966. Creed nine, diatribe, essays twelve, ritual theory, invocations + Keys nineteen."),
 ("WHEN",GOLD,"1967, 1969, 1987","Rules membership, book Avon December 1969, Sins Cloven Hoof. San Francisco founding, pontifex public."),
 ("WHY/HOW",RED,"Circuit gap, then payloads","Summary refused as seating. Itemized excerpt scale, courts, recompute-or-refuse, push, read back live."),
],"Full scale of inquiries — answered entire")
plate("PLATE-VIII-TEXT-ENTIRE.png","PLATE VIII — INSET OVER TEXT ENTIRE",[
 ("FIRE/AIR",RED,"Diatribe, Enlightenment","Anti-Commandments, Beatitudes inverted, talionis. Twelve essays seated each: consent + indulgence HOLDS."),
 ("EARTH",GOLD,"Belial, five sections","Magic theory, three ritual types, decompression chamber HOLDS as psychodrama, ingredients, thirteen steps."),
 ("WATER",INK,"Leviathan, six sections","Invocations, Infernal Names seventy-seven, lust destruction compassion, Enochian Keys FAILS as translation."),
 ("GATE",GREEN,"Coverage entire, excerpt scale","Whole-text reproduction not carried, private or public. Lift licensed text. PAYLOADS 93, RAGING 56."),
],"Section by section — nothing skipped")
md=open(os.path.join(HERE,"COMPANION-SHADOWS-LAVEY-AUDITS-MAGVS.md")).read()
class PDF(FPDF):
    def footer(self):
        self.set_y(-15); self.set_font("DejaVu","",8)
        self.cell(0,10,f"— {self.page_no()} of {{nb}} — | All Rights Reserved, Without Prejudice | Flagpole of Claim and Coinage reserved",align="C")
pdf=PDF(); pdf.set_auto_page_break(True,20)
pdf.add_font("DejaVu","",SERIF); pdf.add_font("DejaVu","B",SERIF_B); pdf.add_font("DejaVu","I",SERIF)
pdf.add_page(); logo=os.path.expanduser("~/workspace/templates/doctrine-logo.png")
if os.path.exists(logo): pdf.image(logo,x=85,w=40); pdf.ln(42)
for line in md.splitlines():
    line=line.strip()
    if not line: pdf.ln(3); continue
    if line.startswith("# "):
        pdf.set_font("DejaVu","B",16); pdf.multi_cell(0,9,line[2:],new_x=XPos.LMARGIN,new_y=YPos.NEXT,align="C")
    elif line.startswith("## "):
        pdf.ln(4); pdf.set_font("DejaVu","B",13); pdf.multi_cell(0,8,line[3:],new_x=XPos.LMARGIN,new_y=YPos.NEXT)
    elif line.startswith("*") and line.endswith("*"):
        pdf.set_font("DejaVu","I",11); pdf.multi_cell(0,6.5,line.strip("*"),new_x=XPos.LMARGIN,new_y=YPos.NEXT,align="C")
    else:
        pdf.set_font("DejaVu","",10.5); pdf.multi_cell(0,6,line,new_x=XPos.LMARGIN,new_y=YPos.NEXT)
for p in ["PLATE-I-COMPANION-SHELF.png","PLATE-II-SHADOWS-LAVEY.png","PLATE-III-TABVLA.png",
"PLATE-IV-NINE-STATEMENTS.png","PLATE-V-RULES-SINS.png","PLATE-VI-OFFICES-TABVLA.png",
"PLATE-VII-WELLS-INQUIRIES.png","PLATE-VIII-TEXT-ENTIRE.png"]:
    pdf.add_page(); pdf.image(os.path.join(PLATES,p),x=15,w=180)
out=os.path.join(HERE,"COMPANION-SHADOWS-LAVEY-AUDITS-MAGVS.pdf"); pdf.output(out); print(out,pdf.page_no(),"pages")
# Colophon: ARR/WP. Method of Science. Aim of Religion.
# 93 — Live, Love, and let Love, Live.
