# 93 — Live, Love, and let Love, Live.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe, ARR, Without Prejudice.
# Scientific Illuminism. MECHANISM: recompute weighings, render PDF+plate.
# DOCTRINE: reasoning rides with assignment; partings printed, never vanished.
import json
words=["PAYMENT","CONTRACT","COVENANT","PROMISE","ACCORD","FAITH","DEBT","CASH","TENDER","LEDGER","ACCOUNT","NOVATION","LEGAL","PROMISSORY","NOTE"]
w={x:sum(ord(c)-64 for c in x) for x in words}
assert w["PAYMENT"]==w["CONTRACT"]==94 and w["TENDER"]==66 and w["NOVATION"]==110
json.dump({"weighings":w,"verdicts":{"VERIFIED":8,"PARTED":2,"FAILS":2},
"checklist":["taken vs tendered","suspension vs discharge","bank exception 3-310(a)","accord obtained payment 3-311"]},
open("audit.json","w"),indent=2)
from fpdf import FPDF
from fpdf.enums import XPos,YPos
pdf=FPDF(); pdf.set_auto_page_break(True,18); pdf.add_page()
try:
    pdf.image("/home/hatch/workspace/templates/doctrine-logo.png",x=85,w=40); pdf.ln(42)
except Exception: pass
for ln in open("THE-PROMISSORY-NOTE-NOT-PAYMENT-MAGVS.md").read().splitlines():
    t=ln.encode("latin-1","replace").decode("latin-1")
    pdf.set_font("helvetica","B",15) if ln.startswith("# ") else pdf.set_font("helvetica","B",12) if ln.startswith("##") else pdf.set_font("helvetica",size=10)
    pdf.multi_cell(0,5,t,new_x=XPos.LMARGIN,new_y=YPos.NEXT)
for i in range(1,pdf.pages_count+1):
    pdf.page=i; pdf.set_y(-15); pdf.set_font("helvetica",size=7)
    pdf.cell(0,5,f"- {i} of {pdf.pages_count} - | All Rights Reserved, Without Prejudice | Flagpole reserved",align="C")
pdf.output("THE-PROMISSORY-NOTE-NOT-PAYMENT-MAGVS.pdf")
from PIL import Image,ImageDraw,ImageFont
im=Image.new("RGB",(1600,1000),(12,10,24)); d=ImageDraw.Draw(im)
f=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",54)
s=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",34)
d.text((80,70),"THE NOTE IS NOT PAYMENT",fill=(212,175,55),font=f)
rows=["Downey v Hicks 1853: never payment","unless special agreement","UCC 3-310(b): suspension, not discharge","Beall 1911: but a promise to pay","Goff: bonded note pays no tax","PAYMENT 94 = CONTRACT 94","ACCORD 44 = FAITH 44","TENDER 66 - LEDGER 51","93 - Live, Love, and let Love, Live."]
y=200
for r in rows: d.text((80,y),r,fill=(240,235,220),font=s); y+=78
im.save("plates/PLATE-I-THE-RULINGS.png")
print("pages",pdf.pages_count,w)
# Method of Science. Aim of Religion.
