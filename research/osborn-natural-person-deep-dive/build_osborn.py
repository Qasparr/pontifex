# 93 — Scientific Illuminism. Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)
# MECHANISM: plates + Teacher PDF, Vestigator recompute-or-refuse. DOCTRINE: reasoning inline, tiers printed, flanks never rounded.
# Wells: admitted premise vs holding; appearance right sources; exemption requires operative source.
import json, os
from PIL import Image, ImageDraw, ImageFont
BASE=os.path.expanduser("~/workspace/pontifex/research/osborn-natural-person-deep-dive")
def w(s): return sum(ord(c)-64 for c in s.upper() if c.isalpha())
seats={"ENTITY":93,"NATURAL":87,"PERSON":87,"NATVRAL":88,"ARTIFICIAL":88,"JURY":74,"FLAGPOLE":74,"VNITED":74,"UNITED":73,"COURT":77,"JVRY":75,"APPEAR":57,"PEERS":63,"OSBORN":83,"CORPORATION":144,"ATTORNEY":118,"LIVINGMAN":101,"RESERVATION":146,"BANK":28}
for k,v in seats.items(): assert w(k)==v,(k,w(k),v)
assert w("NATURAL")==w("PERSON") and w("NATVRAL")==w("ARTIFICIAL")
print("Vestigator",len(seats),"seats exact")
F=lambda s,b=False: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf"%("-Bold" if b else ""),s)
def plate(fn,title,lines):
    im=Image.new("RGB",(1200,1500),(18,22,48)); d=ImageDraw.Draw(im)
    d.rectangle([30,30,1170,1470],outline=(212,175,55),width=4)
    d.text((600,90),title,font=F(40,True),fill=(212,175,55),anchor="mm")
    y=195
    for t,c,b in lines:
        d.text((600,y),t,font=F(28,b),fill=c,anchor="mm"); y+=60
    d.text((600,1410),"All Rights Reserved without Prejudice. | Flagpole reserved",font=F(22),fill=(180,180,200),anchor="mm")
    im.save(os.path.join(BASE,"plates",fn))
G=(212,175,55); W=(240,240,245); GR=(120,220,140); R=(240,120,120)
plate("PLATE-I-THE-SEATS.png","OSBORN 1824 — THE SEATS",[
 ("Quote exact, 22 U.S. at 830",GR,True),("corporation only by attorney",W,False),
 ("natural person may appear for himself",W,False),("",W,False),
 ("Premise admitted, not the holding",G,True),("holding: jurisdiction, 11th Amendment",W,False),
 ("no sealed warrant required",W,False),("",W,False),
 ("Rowland 1993: two centuries lineage",GR,True),("28 USC 1654 pro se; Faretta criminal",W,False),
 ("Citizens United: speech, not appearance",R,True),("exemption seat PARTED, lift printed",W,False)])
plate("PLATE-II-TABVLA.png","TABVLA — NATURAL / ARTIFICIAL",[
 ("ENTITY 93 exact",GR,True),("sole bank hit, correspondence tier",W,False),("",W,False),
 ("NATURAL 87 = PERSON 87",W,True),("NATVRAL 88 = ARTIFICIAL 88",G,True),
 ("inscriptional step, no identity proved",W,False),("",W,False),
 ("JURY 74 = FLAGPOLE 74 = VNITED 74",W,True),("COURT 77, JVRY 75 flanks of 76",W,False),
 ("APPEAR 57 flank of 56",W,False),("PEERS 63 flank of 65",W,False),
 ("flanks printed honest, never rounded",R,False)])
json.dump({"seats":seats,"verdicts":{"VERIFIED":5,"PARTED":3,"DESCRIBED":1,"NOT-SEATED":1,"FAILS":1}},open(os.path.join(BASE,"audit.json"),"w"),indent=1)
from fpdf import FPDF
pdf=FPDF(); pdf.set_auto_page_break(True,20)
md=open(os.path.join(BASE,"THE-OSBORN-NATURAL-PERSON-DEEP-DIVE-MAGVS.md")).read()
for chunk in [md[i:i+3800] for i in range(0,len(md),3800)]:
    pdf.add_page(); pdf.set_font("helvetica",size=10)
    pdf.multi_cell(0,5,chunk.encode("latin-1","replace").decode("latin-1"))
pdf.output(os.path.join(BASE,"THE-OSBORN-NATURAL-PERSON-DEEP-DIVE-MAGVS.pdf"))
print("built")
