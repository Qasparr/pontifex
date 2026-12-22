# 93
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XXII day of December, Dies Martis, Sol in Capricorno, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism -- Method of Science, Aim of Religion
# MECHANISM: renders Plate I (PIL) and the MAGVS PDF (fpdf2) from the seated MD.
# DOCTRINE: built is not wired -- outputs are hashed in SEAL-MANIFEST.md and
# the plate is visually checked before announcement.
import os, re, textwrap
from PIL import Image, ImageDraw, ImageFont
from fpdf import FPDF
from fpdf.enums import XPos, YPos

ROOT = os.path.dirname(os.path.abspath(__file__))
os.makedirs(os.path.join(ROOT, "plates"), exist_ok=True)
F = "/usr/share/fonts/truetype/dejavu/"
def font(n, s): return ImageFont.truetype(F + n, s)

# ---------- Plate I ----------
W, H = 1600, 1200
img = Image.new("RGB", (W, H), (10, 8, 18))
d = ImageDraw.Draw(img)
GOLD, PUR, GRN, RED, TXT, MUT = (212,175,55),(150,110,220),(80,200,130),(220,90,90),(235,230,220),(170,165,185)
d.rectangle([18,18,W-18,H-18], outline=GOLD, width=3)
def ctext(y, s, f, fill=TXT):
    w = d.textlength(s, font=f); d.text(((W-w)/2, y), s, font=f, fill=fill)
ctext(40, "PLATE I — BLOCK THE MOUTH, NOT THE VAULT", font("DejaVuSerif-Bold.ttf",40), GOLD)
ctext(95, "Updated to the New Design  •  963 codons × 990 seats  •  House OTA Server", font("DejaVuSans.ttf",24), MUT)
ctext(130, "Johnathan 'Qasparr' Monroe  •  XXII December, Dies Martis, Anno V:xii e.n. (2026 e.v.)", font("DejaVuSans.ttf",20), MUT)

def box(x,y,w,h,title,lines,color):
    d.rounded_rectangle([x,y,x+w,y+h], radius=14, outline=color, width=3, fill=(22,18,36))
    d.text((x+22,y+14), title, font=font("DejaVuSans-Bold.ttf",26), fill=color)
    yy=y+58
    for ln in lines:
        d.text((x+22,yy), ln, font=font("DejaVuSans.ttf",21), fill=TXT); yy+=30

box(50,180,720,330,"MOUTH 77 — BLOCKED, undo-paired",[
 "311 SAY: Push · Bixby Voice · Galaxy Store",
 "611 SEE: Samsung Free · Bixby Vision · Tips",
 "911 FEEL: Customization · Members · Gaming Hub",
 "R03 review: Routines · Game Booster · Cloud",
 "R03 audit-only: Pass · Health · Device Care",
 "R04 advice: data · permissions · battery · chatter",
 "R05 signal: Roadrunner VPN / sandbox / VoIP",
 "Presence UNPROVEN until operator audit"], PUR)
box(830,180,720,330,"VAULT 76 — NEVER TOUCHED",[
 "KeyMint HAL · keystore2 · Gatekeeper · Weaver",
 "TEEGRIS TEE · Knox prefix · warranty fuse unspent",
 "Telephony · IMS · display HALs · boot/storage HALs",
 "Boundary ops: root / unlock / fuse / key export /",
 "  boot-chain bypass / TA sideload — no code path",
 "Crown registers R13–R15 · Crown Stop S-990",
 "GATE 33 · SILENCE 67 · KNOX 64 · SEAL 37 · BLOCK 43",
 "GUARD 51 = FUSE 51 = CODON 51 = LEDGER 51"], GRN)

