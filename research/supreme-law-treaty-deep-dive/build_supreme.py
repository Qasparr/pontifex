# 93 — Scientific Illuminism. Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)
# MECHANISM: plates + Teacher PDF, Vestigator recompute-or-refuse. DOCTRINE: reasoning inline, tiers printed, flanks never rounded.
# Wells: qualifier coordinates; self-execution; treaty instrument vs relationship.
import json, os
from PIL import Image, ImageDraw, ImageFont
BASE=os.path.expanduser("~/workspace/pontifex/research/supreme-law-treaty-deep-dive")
def w(s): return sum(ord(c)-64 for c in s.upper() if c.isalpha())
seats={"SUPREME":97,"TREATIES":97,"MOORISH":97,"SUPREMACY":121,"EQUATIONS":121,"BOUND":56,"JUDGES":66,"MOROCCO":82,"TREATY":89,"SHADOWS":89,"LAND":31,"DEBT":31,"LAW":36,"MEME":36,"CLAUSE":61,"ARTICLE":68}
for k,v in seats.items(): assert w(k)==v,(k,w(k),v)
assert w("SUPREME")==w("TREATIES")==w("MOORISH")
print("Vestigator",len(seats),"seats exact")
F=lambda s,b=False: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf"%("-Bold" if b else ""),s)
def plate(fn,title,lines):
    im=Image.new("RGB",(1200,1500),(18,22,48)); d=ImageDraw.Draw(im)
    d.rectangle([30,30,1170,1470],outline=(212,175,55),width=4)
    d.text((600,90),title,font=F(38,True),fill=(212,175,55),anchor="mm")
    y=195
    for t,c,b in lines:
        d.text((600,y),t,font=F(27,b),fill=c,anchor="mm"); y+=60
    d.text((600,1410),"All Rights Reserved without Prejudice. | Flagpole reserved",font=F(22),fill=(180,180,200),anchor="mm")
    os.makedirs(os.path.join(BASE,"plates"),exist_ok=True)
    im.save(os.path.join(BASE,"plates",fn))
G=(212,175,55); W=(240,240,245); GR=(120,220,140); R=(240,120,120)
plate("PLATE-I-THE-SEATS.png","SUPREME LAW — THE SEATS",[
 ("Three items: Constitution, Laws, Treaties",GR,True),("caption omits Laws + qualifiers",W,False),
 ("only laws in Pursuance are supreme",G,True),("Marbury 1803; McCulloch 1819",W,False),("",W,False),
 ("Treaty under Constitution, Reid 1957",R,True),("Holland 1920 beats reserved powers",GR,False),
 ("self-executing only in court",G,True),("Foster 1829; Medellin 2008",W,False),("",W,False),
 ("Morocco: longest unbroken relationship",GR,True),("instrument in force: 1836 renewal",W,False)])
plate("PLATE-II-TABVLA.png","TABVLA — SUPREME / TREATIES",[
 ("SUPREME 97 = TREATIES 97",GR,True),("= MOORISH 97, one joint",G,True),("",W,False),
 ("SUPREMACY 121 = EQUATIONS 121",W,True),("BOUND 56, the 56 Bank seat",W,False),
 ("TREATY 89 = SHADOWS 89",W,False),("LAND 31 = DEBT 31",W,False),("",W,False),
 ("JUDGES 66, MOROCCO 82 flanks",W,False),("flanks printed honest, never rounded",R,False)])
json.dump({"seats":seats,"verdicts":{"VERIFIED":5,"PARTED":3,"DESCRIBED":1,"NOT-SEATED":1,"FAILS":2}},open(os.path.join(BASE,"audit.json"),"w"),indent=1)
from fpdf import FPDF
pdf=FPDF(); pdf.set_auto_page_break(True,20)
md=open(os.path.join(BASE,"THE-SUPREME-LAW-TREATY-DEEP-DIVE-MAGVS.md")).read()
for chunk in [md[i:i+3800] for i in range(0,len(md),3800)]:
    pdf.add_page(); pdf.set_font("helvetica",size=10)
    pdf.multi_cell(0,5,chunk.encode("latin-1","replace").decode("latin-1"))
pdf.output(os.path.join(BASE,"THE-SUPREME-LAW-TREATY-DEEP-DIVE-MAGVS.pdf"))
print("built")
