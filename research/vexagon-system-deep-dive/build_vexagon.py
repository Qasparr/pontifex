# 93 — Scientific Illuminism. Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)
# MECHANISM: plates + Teacher PDF, Vestigator recompute-or-refuse. DOCTRINE: reasoning inline, tiers printed, flanks never rounded.
import json, os
from PIL import Image, ImageDraw, ImageFont
BASE=os.path.expanduser("~/workspace/pontifex/research/vexagon-system-deep-dive")
def w(s): return sum(ord(c)-64 for c in s if c.isalpha())
seats={"DOMINION":93,"VEXAGON":88,"CLARITY":88,"MARCHESI":76,"MARTIAN":76,"CONSENT":90,"LIBERTY":91,"VEXA":52,"MARS":51,"EXTRACTION":129,"ABSORPTION":129,"AXIOM":62,"REST":62,"SOVEREIGN":114,"DISCONNECT":106,"CROWN":73,"SPINE":63,"NODE":38,"DOME":37,"VIGOR":71}
for k,v in seats.items(): assert w(k)==v,(k,w(k),v)
assert w("VEXAGON")==w("CLARITY") and w("EXTRACTION")==w("ABSORPTION")
print("Vestigator",len(seats),"seats exact")
F=lambda s,b=False: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf"%("-Bold" if b else ""),s)
def plate(fn,title,lines):
    im=Image.new("RGB",(1200,1500),(18,22,48)); d=ImageDraw.Draw(im)
    d.rectangle([30,30,1170,1470],outline=(212,175,55),width=4)
    d.text((600,90),title,font=F(42,True),fill=(212,175,55),anchor="mm")
    y=195
    for t,c,b in lines:
        d.text((600,y),t,font=F(29,b),fill=c,anchor="mm"); y+=60
    d.text((600,1410),"All Rights Reserved without Prejudice. | Flagpole reserved",font=F(22),fill=(180,180,200),anchor="mm")
    im.save(os.path.join(BASE,"plates",fn))
G=(212,175,55); W=(240,240,245); GR=(120,220,140); R=(240,120,120)
plate("PLATE-I-THE-SEATS.png","VEXAGON — THE SEATS",[
 ("Marchesi manual v3.2, 2026-12-15",W,True),("30 nodes, 2 trees, spine, crown, disc",W,False),
 ("Core Rule: network serves the node",GR,True),("agrees in spirit, separate authority",W,False),
 ("",W,False),("'That is hardware' — FAILS as shown",R,True),
 ("AI illustration, no device seated",W,False),("lift: device / BOM / auditable build",W,False),
 ("Rights charter PARTED",G,True),("neurorights real: Chile 2021, UNESCO 2025",W,False),
 ("not yet universal law; charter, labeled",W,False),("live system NOT-SEATED, lift printed",W,False),
 ("72 vs 30 nodes: PARTED, no changelog",W,False)])
plate("PLATE-II-TABVLA.png","TABVLA — THE CROSSING",[
 ("DOMINION 93 exact",GR,True),("neighbor named onto the Will's number",W,False),
 ("correspondence tier, no intent seated",W,False),("",W,False),
 ("VEXAGON 88 = CLARITY 88",W,True),("name weighs its own third benefit",W,False),
 ("MARCHESI 76 = MARTIAN 76",W,True),("author on the 76 Bank, flank of 77",W,False),
 ("CONSENT 90, flank of 91 LIBERTY",G,False),("VEXA 52, flank of 51 MARS",G,False),
 ("EXTRACTION 129 = ABSORPTION 129",W,True),("the two refusals weigh identical",W,False),
 ("flanks printed honest, never rounded",R,False)])
json.dump({"seats":seats,"verdicts":{"VERIFIED":2,"PARTED":5,"DESCRIBED":6,"NOT-SEATED":1,"FAILS":1}},open(os.path.join(BASE,"audit.json"),"w"),indent=1)
from fpdf import FPDF
pdf=FPDF(); pdf.set_auto_page_break(True,20)
md=open(os.path.join(BASE,"THE-VEXAGON-SYSTEM-DEEP-DIVE-MAGVS.md")).read()
for chunk in [md[i:i+3800] for i in range(0,len(md),3800)]:
    pdf.add_page(); pdf.set_font("helvetica",size=10)
    pdf.multi_cell(0,5,chunk.encode("latin-1","replace").decode("latin-1"))
pdf.output(os.path.join(BASE,"THE-VEXAGON-SYSTEM-DEEP-DIVE-MAGVS.pdf"))
print("built")
