# 93 — Scientific Illuminism. Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)
# MECHANISM: plates + Teacher PDF, Vestigator recompute-or-refuse. DOCTRINE: reasoning inline, tiers printed, flanks never rounded.
# Wells: 15 USC 1611 TILA penalty; ECOA/Reg B notice vs approval; FTC stacking enforcement; comment-gate funnel.
import json, os
from PIL import Image, ImageDraw, ImageFont
BASE=os.path.expanduser("~/workspace/pontifex/research/legally-rob-banks-deep-dive")
def w(s): return sum(ord(c)-64 for c in s.upper() if c.isalpha())
seats={"BANKS":47,"CREDIT":59,"INCOME":59,"ADVERSE":74,"LEGALLY":74,"FUNDING":75,"OBLIGATED":75,"SEVEN":65,"TRAINING":92,"TRUMP":88,"WALKTHROUGH":144,"FREE":34,"ROB":35,"INTEREST":110,"BUSINESS":108,"FVNDING":76,"BANK":28,"LAWS":55,"ABDUL":40,"QUDUS":82}
for k,v in seats.items(): assert w(k)==v,(k,w(k),v)
assert w("CREDIT")==w("INCOME") and w("ADVERSE")==w("LEGALLY") and w("FUNDING")==w("OBLIGATED")
print("Vestigator",len(seats),"seats exact")
F=lambda s,b=False: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf"%("-Bold" if b else ""),s)
G=(212,175,55); W=(240,240,245); GR=(120,220,140); R=(240,120,120); P=(190,140,255)
def plate(fn,title,lines):
    im=Image.new("RGB",(1200,1500),(12,10,24)); d=ImageDraw.Draw(im)
    d.rectangle([30,30,1170,1470],outline=G,width=4)
    d.text((600,90),title,font=F(34,True),fill=G,anchor="mm")
    y=200
    for t,c,b in lines:
        d.text((600,y),t,font=F(25,b),fill=c,anchor="mm"); y+=58
    d.text((600,1410),"All Rights Reserved without Prejudice. | Flagpole reserved",font=F(22),fill=(180,180,200),anchor="mm")
    im.save(os.path.join(BASE,"plates",fn))
plate("PLATE-I-THE-SEATS.png","LEGALLY ROB BANKS — SEATS",[
 ("15 USC 1611 = TILA penalty, 1968",R,True),("compels no loan, seats no amount",R,True),
 ("ECOA/Reg B: notice right, not approval",G,True),("denial for score/income LAWFUL",GR,True),
 ("adverse action = notice duty, 1002.9",W,False),("Trump EO 14331: risk-based analysis",G,True),
 ("no $250k no-docs mandate seated",R,True),("funding = card-stacking pattern",R,True),
 ("FTC Seek Capital: 10% of limits, ban",W,False),("kernel holds: LLC, EIN, 0% intro cards",GR,True),
 ("comment CREDIT = funnel, signature liable",P,True)])
plate("PLATE-II-TABVLA.png","TABVLA — ROB BANKS SEATS",[
 ("BANKS 47 exact, Trinity seat",GR,True),("CREDIT 59 = INCOME 59",W,True),
 ("ADVERSE 74 = LEGALLY 74",G,True),("FUNDING 75 = OBLIGATED 75",W,True),
 ("SEVEN 65, 65 Bank seat",GR,True),("TRAINING 92 flank of 93",W,False),
 ("TRUMP 88 flank of 91",W,False),("WALKTHROUGH 144 = 12 squared",W,True),
 ("FREE 34 beside ROB 35",G,True),("FVNDING 76 inscriptional dress",P,False),
 ("flanks never rounded",R,True)])
json.dump({"seats":seats,"verdicts":{"VERIFIED":2,"PARTED":4,"DESCRIBED":2,"NOT-SEATED":1,"FAILS":5},
"sources":["https://www.facebook.com/reel/1133768996034220/","https://law.justia.com/codes/us/title-15/chapter-41/subchapter-i/part-a/sec-1611/","https://www.govinfo.gov/content/pkg/CFR-2025-title12-vol8/pdf/CFR-2025-title12-vol8-sec1002-9.pdf","https://consumer.ftc.gov/articles/fixing-your-credit-faqs","https://www.consumerfinance.gov/ask-cfpb/what-are-some-common-types-of-fraud-and-scams-en-2092/"]},
open(os.path.join(BASE,"audit.json"),"w"),indent=1)
from fpdf import FPDF
pdf=FPDF(); pdf.set_auto_page_break(True,20)
md=open(os.path.join(BASE,"THE-LEGALLY-ROB-BANKS-DEEP-DIVE-MAGVS.md")).read()
for chunk in [md[i:i+3800] for i in range(0,len(md),3800)]:
    pdf.add_page(); pdf.set_font("helvetica",size=10)
    pdf.multi_cell(0,5,chunk.encode("latin-1","replace").decode("latin-1"),new_x="LMARGIN",new_y="NEXT")
pdf.output(os.path.join(BASE,"THE-LEGALLY-ROB-BANKS-DEEP-DIVE-MAGVS.pdf"))
print("built")
