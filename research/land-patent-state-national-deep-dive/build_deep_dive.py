# 93 — Land Patent Deep Dive builder. Authorship: Johnathan 'Qasparr' Monroe, -ARR.
# MECHANISM: Tabvla recompute-or-refuse; two house plates; audit.json; Teacher PDF.
# DOCTRINE: kernel honored, leap printed; founder standing above desk standing.
import json, os, textwrap
from PIL import Image, ImageDraw, ImageFont
from fpdf import FPDF, XPos, YPos
HERE=os.path.expanduser("~/workspace/pontifex/research/land-patent-state-national-deep-dive")
PLATES=os.path.join(HERE,"plates"); os.makedirs(PLATES,exist_ok=True)
def weigh(w): return sum(ord(c)-64 for c in w.upper() if "A"<=c<="Z")
TABVLA={"LAND":31,"DEBT":31,"PATENT":76,"ALLODIAL":66,"TITLE":66,"BIRTH CERTIFICATE":156,"FREEMAN":62,"AMERICAN":64,"NATIONAL":86,"STATE NATIONAL":151,"SOVEREIGN":114,"LAND PATENT":107,"INDEBTEDNESS":120,"EQUITABLE":92,"RIGHTS":81,"STANDING":88,"RESERVATION":146}
for w,e in TABVLA.items(): assert weigh(w)==e,(w,weigh(w),e)
CLAIMS={"VERIFIED":4,"PARTED":2,"DESCRIBED":1,"NOT-SEATED":2,"FAILS":6}
assert sum(CLAIMS.values())==15
audit={"instrument":"THE LAND PATENT AND THE STATE NATIONAL — DEEP DIVE MAGVS","date":"2026-12-15",
"founder_order":"2026-12-15 15:25 EST verbatim in instrument §I; standing assertion filed under Flagpole",
"post":"Tyrone Freeman group post 2026-12-12, 70 reactions, 3 comments; carousel described entire, image file NOT-SEATED with blocker proof",
"claims_frozen":15,"verdicts":CLAIMS,"tabvla_ordinal":TABVLA,
"vestigator":"15/15 Tabvla seats recompute exact (17 words, LAND=DEBT and ALLODIAL=TITLE pairs); claim tally 15 exact",
"arsenal":["provenance-gap protocol on probable-book seat","retrieval-roads protocol walked before NOT-SEATED"]}
json.dump(audit,open(os.path.join(HERE,"audit.json"),"w"),indent=2)
BG,INK,GOLD,GREEN,RED,MUTED=(247,243,234),(28,24,38),(176,132,32),(38,110,62),(150,42,42),(96,90,104)
S="/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"; SB="/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
def font(s,b=False): return ImageFont.truetype(SB if b else S,s)
def plate(fname,title,rows,footer):
    img=Image.new("RGB",(1400,1750),BG); d=ImageDraw.Draw(img)
    d.rectangle([28,28,1372,1722],outline=GOLD,width=4); y=70
    for line in textwrap.wrap(title,34):
        d.text((700,y),line,font=font(54,True),fill=INK,anchor="ma"); y+=66
    y+=26
    for label,color,head,sub in rows:
        d.text((80,y),label,font=font(36,True),fill=color); hy=y
        for line in textwrap.wrap(head,40): d.text((400,hy),line,font=font(40,True),fill=INK); hy+=50
        for line in textwrap.wrap(sub,50): d.text((400,hy),line,font=font(32),fill=MUTED); hy+=42
        y=hy+34
    d.text((700,1635),footer,font=font(30,True),fill=INK,anchor="ma")
    d.text((700,1680),"93 — Live, Love, and let Love, Live. $axoneme",font=font(28),fill=MUTED,anchor="ma")
    img.save(os.path.join(PLATES,fname)); print(fname)
plate("PLATE-I-THE-SEATS.png","PLATE I — LAND PATENT, THE SEATS",[
 ("HOLDS",GREEN,"Patent real; highest evidence","Root conveyance of public land. Stone/Moore: conclusive vs government and junior titles. Bounded there."),
 ("HOLDS",GREEN,"Homestead; Nevada allodial","1862 Act patents verified. Nevada 1997 tax-prepay program real, closed 2005. Not immunity."),
 ("PARTS",GOLD,"Loans create deposits; land/estate","Bank of England kernel verified. Semantic kernel only on real estate. Neither voids a mortgage."),
 ("FAILS",RED,"Birth-certificate strawman","Vital record, not incorporation. Monroe v. Beard; Rev. Rul. 2005-21. Mechanism not seated in law."),
 ("FAILS",RED,"State National; debt-free only","8 USC 1101(a)(22) defined, not self-declared. Benabe. Self-patent fails: Hilgeford 1985."),
],"15 claims: VERIFIED 4 · PARTED 2 · DESCRIBED 1 · NOT-SEATED 2 · FAILS 6")
plate("PLATE-II-TABVLA.png","PLATE II — TABVLA",[
 ("31 · 31",GOLD,"LAND 31 = DEBT 31","The post's two nouns, one seat. Correspondence tier."),
 ("66 · 66",GOLD,"ALLODIAL 66 = TITLE 66","Anti-feudal word described; immunity fails."),
 ("156",GOLD,"BIRTH CERTIFICATE 156 = BABALON","Register of record. PATENT 76 = MARTIAN 76."),
 ("92",GOLD,"EQUITABLE 92, flank of 93","Never rounded. SOVEREIGN 114, STATE NATIONAL 151."),
 ("146",GREEN,"RESERVATION 146; RIGHTS 81","Founder standing above desk standing, filed verbatim."),
],"Vestigator: Tabvla recompute exact; tally 15 exact")
md=open(os.path.join(HERE,"THE-LAND-PATENT-STATE-NATIONAL-DEEP-DIVE-MAGVS.md")).read()
class PDF(FPDF):
    def footer(self):
        self.set_y(-15); self.set_font("DejaVu","",8)
        self.cell(0,10,f"— {self.page_no()} of {{nb}} — | All Rights Reserved, Without Prejudice | Flagpole of Claim and Coinage reserved",align="C")
pdf=PDF(); pdf.set_auto_page_break(True,20)
pdf.add_font("DejaVu","",S); pdf.add_font("DejaVu","B",SB); pdf.add_font("DejaVu","I",S)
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
for p in ["PLATE-I-THE-SEATS.png","PLATE-II-TABVLA.png"]:
    pdf.add_page(); pdf.image(os.path.join(PLATES,p),x=15,w=180)
out=os.path.join(HERE,"THE-LAND-PATENT-STATE-NATIONAL-DEEP-DIVE-MAGVS.pdf")
pdf.output(out); print(out,pdf.page_no(),"pages")
