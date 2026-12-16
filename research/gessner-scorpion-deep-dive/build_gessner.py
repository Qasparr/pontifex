# 93 — Scientific Illuminism. Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)
# MECHANISM: plates + Teacher PDF, Vestigator recompute-or-refuse. DOCTRINE: reasoning inline, tiers printed, flanks never rounded.
import json, os
from PIL import Image, ImageDraw, ImageFont
BASE=os.path.expanduser("~/workspace/pontifex/research/gessner-scorpion-deep-dive")
def w(s): return sum(ord(c)-64 for c in s if c.isalpha())
seats={"LIBELLVS":93,"LIBELLUS":92,"ANIMALIVM":94,"ANIMALIUM":93,"STING":69,"VENOM":69,"REMEDY":70,"INSECT":70,"SCORPION":109,"PAIN":40,"DONKEY":74,"GESSNER":87,"SCORPIO":95,"CONRAD":55,"HISTORIA":99,"TRANSFER":101}
for k,v in seats.items(): assert w(k)==v,(k,w(k),v)
assert w("STING")+w("PAIN")==w("SCORPION")
print("Vestigator",len(seats)+1,"seats exact")
F=lambda s,b=False: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf"%("-Bold" if b else ""),s)
def plate(fn,title,lines):
    im=Image.new("RGB",(1200,1500),(24,16,48)); d=ImageDraw.Draw(im)
    d.rectangle([30,30,1170,1470],outline=(212,175,55),width=4)
    d.text((600,90),title,font=F(44,True),fill=(212,175,55),anchor="mm")
    y=200
    for t,c,b in lines:
        d.text((600,y),t,font=F(30,b),fill=c,anchor="mm"); y+=62
    d.text((600,1410),"All Rights Reserved without Prejudice. | Flagpole reserved",font=F(22),fill=(180,180,200),anchor="mm")
    im.save(os.path.join(BASE,"plates",fn))
G=(212,175,55); W=(240,240,245); GR=(120,220,140); R=(240,120,120)
plate("PLATE-I-THE-SEATS.png","DE SCORPIONE — THE SEATS",[
 ("Gessner (1516-1565), Zurich",W,True),("1587 libellus: posthumous, 11 leaves",W,False),
 ("edited Caspar Wolf from notes",W,False),("appended to Carron's snakes volume",W,False),
 ("",W,False),("TRANSFER TO THE ASS — VERIFIED belief",GR,True),
 ("Pliny NH 28.42 / Geoponica",W,False),("whisper: Scorpio percussit me",W,False),
 ("FAILS as medicine",R,True),("",W,False),
 ("'best remedy' = caption, not source",R,False),("silver ring: Diophanes, not Galen seated",W,False),
 ("page 51: FAILS libellus foliation",R,False),("Learning Latin: sundial seat 2026-12-14",G,False)])
plate("PLATE-II-TABVLA.png","TABVLA — THE CROSSING",[
 ("LIBELLVS 93 exact",GR,True),("V carries it ONTO 93 (92->93)",W,False),
 ("ANIMALIVM 94 flank",W,False),("V carries it OFF 93 (93->94)",W,False),
 ("one lands, one leaves: 93/94 straddle",G,True),("",W,False),
 ("STING 69 = VENOM 69",W,True),("REMEDY 70 = INSECT 70",W,True),
 ("STING + PAIN = SCORPION 109",GR,True),("",W,False),
 ("DONKEY 74 (76-2)  CONRAD 55 (51+4)",W,False),
 ("GESSNER 87 / SCORPIO 95 mirror 91",W,False),
 ("51/76/91: no exact hit, printed honest",R,False)])
json.dump({"seats":seats,"verdicts":{"VERIFIED":6,"PARTED":4,"DESCRIBED":2,"NOT-SEATED":3,"FAILS":2}},open(os.path.join(BASE,"audit.json"),"w"),indent=1)
# PDF
from fpdf import FPDF
pdf=FPDF(); pdf.set_auto_page_break(True,20)
md=open(os.path.join(BASE,"THE-GESSNER-SCORPION-DEEP-DIVE-MAGVS.md")).read()
for chunk in [md[i:i+3800] for i in range(0,len(md),3800)]:
    pdf.add_page(); pdf.set_font("helvetica",size=10)
    pdf.multi_cell(0,5,chunk.encode("latin-1","replace").decode("latin-1"))
pdf.output(os.path.join(BASE,"THE-GESSNER-SCORPION-DEEP-DIVE-MAGVS.pdf"))
print("built")
