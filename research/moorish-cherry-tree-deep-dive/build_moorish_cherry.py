# 93 — Scientific Illuminism. Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)
# MECHANISM: plates + Teacher PDF, Vestigator recompute-or-refuse. DOCTRINE: reasoning inline, tiers printed, flanks never rounded.
# Wells: doctrine dated 1927 vs acts dated 1774/1779; flag star 1915; identity described, not adjudicated.
import json, os
from PIL import Image, ImageDraw, ImageFont
BASE=os.path.expanduser("~/workspace/pontifex/research/moorish-cherry-tree-deep-dive")
def w(s): return sum(ord(c)-64 for c in s.upper() if c.isalpha())
seats={"TURBAN":76,"CHERRY":77,"TVRBAN":77,"MOOR":61,"MOORS":80,"MOORISH":97,"CHOPPING":88,"TREE":48,"NOBLE":48,"FEZ":37,"NEGRO":59,"BLACK":29,"COLORED":72,"ASIATIC":62,"ASIATICS":81,"MOROCCO":82,"FLAG":26,"DREW":50,"DREVV":71,"ALI":22,"BEY":32,"EL":17,"WASHINGTON":130,"NATIONALITY":140,"IDENTITY":106}
for k,v in seats.items(): assert w(k)==v,(k,w(k),v)
joints={"ASIATIC BLACK":91,"MOOR BEY":93,"TURBAN EL":93,"DREVV ALI":93,"NEGRO BEY":91,"NEGRO EL":76,"BLACK ALI":51,"FLAG DREW":76,"TREE EL":65,"NOBLE EL":65,"DREW ALI":72}
for k,v in joints.items(): assert w(k)==v,(k,w(k),v)
assert w("DREW ALI")==w("COLORED") and w("TREE")==w("NOBLE")
print("Vestigator",len(seats)+len(joints),"seats exact")
F=lambda s,b=False: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf"%("-Bold" if b else ""),s)
def plate(fn,title,lines):
    im=Image.new("RGB",(1200,1500),(18,22,48)); d=ImageDraw.Draw(im)
    d.rectangle([30,30,1170,1470],outline=(212,175,55),width=4)
    d.text((600,90),title,font=F(38,True),fill=(212,175,55),anchor="mm")
    y=190
    for t,c,b in lines:
        d.text((600,y),t,font=F(27,b),fill=c,anchor="mm"); y+=58
    d.text((600,1410),"All Rights Reserved without Prejudice. | Flagpole reserved",font=F(22),fill=(180,180,200),anchor="mm")
    im.save(os.path.join(BASE,"plates",fn))
G=(212,175,55); W=(240,240,245); GR=(120,220,140); R=(240,120,120)
plate("PLATE-I-THE-SEATS.png","MOORISH CHERRY TREE — SEATS",[
 ("Doctrine 1927, ch.47:17 — VERIFIED text",GR,True),("1774 act: FAILS, no instrument",R,False),
 ("labels predate: 1659 / 1619 / 1758",W,False),("",W,False),
 ("1779 flag removed: FAILS",R,True),("green star added 1915, +136 years",W,False),
 ("Morocco ports opened 1777, treaty 1786",GR,False),("SC Free Moors standing 1790",GR,False),("",W,False),
 ("Washington quote: no primary source",R,True),("cherry tree: Weems 1806 fabrication",W,False),
 ("identity DESCRIBED, not adjudicated",G,True)])
plate("PLATE-II-TABVLA.png","TABVLA — TURBAN / CHERRY",[
 ("TURBAN 76 exact, 76 Bank",GR,True),("CHERRY 77 = TVRBAN 77 flank",G,True),
 ("76/77 seam, Marvin court echo",W,False),("",W,False),
 ("ASIATIC BLACK 91 exact joint",GR,True),("MOOR+BEY 93, TURBAN+EL 93",W,True),
 ("DREVV+ALI 93 inscriptional only",W,False),("DREW ALI 72 = COLORED 72",R,False),
 ("BLACK+ALI 51, TREE=NOBLE 48",W,False),("MOORISH 97 overshoots 93",W,False),
 ("56 empty entire, flanks unrounded",R,False)])
json.dump({"seats":seats,"joints":joints,"verdicts":{"VERIFIED":4,"PARTED":4,"DESCRIBED":2,"NOT-SEATED":1,"FAILS":4}},open(os.path.join(BASE,"audit.json"),"w"),indent=1)
from fpdf import FPDF
pdf=FPDF(); pdf.set_auto_page_break(True,20)
md=open(os.path.join(BASE,"THE-MOORISH-CHERRY-TREE-DEEP-DIVE-MAGVS.md")).read()
for chunk in [md[i:i+3800] for i in range(0,len(md),3800)]:
    pdf.add_page(); pdf.set_font("helvetica",size=10)
    pdf.multi_cell(0,5,chunk.encode("latin-1","replace").decode("latin-1"))
pdf.output(os.path.join(BASE,"THE-MOORISH-CHERRY-TREE-DEEP-DIVE-MAGVS.pdf"))
print("built")