box(50,540,1500,190,"GATE ORDER — deny first; a later gate never rescues an earlier refusal",[
 "G-01 boundary ops → G-02 never-tier → G-03 allowlist → G-04 identity → G-05 fuse → G-06 manifest → G-07 tier",
 "G-08 presence → G-09 undo pair → G-10 baseline → G-11 Crown Stop S-990 → G-12 triple lock → G-13 undo → G-14 proof",
 "PARTING PRINTED: code road seats SM-A166B/E/M only, SM-S166V refused; founder handset = manual Settings/advice seat,",
 "no desk application, no executor. Lift: founder-ruled strike for SM-S166V dry-run checklist generation in code."], GOLD)

box(50,760,720,260,"OTA — OWN-DEVICE ROAD VERIFIED",[
 "UPDATE 67 · SERVER 87 = MANIFEST 87 · FORCED 51",
 "Manifest in 990 frame · hash-chained · S-990 seal",
 "Staged cohort · A/B inactive slot · rollback floor",
 "Fleet: owned + unlocked/enrolled + house keys",
 "Tests at integration: mouth 63/63 + OTA 47/47 = 110/110"], GRN)
box(830,760,720,260,"OTA BOUNDARY — delivery ≠ trust",[
 "Forced onto locked SM-S166V: FAILS (signing boundary)",
 "FOTA impersonation / MITM: REFUSED by construction",
 "Unowned / unconsented push: REFUSED",
 "Downgrade 91 below floor: refused whole",
 "Lift: ownership + enrolment + founder's own keys"], RED)

ctext(1050,"All Rights Reserved without Prejudice.  Under the Authority of the Living Man, standing in his Reservation.",font("DejaVuSans.ttf",20),MUT)
ctext(1085,"Flagpole of Claim and Coinage reserved  •  Method of Science, Aim of Religion  •  93 — Live, Love, and let Love, Live.",font("DejaVuSans.ttf",20),GOLD)
plate = os.path.join(ROOT,"plates","PLATE-I-BLOCK-MOUTH-NEW-DESIGN.png")
img.save(plate); print("plate", plate, img.size)

# ---------- PDF ----------
md = open(os.path.join(ROOT,"THE-BLOCK-MOUTH-NEW-DESIGN-MAGVS.md"),encoding="utf-8").read()
class PDF(FPDF):
    def footer(self):
        self.set_y(-15); self.set_font("dejavu","",8); self.set_text_color(90,90,90)
        self.cell(0,10,f"— {self.page_no()} of {{nb}} — | All Rights Reserved, Without Prejudice | Flagpole of Claim and Coinage reserved",align="C")
pdf = PDF(); pdf.set_auto_page_break(True,20); pdf.set_margins(18,16,18)
pdf.add_font("dejavu","",F+"DejaVuSerif.ttf"); pdf.add_font("dejavu","B",F+"DejaVuSerif-Bold.ttf")
pdf.add_font("dejavu","I",F+"DejaVuSans.ttf")
pdf.add_page()
logo = os.path.expanduser("~/workspace/templates/doctrine-logo.png")
if os.path.exists(logo):
    pdf.image(logo, x=(210-42)/2, w=42); pdf.ln(46)
for raw in md.splitlines():
    line = raw.strip()
    if line.startswith("!["): continue
    if line in ("---",""): pdf.ln(3); continue
    if line.startswith("# "):
        pdf.set_font("dejavu","B",17); txt=line[2:]
    elif line.startswith("## "):
        pdf.ln(2); pdf.set_font("dejavu","B",13); txt=line[3:]
    elif line.startswith("*Subtitle:*"):
        pdf.set_font("dejavu","I",11); txt="Subtitle: "+line[len("*Subtitle:*"):].strip()
    else:
        pdf.set_font("dejavu","",10.5); txt=line
    txt = txt.replace("**","").replace("`","").replace("*","")
    pdf.multi_cell(0,6,txt,new_x=XPos.LMARGIN,new_y=YPos.NEXT)
out = os.path.join(ROOT,"THE-BLOCK-MOUTH-NEW-DESIGN-MAGVS.pdf")
pdf.output(out); print("pdf", out, pdf.pages_count, "pages")
# 93 — Live, Love, and let Love, Live.
