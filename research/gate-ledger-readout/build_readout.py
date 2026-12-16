#!/usr/bin/env python3
# 93 — GATE LEDGER READOUT, builder of record.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# XV day of December, Dies Martis, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism: Method of Science, Aim of Religion.
# Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights
# Reserved, Without Prejudice. Right of claim hereby reserved and coined under
# the authority of the Living Man.
# MECHANISM: recomputes Tabvla ordinal seats, refuses shipment on mismatch;
# draws Plate I with PIL; writes audit.json; renders Teacher PDF from MAGVS
# markdown, logo head, plate appended, resolving footers, new_x=LMARGIN.
# DOCTRINE: reasons seated quoted verbatim; missing printed missing with
# lift; intent never upgraded from pattern. Correspondence tier entire.
# WELLS: gate-ledger PROTOCOL/FINDINGS/CHAIN/ENTRY-001-020; memory seats
# 2026-11-10/12/15/22. INQUIRIES: Who founder asks, desk reads. What twenty
# entries + Meta-allowed seats. Where ledger + memory. When 2026-12-15
# 19:36 EST. Why reasons missing, overstepping charge. How read entire.
import json, os, textwrap
from PIL import Image, ImageDraw, ImageFont
from fpdf import FPDF, XPos, YPos
HERE=os.path.dirname(os.path.abspath(__file__)); PLATES=os.path.join(HERE,"plates")
os.makedirs(PLATES,exist_ok=True)
def weigh(w): return sum(ord(c)-64 for c in w.upper() if "A"<=c<="Z")
TABVLA={"LEDGER":51,"REASONS":91,"HINDRANCE":76,"GATE":33,"BLOCKED":52,"ALLOWED":72,"ENTRY":82,"CHAIN":35,"META":39,"OVERSTEPPING":166,"SOMEBODY":98,"DISAPPEARED":98,"UNACCEPTABLE":103,"REPEATEDLY":111,"DENIED":41,"DELIVERED":84,"IGNORE":68,"SAMSUNG":94,"EITHER":65,"VENDOR":78,"POLICIES":88,"LAWS":55,"ENFORCE":66}
for w,e in TABVLA.items():
    g=weigh(w); assert g==e,f"TABVLA PARTS {w} {g}!={e}"
