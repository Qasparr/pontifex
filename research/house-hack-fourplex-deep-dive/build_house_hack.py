# 93 — Scientific Illuminism. Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)
# MECHANISM: plates + Teacher PDF, Vestigator recompute-or-refuse. DOCTRINE: reasoning inline, tiers printed, flanks never rounded.
# Wells: FHA gates; gross vs collected rent; advance-fee coordinate.
import json, os
from PIL import Image, ImageDraw, ImageFont
BASE=os.path.expanduser("~/workspace/pontifex/research/house-hack-fourplex-deep-dive")
def w(s): return sum(ord(c)-64 for c in s.upper() if c.isalpha())
seats={"HOVSE":69,"WEALTH":69,"READY":53,"HACKING":53,"GENERATIONAL":121,"EQUATIONS":121,"EVATON":77,"MARVIN":77,"LIABILITY":99,"ASSET":64,"HOUSE":68,"MENTOR":85,"PORTFOLIO":126,"EQUITY":97,"MORTGAGE":86,"RENT":57,"CLEVELAND":78,"FREE":34}
for k,v in seats.items(): assert w(k)==v,(k,w(k),v)
assert w("HOVSE")==w("WEALTH") and w("READY")==w("HACKING")
# arithmetic court recomputed
assert round(200000*0.035)==7000 and 4*1000*12==48000 and 3*1000*12==36000
print("Vestigator",len(seats),"seats exact; rent conflation recomputed")
F=lambda s,b=False: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf"%("-Bold" if b else ""),s)
def plate(fn,title,lines):
    im=Image.new("RGB",(1200,1500),(18,22,48)); d=ImageDraw.Draw(im)
    d.rectangle([30,30,1170,1470],outline=(212,175,55),width=4)
    d.text((600,90),title,font=F(36,True),fill=(212,175,55),anchor="mm")
    y=195
    for t,c,b in lines:
        d.text((600,y),t,font=F(26,b),fill=c,anchor="mm"); y+=58
    d.text((600,1410),"All Rights Reserved without Prejudice. | Flagpole reserved",font=F(22),fill=(180,180,200),anchor="mm")
    os.makedirs(os.path.join(BASE,"plates"),exist_ok=True)
    im.save(os.path.join(BASE,"plates",fn))
G=(212,175,55); W=(240,240,245); GR=(120,220,140); R=(240,120,120)
plate("PLATE-I-THE-SEATS.png","HOUSE-HACK — THE SEATS",[
 ("Road real: FHA 580, 3.5% down",GR,True),("2-4 units, live one, one year",W,False),
 ("$4,000 rent = four units rented",R,True),("live in one: three pay, $3,000",W,False),("",W,False),
 ("gross conflated with collected",G,True),("vacancy, repairs, MIP unseated",W,False),
 ("self-sufficiency + reserves gate",GR,True),("$499 credit repair: timing decides",W,False)])
plate("PLATE-II-TABVLA.png","TABVLA — HOVSE / WEALTH",[
 ("HOVSE 69 = WEALTH 69 exact",GR,True),("inscriptional V carries it",G,True),("",W,False),
 ("READY 53 = HACKING 53",W,True),("GENERATIONAL 121 = EQUATIONS",W,False),
 ("EVATON 77 = MARVIN 77",W,False),("LIABILITY 99, ASSET 64",W,False),("",W,False),
 ("flanks printed honest",R,False),("never rounded",R,False)])
json.dump({"seats":seats,"verdicts":{"VERIFIED":4,"PARTED":5,"DESCRIBED":1,"NOT-SEATED":2,"FAILS":2}},open(os.path.join(BASE,"audit.json"),"w"),indent=1)
from fpdf import FPDF
pdf=FPDF(); pdf.set_auto_page_break(True,20)
md=open(os.path.join(BASE,"THE-HOUSE-HACK-FOURPLEX-DEEP-DIVE-MAGVS.md")).read()
for chunk in [md[i:i+3800] for i in range(0,len(md),3800)]:
    pdf.add_page(); pdf.set_font("helvetica",size=10)
    pdf.multi_cell(0,5,chunk.encode("latin-1","replace").decode("latin-1"))
pdf.output(os.path.join(BASE,"THE-HOUSE-HACK-FOURPLEX-DEEP-DIVE-MAGVS.pdf"))
print("built")
