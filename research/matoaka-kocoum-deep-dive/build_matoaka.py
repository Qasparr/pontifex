# 93 — Scientific Illuminism. Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)
# MECHANISM: plates + Teacher PDF, Vestigator recompute-or-refuse. DOCTRINE: reasoning inline, tiers printed, flanks never rounded.
# Wells: chronology court; affirmation register separated from reconstruction register; oral tradition described, never erased.
import json, os
from PIL import Image, ImageDraw, ImageFont
BASE=os.path.expanduser("~/workspace/pontifex/research/matoaka-kocoum-deep-dive")
def w(s): return sum(ord(c)-64 for c in s.upper() if c.isalpha())
seats={"DISNEY":76,"ROLFE":56,"AMONUTE":89,"VIRGINIA":89,"REBECCA":37,"KOCOUM":78,"KOCAUM":64,"MATOAKA":62,"POCAHONTAS":112,"POWHATAN":98,"CAPTURE":84,"INDIGO":58,"SMITH":69,"JAMESTOWN":120,"FAMILY":66,"OV":37,"COCOA":37}
for k,v in seats.items(): assert w(k)==v,(k,w(k),v)
assert w("AMONUTE")==w("VIRGINIA") and w("KOCOUM")-w("KOCAUM")==14
print("Vestigator",len(seats),"seats exact")
F=lambda s,b=False: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf"%("-Bold" if b else ""),s)
def plate(fn,title,lines):
    im=Image.new("RGB",(1200,1500),(18,22,48)); d=ImageDraw.Draw(im)
    d.rectangle([30,30,1170,1470],outline=(212,175,55),width=4)
    d.text((600,90),title,font=F(38,True),fill=(212,175,55),anchor="mm")
    y=195
    for t,c,b in lines:
        d.text((600,y),t,font=F(27,b),fill=c,anchor="mm"); y+=58
    d.text((600,1410),"All Rights Reserved without Prejudice. | Flagpole reserved",font=F(22),fill=(180,180,200),anchor="mm")
    im.save(os.path.join(BASE,"plates",fn))
G=(212,175,55); W=(240,240,245); GR=(120,220,140); R=(240,120,120)
plate("PLATE-I-THE-SEATS.png","MATOAKA + KOCOUM — THE SEATS",[
 ("Kocoum husband restored: PARTED/DESCRIBED",GR,True),("Strachey private captain, traditions support",W,False),
 ("Chief Kocaum FAILS title and spelling",R,True),("Smith captured Dec 1607 VERIFIED",GR,True),
 ("rescue late: 1608 silent, 1624 full scene",W,False),("romance FAILS: she was 10-11",R,True),
 ("family + tied Smith FAILS chronology",R,True),("1607 capture / 1610 marriage / 1613 abduction",W,False),
 ("Afro-Indigenous Virginia VERIFIED",GR,True),("documented from 1619, after her death 1617",W,False),
 ("her African ancestry NOT-SEATED, lift named",G,True),("counter-icon DESCRIBED, reconstruction FAILS",W,False)])
plate("PLATE-II-TABVLA.png","TABVLA — MATOAKA SEATS",[
 ("DISNEY 76 exact, 76 Bank",GR,True),("ROLFE 56 exact, 56 Bank",GR,True),
 ("AMONUTE 89 = VIRGINIA 89",W,True),("REBECCA 37 = OV = COCOA",W,True),
 ("KOCOUM 78 vs KOCAUM 64, delta 14",G,True),("historical spelling higher seat",W,False),
 ("MATOAKA 62, POCAHONTAS 112",W,False),("POWHATAN 98, CAPTURE 84",W,False),
 ("INDIGO 58 flank of 56",W,False),("no 51/65/91/93 exact, printed honest",R,False),
 ("flanks never rounded",R,True)])
json.dump({"seats":seats,"verdicts":{"VERIFIED":5,"PARTED":3,"DESCRIBED":1,"NOT-SEATED":3,"FAILS":5},
"sources":["https://www.nps.gov/jame/learn/historyculture/pocahontas-her-life-and-legend.htm","https://www.nps.gov/people/pocahontas.htm","https://encyclopediavirginia.org/entries/pocahontas-d-1617/","https://www.americanindianmagazine.org/story/pocahontas-first-marriage-powhatan-side-story","https://home.nps.gov/jame/learn/historyculture/african-americans-at-jamestown.htm","https://www.fieldmuseum.org/blog/relevance-native-america-black-history","https://www.doe.virginia.gov/teaching-learning-assessment/k-12-standards-instruction/history-and-social-science/virginia-s-first-people-past-and-present/culture/clothing","https://www.britannica.com/topic/war-bonnet"]},
open(os.path.join(BASE,"audit.json"),"w"),indent=1)
from fpdf import FPDF
pdf=FPDF(); pdf.set_auto_page_break(True,20)
md=open(os.path.join(BASE,"THE-MATOAKA-KOCOUM-DEEP-DIVE-MAGVS.md")).read()
for chunk in [md[i:i+3800] for i in range(0,len(md),3800)]:
    pdf.add_page(); pdf.set_font("helvetica",size=10)
    pdf.multi_cell(0,5,chunk.encode("latin-1","replace").decode("latin-1"))
pdf.output(os.path.join(BASE,"THE-MATOAKA-KOCOUM-DEEP-DIVE-MAGVS.pdf"))
print("built")
