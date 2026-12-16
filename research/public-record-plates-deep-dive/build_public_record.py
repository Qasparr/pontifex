#!/usr/bin/env python3
# 93 — THE PUBLIC RECORD PLATES, builder of record.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# XV day of December, Dies Martis, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism: Method of Science, Aim of Religion.
# Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights
# Reserved, Without Prejudice. Right of claim hereby reserved and coined under
# the authority of the Living Man.
# MECHANISM: recomputes Tabvla ordinal seats and printed sums, refuses
# shipment on mismatch; draws Plates I-III with PIL; writes audit.json;
# renders Teacher PDF from MAGVS markdown, logo head, plates appended,
# resolving footers, new_x=LMARGIN (fpdf2 pen law).
# DOCTRINE: tier law entire — adjudicated / plea / agency / consent never
# upgraded; entity named exact; sum scope printed; counter-seats standing.
# WELLS: FTC, SEC, EC, Ireland DPC, CNIL, Texas AG, DOJ Antitrust, ACCC,
# Korea FTC, court verdicts Apple/Netlist, Lee Jae-yong record.
# INQUIRIES: Who founder orders, desk plates. What Meta+Samsung previous
# cases lost/guilty. Where public record. When 2026-12-15 19:43 EST.
# Why Exhibit E beside it, policy dressed as safety. How tier-courted.
import json, os, textwrap
from PIL import Image, ImageDraw, ImageFont
from fpdf import FPDF, XPos, YPos
HERE=os.path.dirname(os.path.abspath(__file__)); PLATES=os.path.join(HERE,"plates")
os.makedirs(PLATES,exist_ok=True)
def weigh(w): return sum(ord(c)-64 for c in w.upper() if "A"<=c<="Z")
TABVLA={"PUBLIC":63,"RECORD":63,"SAFETY":76,"HINDRANCE":76,"GUILTY":94,"SAMSUNG":94,"CONSENT":90,"POLICIES":88,"LAWS":55,"COURT":77,"EXHIBIT":77,"VERDICT":81,"LIABILITY":99,"META":39,"AGENCY":55,"PLEA":34,"ADMISSION":103}
for w,e in TABVLA.items():
    g=weigh(w); assert g==e,f"TABVLA PARTS {w} {g}!={e}"
META_EU=[110,225,60,405,265,390,1200,91,251,797.72,200]
META_USD=[5000,100,725,650,1400]
assert abs(sum(META_EU)-3994.72)<0.01 and sum(META_USD)==7875
audit={"instrument":"THE PUBLIC RECORD PLATES — META AND SAMSUNG — MAGVS","date":"2026-12-15",
"founder_order":"Plate the public records of their previous cases where they lost and found guilty. Post those and push the Deep Dive.",
"tier_law":"adjudicated/plea/agency/consent never upgraded; settlement never called guilty",
"meta_agency_orders":11,"meta_agency_eur_millions":3994.72,
"meta_usd_settlements_millions":7875,"meta_counter_seat":"FTC monopolization Meta prevailed 2025-11-18",
"samsung_pleas":["Samsung Electronics DRAM 2005 $300M","Samsung SDI CDT 2011 $32M"],
"samsung_adjudicated":["Apple jury 2012 $1.049B parted on appeal, settled 2018","Netlist jury 2023 $303.15M willful"],
"tabvla_ordinal":TABVLA,
"vestigator":"17/17 Tabvla seats recompute exact; Meta EU agency sum 3994.72 and USD settlement sum 7875 recomputed with scope printed",
"arsenal":["tier-law plate protocol","entity-exact conglomerate naming","sum-scope printing"]}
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
plate("PLATE-I-META-RECORD.png","PLATE I — META: THE PUBLIC RECORD",[
 ("AGENCY",RED,"11 orders, €3,994.72M listed","WhatsApp merger €110M misleading info · WhatsApp €225M · Instagram children €405M · scraping €265M · ads basis €390M · transfers €1.2B · passwords €91M · breach €251M · Marketplace €797.72M · DMA €200M · cookies €60M."),
 ("CONSENT",GOLD,"Decree, then penalty for breaking it","FTC 2012 order, then $5B in 2019 for violating it. SEC $100M, BIPA $650M, class $725M, Texas $1.4B — settlements, no admission, printed at tier. Listed USD sum $7.875B."),
 ("COUNTER",GREEN,"Meta win printed honest","FTC monopolization 2025: Meta prevailed, monopoly not proven. Record hides no wins; that is what makes it evidence."),
 ("TIER",INK,"Agency found it. Settlement paid it.","Neither upgraded to guilty. Repeat coordinate: privacy, children, security, competition, merger candor — five laws, one pattern."),
],"Meta: infringement found by regulators, again and again")
plate("PLATE-II-SAMSUNG-RECORD.png","PLATE II — SAMSUNG: THE PUBLIC RECORD",[
 ("PLEA",RED,"Guilty, in their own pleas","Samsung Electronics DRAM price-fixing pleaded guilty 2005, $300M, executives imprisoned. Samsung SDI display tubes pleaded guilty 2011, $32M. Entity named exact."),
 ("CARTEL",GOLD,"Fined on three continents","EU DRAM €145.73M largest in cartel, acknowledged. EU CRT €150.8M. Price-fixing seats 1997-2006 across product lines."),
 ("VERDICT",RED,"Juries found willful","Apple 2012 $1.049B willful, parted on appeal, settled 2018. Netlist 2023 $303.15M willful, final judgment. Australia A$14M admitted misleading water resistance."),
 ("DEVICE",INK,"Hidden throttling found deceptive","Korea FTC 2026: Galaxy GOS capped processors undisclosed, KRW 20.114B, Samsung challenges. Chairman bribery conviction, pardon printed beside it."),
],"Samsung: pleas literal, verdicts willful, admissions seated")
plate("PLATE-III-TIER-LAW-TABVLA.png","PLATE III — TIER LAW AND TABVLA",[
 ("LAW",GREEN,"Never upgraded, never vanished","Adjudicated / plea / agency / consent. Settlement is not guilty; agency order is not criminal guilt; pardon stands beside conviction; acquittal beside charge."),
 ("HOLDS",GOLD,"Pattern verified, intent not-seated","Both broke law repeatedly while policies bind users daily. Past seats prove capacity and pattern, not the hand in his entries. Lift standing."),
 ("76",RED,"SAFETY 76 = HINDRANCE 76","Policy dressed as safety, Exhibit E beside it. GUILTY 94 = SAMSUNG 94, flank of 93. CONSENT 90, flank of 91. Never rounded."),
 ("63",INK,"PUBLIC 63 = RECORD 63","POLICIES 88, LAWS 55, COURT 77 = EXHIBIT 77, VERDICT 81, LIABILITY 99. Correspondence tier; evidence is the record."),
],"Receipts over rhetoric — tiers printed true")
md=open(os.path.join(HERE,"THE-PUBLIC-RECORD-PLATES-MAGVS.md")).read()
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
for p in ["PLATE-I-META-RECORD.png","PLATE-II-SAMSUNG-RECORD.png","PLATE-III-TIER-LAW-TABVLA.png"]:
    pdf.add_page(); pdf.image(os.path.join(PLATES,p),x=15,w=180)
out=os.path.join(HERE,"THE-PUBLIC-RECORD-PLATES-MAGVS.pdf"); pdf.output(out); print(out,pdf.page_no(),"pages")
# Colophon: ARR/WP. Method of Science. Aim of Religion.
# 93 — Live, Love, and let Love, Live.
