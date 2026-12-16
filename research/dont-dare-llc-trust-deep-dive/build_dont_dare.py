# 93 — Scientific Illuminism. Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)
# MECHANISM: plates + Teacher PDF, Vestigator recompute-or-refuse. DOCTRINE: reasoning inline, tiers printed, flanks never rounded.
# Wells: 26 USC 6109; SS-4; Pub 1635; Reg 1.671-4; 7 CFR 273; 24 CFR 982.306.
import json, os
from PIL import Image, ImageDraw, ImageFont
BASE=os.path.expanduser("~/workspace/pontifex/research/dont-dare-llc-trust-deep-dive")
def w(s): return sum(ord(c)-64 for c in s.upper() if c.isalpha())
seats={"SOLE":51,"SOUL":67,"EIN":28,"DARE":28,"SSN":52,"ENTITY":93,"SARCASM":74,"CONTROL":97,"POLICY":80,"BENEFITS":80,"WORTH":84,"MILLION":84,"TRUST":98,"LIVING":73,"SNAP":50,"AMERICA":50,"WEALTH":69,"SECRET":70,"BEVERLY":89,"EMPLOYER":109,"STRAWMAN":109,"SOCIAL":59,"CREDIT":59,"LLC":27}
for k,v in seats.items(): assert w(k)==v,(k,w(k),v)
assert w("SOLE")==51 and w("EIN")==w("DARE") and w("POLICY")==w("BENEFITS")
print("Vestigator",len(seats),"seats exact")
F=lambda s,b=False: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf"%("-Bold" if b else ""),s)
G=(212,175,55); W=(240,240,245); GR=(120,220,140); R=(240,120,120); P=(190,140,255)
def plate(fn,title,lines):
    im=Image.new("RGB",(1200,1500),(12,10,24)); d=ImageDraw.Draw(im)
    d.rectangle([30,30,1170,1470],outline=G,width=4)
    d.text((600,90),title,font=F(32,True),fill=G,anchor="mm")
    y=200
    for t,c,b in lines:
        d.text((600,y),t,font=F(24,b),fill=c,anchor="mm"); y+=58
    d.text((600,1410),"All Rights Reserved without Prejudice. | Flagpole reserved",font=F(22),fill=(180,180,200),anchor="mm")
    im.save(os.path.join(BASE,"plates",fn))
plate("PLATE-I-THE-SEATS.png","DON'T-DARE LLC TRUST — SEATS",[
 ("sarcasm inversion decode VERIFIED",GR,True),("caption sells what voice forbids",W,False),
 ("EIN is NOT a new SSN — SS-4 caution",R,True),("EIN dissolves nothing: SSN / sole stay",R,True),
 ("living trust needs NO EIN (revocable)",GR,True),("grantor SSN seats it; irrevocable differs",W,False),
 ("worth zero + control all = opposite tools",R,True),("revocable counted / irrevocable surrendered",G,True),
 ("SNAP counts accessible income/assets",G,True),("Section 8 rent-back to self FAILS",R,True),
 ("kernel: LLC, trust, estate planning real",GR,True)])
plate("PLATE-II-TABVLA.png","TABVLA — DON'T-DARE SEATS",[
 ("SOLE 51 exact — 51 Bank seat",GR,True),("SOUL 67, delta 16 = U-E parting",W,True),
 ("EIN 28 = DARE 28",G,True),("SSN 52 flank of 51",W,False),
 ("ENTITY 93 exact",GR,True),("SARCASM 74",W,True),
 ("POLICY 80 = BENEFITS 80",G,True),("WORTH 84 = MILLION 84",W,True),
 ("SNAP 50 = AMERICA 50",P,True),("EMPLOYER 109 = STRAWMAN 109",W,False),
 ("coincidence printed as coincidence",R,True),("flanks never rounded",R,True)])
json.dump({"seats":seats,"verdicts":{"VERIFIED":3,"PARTED":5,"DESCRIBED":2,"NOT-SEATED":0,"FAILS":5},
"sources":["https://www.facebook.com/reel/2081509899166627/","https://www.irs.gov/pub/irs-pdf/iss4.pdf","https://www.irs.gov/businesses/small-businesses-self-employed/single-member-limited-liability-companies"]},
open(os.path.join(BASE,"audit.json"),"w"),indent=1)
from fpdf import FPDF
pdf=FPDF(); pdf.set_auto_page_break(True,20)
md=open(os.path.join(BASE,"THE-DONT-DARE-LLC-TRUST-DEEP-DIVE-MAGVS.md")).read()
for chunk in [md[i:i+3800] for i in range(0,len(md),3800)]:
    pdf.add_page(); pdf.set_font("helvetica",size=10)
    pdf.multi_cell(0,5,chunk.encode("latin-1","replace").decode("latin-1"),new_x="LMARGIN",new_y="NEXT")
pdf.output(os.path.join(BASE,"THE-DONT-DARE-LLC-TRUST-DEEP-DIVE-MAGVS.pdf"))
print("built")
