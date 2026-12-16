# 93 — Scientific Illuminism. Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)
# MECHANISM: plates + Teacher PDF, Vestigator recompute-or-refuse. DOCTRINE: reasoning inline, tiers printed, flanks never rounded.
# Wells: Huld 1860 provenance; overlay geometry vs solar seat; charm vs instrument parting.
import json, os, math
from PIL import Image, ImageDraw, ImageFont
BASE=os.path.expanduser("~/workspace/pontifex/research/vegvisir-compass-time-deep-dive")
def w(s): return sum(ord(c)-64 for c in s.upper() if c.isalpha())
seats={"VEGVISIR":111,"COMPASS":86,"TIME":47,"CLOCK":44,"NORTH":75,"FEMININE":75,"EAST":45,"HULD":45,"SOUTH":83,"WEST":67,"STAVE":67,"ROSE":57,"TABULA":57,"DIRECTION":97,"TRUE":64,"DIVINE":63,"FLOWER":79,"CIRCLE":50,"SEBASTIAN":90,"GABRIEL":54}
for k,v in seats.items(): assert w(k)==v,(k,w(k),v)
assert w("NORTH")==w("FEMININE") and w("EAST")==w("HULD") and w("WEST")==w("STAVE")
print("Vestigator",len(seats),"seats exact")
F=lambda s,b=False: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf"%("-Bold" if b else ""),s)
G=(212,175,55); W=(240,240,245); GR=(120,220,140); R=(240,120,120)
def plate(fn,title,lines,draw_compass=False):
    im=Image.new("RGB",(1200,1500),(18,22,48)); d=ImageDraw.Draw(im)
    d.rectangle([30,30,1170,1470],outline=G,width=4)
    d.text((600,90),title,font=F(36,True),fill=G,anchor="mm")
    if draw_compass:
        cx,cy,r=600,430,230
        d.ellipse([cx-r,cy-r,cx+r,cy+r],outline=G,width=3)
        for i in range(8):
            a=math.radians(i*45-90); x,y=cx+r*math.cos(a),cy+r*math.sin(a)
            d.line([cx,cy,x,y],fill=W,width=3)
            d.ellipse([x-10,y-10,x+10,y+10],fill=G)
        for t,dx,dy in [("12/N",0,-r-35),("3/E",r+45,0),("6/S",0,r+35),("9/W",-r-45,0)]:
            d.text((cx+dx,cy+dy),t,font=F(28,True),fill=GR,anchor="mm")
        y=760
    else:
        y=195
    for t,c,b in lines:
        d.text((600,y),t,font=F(26,b),fill=c,anchor="mm"); y+=56
    d.text((600,1410),"All Rights Reserved without Prejudice. | Flagpole reserved",font=F(22),fill=(180,180,200),anchor="mm")
    im.save(os.path.join(BASE,"plates",fn))
plate("PLATE-I-THE-SEATS.png","VEGVISIR COMPASS-TIME — SEATS",[
 ("way-shower stave VERIFIED, Huld 1860",GR,True),("Viking compass FAILS: 800 yrs late",R,True),
 ("instrument FAILS: charm, no needle",R,True),("8 arms, unequal terminations VERIFIED",GR,True),
 ("overlay geometry exact, solar seat inverts",G,True),("noon sun SOUTH, clock 12 = North",W,False),
 ("sundial joins direction + time by shadow",GR,True),("house POC tolerance 1.35 min PASS",W,False),
 ("center rose Feminine Divine DESCRIBED",G,True),("transcript NOT-SEATED, lift named",R,False)],draw_compass=True)
plate("PLATE-II-TABVLA.png","TABVLA — VEGVISIR SEATS",[
 ("TIME 47 exact, 47 Trinity seat",GR,True),("VEGVISIR 111",W,True),
 ("COMPASS 86 = TRIANGLE = HEPTAGON",W,True),("NORTH 75 = FEMININE 75",GR,True),
 ("EAST 45 = HULD 45",W,True),("WEST 67 = STAVE 67",W,True),
 ("ROSE 57 = TABULA 57, TABVLA 58",G,True),("CIRCLE 50 flank of 51",W,False),
 ("SEBASTIAN 90 flank of 91",W,False),("no 51/56/65/76/91/93 exact",R,True),
 ("flanks never rounded",R,True)])
json.dump({"seats":seats,"verdicts":{"VERIFIED":5,"PARTED":4,"DESCRIBED":2,"NOT-SEATED":1,"FAILS":2},
"sources":["https://en.wikipedia.org/wiki/Vegv%C3%ADsir","https://thewitchindex.com/vegvisir-the-true-history-of-the-icelandic-wayfinder/","https://en.wikipedia.org/wiki/Sidereal_compass_rose","https://www.facebook.com/reel/1195808553025146/"]},
open(os.path.join(BASE,"audit.json"),"w"),indent=1)
from fpdf import FPDF
pdf=FPDF(); pdf.set_auto_page_break(True,20)
md=open(os.path.join(BASE,"THE-VEGVISIR-COMPASS-TIME-DEEP-DIVE-MAGVS.md")).read()
for chunk in [md[i:i+3800] for i in range(0,len(md),3800)]:
    pdf.add_page(); pdf.set_font("helvetica",size=10)
    pdf.multi_cell(0,5,chunk.encode("latin-1","replace").decode("latin-1"),new_x="LMARGIN",new_y="NEXT")
pdf.output(os.path.join(BASE,"THE-VEGVISIR-COMPASS-TIME-DEEP-DIVE-MAGVS.pdf"))
print("built")
