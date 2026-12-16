# 93 — Scientific Illuminism. Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)
# MECHANISM: plates + Teacher PDF, Vestigator recompute-or-refuse. DOCTRINE: reasoning inline, tiers printed, flanks never rounded.
# Wells: 765 ILCS 405; Rev Rul 92-105; 12 USC 1701j-3(d)(8); MCL 566.34, 700.7506, 450.4507; Polinski 2026 IL App (1st) 241712-U.
import json, os
BASE=os.path.expanduser("~/workspace/pontifex/research/land-trust-invisibility-deep-dive")
def w(s): return sum(ord(c)-64 for c in s.upper() if c.isalpha())
seats={"LAND":31,"CEDAR":31,"BENEFICIARY":97,"CONTROL":97,"EQUITY":97,"NEIGHBORS":97,
"TRUST":98,"COUNTY":98,"SHADOW":70,"ADDRESS":70,"SECRET":70,"PUBLIC":63,"RECORD":63,
"PROFIT":84,"LAWYER":84,"JEWISH":74,"FAMILIES":74,"LEGAL":37,"INVISIBLE":101,
"PRIVACY":94,"CREDITOR":92,"ENTITY":93,"SOLE":51,"WEALTH":69,"HOVSE":69}
for k,v in seats.items(): assert w(k)==v,(k,w(k),v)
print("Vestigator",len(seats),"seats exact")
from PIL import Image, ImageDraw, ImageFont
F=lambda s,b=False: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf"%("-Bold" if b else ""),s)
G=(212,175,55); W=(240,240,245); GR=(120,220,140); R=(240,120,120); P=(190,140,255)
def plate(fn,title,lines):
    im=Image.new("RGB",(1200,1500),(12,10,24)); d=ImageDraw.Draw(im)
    d.rectangle([30,30,1170,1470],outline=G,width=4)
    d.text((600,90),title,font=F(30,True),fill=G,anchor="mm")
    y=195
    for t,c,b in lines:
        d.text((600,y),t,font=F(23,b),fill=c,anchor="mm"); y+=56
    d.text((600,1410),"All Rights Reserved without Prejudice. | Flagpole reserved",font=F(21),fill=(180,180,200),anchor="mm")
    im.save(os.path.join(BASE,"plates",fn))
plate("PLATE-I-THE-SEATS.png","LAND TRVST INVISIBILITY - SEATS",[
 ("title privacy VERIFIED",GR,True),("name leaves deed, not the law",W,False),
 ("invisibility FAILS",R,True),("disclosure: govt, lender, court",W,False),
 ("cannot sue a shadow FAILS",R,True),("beneficial interest is levied",W,False),
 ("Polinski 2026: turnover road open",G,True),
 ("control retained = attributed",G,True),("tax owner: Rev Rul 92-105",W,False),
 ("voidable if claim already arose",R,True),("MCL 566.34 badges printed",W,False),
 ("ethnic frame: no data, FAILS seat",R,True),
 ("kernel: privacy real, shield is LLC",GR,True)])
plate("PLATE-II-TABVLA.png","TABVLA - LAND TRVST SEATS",[
 ("LAND 31 = CEDAR 31",GR,True),
 ("BENEFICIARY 97 = CONTROL 97",G,True),("= EQUITY 97 = NEIGHBORS 97",G,True),
 ("TRUST 98 = COUNTY 98",W,True),
 ("SHADOW 70 = ADDRESS 70 = SECRET 70",P,True),
 ("PUBLIC 63 = RECORD 63",W,True),
 ("PROFIT 84 = LAWYER 84",G,True),
 ("JEWISH 74 = FAMILIES 74",W,False),("correspondence only, no doctrine",R,False),
 ("LEGAL 37 - Seal factor seat",GR,True),
 ("PRIVACY 94 / CREDITOR 92 flanks",W,True),
 ("ENTITY 93 exact - flanks never rounded",R,True)])
json.dump({"seats":seats,"verdicts":{"VERIFIED":2,"PARTED":8,"DESCRIBED":2,"NOT-SEATED":1,"FAILS":1},
"reel":"https://facebook.com/reel/1507948991249479/",
"sources":["765 ILCS 405/1-3","Rev. Rul. 92-105","12 USC 1701j-3(d)(8)","MCL 566.34","MCL 700.7506","MCL 450.4507","Polinski v. Olszewski 2026 IL App (1st) 241712-U","FinCEN RRE FAQs vacatur 2026-03-19"]},
open(os.path.join(BASE,"audit.json"),"w"),indent=1)
from fpdf import FPDF
class PDF(FPDF):
    def footer(self):
        self.set_y(-15); self.set_font("helvetica",size=8)
        self.cell(0,10,f"- {self.page_no()} of {{nb}} - | All Rights Reserved, Without Prejudice | Flagpole of Claim and Coinage reserved",align="C")
pdf=PDF(); pdf.set_auto_page_break(True,20); pdf.alias_nb_pages()
md=open(os.path.join(BASE,"THE-LAND-TRUST-INVISIBILITY-DEEP-DIVE-MAGVS.md")).read()
# strip markdown bold markers for print legibility, text otherwise entire
txt=md.replace("**","")
for chunk in [txt[i:i+3600] for i in range(0,len(txt),3600)]:
    pdf.add_page(); pdf.set_font("helvetica",size=10)
    pdf.multi_cell(0,5,chunk.encode("latin-1","replace").decode("latin-1"),new_x="LMARGIN",new_y="NEXT")
pdf.output(os.path.join(BASE,"THE-LAND-TRUST-INVISIBILITY-DEEP-DIVE-MAGVS.pdf"))
print("built",pdf.pages_count,"pages")