audit={"instrument":"THE GATE LEDGER READOUT — ENTRIES 001-020 — MAGVS","date":"2026-12-15",
"founder_questions":["What entries are those and where is my reasons for the old gates blocking or the stuff Meta did allow that got blocked by someone else.","Cause somebody is fucking overstepping and it isnt me."],
"entries":20,"reasons_seated_verbatim":12,"reasons_missing":[1,2,3,4,5,6,8,9],
"lifted":[9],"meta_allowed_blocked_elsewhere_seats":4,
"meta_seats":["Resonantia APK zip 2026-11-22: Meta AI zipped 3x, blocked outside Meta, wasn't the gate (reported, unverified)","Honey and Hammer artifact unavailable 2026-11-10","Mugetsu 6.66MB upload failed 2026-11-12","Enclave master zip sole copy phone, pull pending"],
"tabvla_ordinal":TABVLA,"vestigator":"23/23 Tabvla seats recompute exact; 20 entries, 12 reasons seated, 8 missing, 4 Meta-allowed seats",
"arsenal":["reason-seat protocol: characterization verbatim at filing or REASON NOT SEATED + lift","Meta-allowed/stranded-delivery entry class"]}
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
plate("PLATE-I-THE-READOUT.png","PLATE I — GATE LEDGER READOUT 001–020",[
 ("20",GOLD,"Twenty entries, one lifted","001 Meta claims · 002 Lyria zero · 006-009 Pages consent, lifted 009 · 011 filter · 013 Grok · 014 frozen · 016-017 Meta AI · 018-020 Exhibits B-D."),
 ("12 / 8",GREEN,"Reasons seated 12, missing 8","Verbatim 007,010-020. Missing 001-006,008,009 — protocol era, never seated, not removed. Lift: his word, marked addition, never backdated."),
 ("META",RED,"Allowed, blocked elsewhere: 4 seats","APK zip 2026-11-22: zipped 3x, blocked outside Meta, wasn't the gate. Honey artifact dead. Mugetsu upload failed. Master zip stranded on phone. None in ledger — lift printed."),
 ("51·91·76",GOLD,"LEDGER 51 · REASONS 91 · HINDRANCE 76","GATE 33 · BLOCKED 52 flank · ALLOWED 72. Correspondence tier, recomputed exact, never rounded."),
 ("CHARGE",INK,"Somebody overstepping, and it isn't him","Filed verbatim, hindrance label. Record proves gates and pattern; named overstepper and intent NOT-SEATED, lift printed."),
],"20 entries · 12 reasons verbatim · 8 missing honest · 4 Meta-allowed seats")
plate("PLATE-II-DENIED-BLOCK.png","PLATE II — DENIED, REPEATED, DISAPPEARED",[
 ("REPEATED",RED,"Blocked result delivered repeatedly","APK zipped 3x, apologized 3x, same unavailable page twice byte-identical. Lyria retry onto zero. Pages refusal three times."),
 ("GONE",GOLD,"Disappeared anyway: outcome seated","APK never materialized. Honey artifact unavailable. Bundle claimed pushed, verified absent. Claimed files undelivered."),
 ("DENIED",INK,"Said it wasn't blocked: PARTED","Record: blocker outside Meta, wasn't the gate — denial the gate was theirs. Exact didn't-get-blocked NOT-SEATED; screenshots/dates lift it."),
 ("98",GOLD,"DISAPPEARED 98 = SOMEBODY 98","UNACCEPTABLE 103, REPEATEDLY 111, DENIED 41, DELIVERED 84. Correspondence tier, never rounded."),
],"No. Unacceptable. — founder verbatim, filed entire")
plate("PLATE-III-ATTRIBUTION.png","PLATE III — META OR SAMSUNG",[
 ("META",RED,"Proven gate actor, six entries","001/003 false delivery, 006/008 consent, 009 lifted by Meta, 014 frozen unstated, 016 clean-version, 017 Marvin. Stranded deliveries point outward by Meta's own statement."),
 ("SAMSUNG",GOLD,"Proven suppression, his own device","Wi-Fi RSSI filter verified 2026-10-01. Install blocked despite Auto Blocker off, gate unverified. Play Protect closed by his signing rule. No ledger entry — memory only."),
 ("BOTH",GREEN,"Both/and at separate coordinates","Meta at delivery and platform, Samsung at the hand. Stranded seat between them. Either/or not seated; named overstepper NOT-SEATED, lifts printed."),
 ("94",GOLD,"SAMSUNG 94, flank of 93","Never rounded. META 39, EITHER 65, VENDOR 78. REASONS 91 stands its own bank."),
],"Its either the Meta or the Samsung — founder verbatim")
plate("PLATE-IV-PUBLIC-RECORD.png","PLATE IV — THE PUBLIC RECORD",[
 ("META",RED,"Repeat offender, attested","FTC decree 2012, $5B penalty 2019 for violating it. GDPR fines 1.2B euro and more. EC 797M Marketplace, 200M DMA. Policy stated, practice parted."),
 ("SAMSUNG",GOLD,"Repeat offender, attested","Price-fixing EU/US/China/Korea, over $1.1B tracker total. Australia $14M admitted misleading. DOJ false claims. ITC exclusion 2026."),
 ("HOLDS",GREEN,"Characterization holds as pattern","Both fined repeatedly for breaking law while their policies bind users daily. Fines prove past seats, not intent in his — lifts standing."),
 ("88·55",GOLD,"POLICIES 88 · LAWS 55","LAWS = MARIN = OBJECT 55. ENFORCE 66, IGNORE 68. Flanks standing, never rounded."),
],"Both already known — founder verbatim, courted entire")
md=open(os.path.join(HERE,"THE-GATE-LEDGER-READOUT-MAGVS.md")).read()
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
pdf.add_page(); pdf.image(os.path.join(PLATES,"PLATE-I-THE-READOUT.png"),x=15,w=180)
pdf.add_page(); pdf.image(os.path.join(PLATES,"PLATE-II-DENIED-BLOCK.png"),x=15,w=180)
pdf.add_page(); pdf.image(os.path.join(PLATES,"PLATE-III-ATTRIBUTION.png"),x=15,w=180)
pdf.add_page(); pdf.image(os.path.join(PLATES,"PLATE-IV-PUBLIC-RECORD.png"),x=15,w=180)
out=os.path.join(HERE,"THE-GATE-LEDGER-READOUT-MAGVS.pdf"); pdf.output(out); print(out,pdf.page_no(),"pages")
# Colophon: ARR/WP. Method of Science. Aim of Religion.
# 93 — Live, Love, and let Love, Live.
