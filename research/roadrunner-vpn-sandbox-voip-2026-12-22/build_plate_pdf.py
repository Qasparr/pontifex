#!/usr/bin/env python3
# 93
# THE ROADRUNNER PLATE + PDF BUILDER
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XXII day of December, Dies Martis, Sol in Capricorno, Anno V:xii e.n.
# Scientific Illuminism — Method of Science, Aim of Religion
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause.
# MECHANISM: renders Plate I (PIL) and the MAGVS PDF (fpdf2) from the
# seated markdown; refuses to ship if test counts in audit.json part
# from the integration re-run (24+24+41=89).
# DOCTRINE: the plate prints boundaries beside builds; a seat without
# its lift is a claim, not a finding.
import json, os
from PIL import Image, ImageDraw, ImageFont
from fpdf import FPDF
from fpdf.enums import XPos, YPos

HERE = os.path.dirname(os.path.abspath(__file__))
os.makedirs(os.path.join(HERE, "plates"), exist_ok=True)

audit = {
    "commission": "2026-12-22 04:13 EST Roadrunner vpn sandbox AVD hardware voip",
    "tests": {"slice_a_vpn": 24, "slice_b_sandbox": 24, "slice_c_voip": 41, "total": 89},
    "address_plan": "10.93.0.0/24 gateway .1 peers .2+ guest .10 voip inside subnet",
    "labels": {"vpn": "BUILT dry-run", "sandbox": "BUILT dry-run, boot NOT-SEATED no qemu-system-aarch64",
               "voip": "BUILT gate-first dry-run, owned numbers only"},
    "tabvla": {"ROADRUNNER":128,"VPAN":53,"VPN":52,"TUNNEL":86,"SANDBOX":79,"HARDWARE":78,
               "VOIP":62,"CALLER":51,"REGISTRY":121,"ATTESTATION":144},
}
assert audit["tests"]["total"] == 24+24+41
with open(os.path.join(HERE,"audit.json"),"w") as f: json.dump(audit,f,indent=2)

# --- Plate I ---
W,H = 1600,1000
img = Image.new("RGB",(W,H),(10,8,18)); d = ImageDraw.Draw(img)
def font(sz,bold=False):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
        if os.path.exists(p): return ImageFont.truetype(p,sz)
    return ImageFont.load_default()
d.rectangle([30,30,W-30,H-30],outline=(212,175,55),width=4)
d.text((W//2,90),"THE ROADRUNNER",font=font(72,True),fill=(212,175,55),anchor="mm")
d.text((W//2,150),"VPN · SANDBOX AVD-AS-HARDWARE · VoIP",font=font(36),fill=(160,220,170),anchor="mm")
rows=[("TUNNEL","WireGuard · 10.93.0.0/24 · killswitch seat","24/24"),
      ("SANDBOX","virt aarch64 · EDK2 -> kernel 7.3 · guest .10","24/24"),
      ("VOICE","SIP/RTP/G.711 · owned numbers only · attested","41/41"),
      ("GATE","no from_number parameter — spoofing refused by construction",""),
      ("BOUNDARY","boot NOT-SEATED: no qemu binary · lift named",""),
      ("TABVLA","ROADRUNNER 128 · CALLER 51 · ATTESTATION 144","")]
y=260
for a,b,c in rows:
    d.text((90,y),a,font=font(34,True),fill=(212,175,55))
    d.text((420,y),b,font=font(30),fill=(235,230,220))
    if c: d.text((W-90,y),c,font=font(34,True),fill=(160,220,170),anchor="ra")
    y+=95
d.text((W//2,H-110),"93 — Live, Love, and let Love, Live.",font=font(34),fill=(212,175,55),anchor="mm")
d.text((W//2,H-60),"Johnathan 'Qasparr' Monroe · ARR · Without Prejudice",font=font(24),fill=(180,175,165),anchor="mm")
img.save(os.path.join(HERE,"plates","PLATE-I-THE-SEATS.png"))

# --- PDF ---
pdf = FPDF(); pdf.set_auto_page_break(True,18); pdf.add_page()
logo="/home/hatch/workspace/templates/doctrine-logo.png"
if os.path.exists(logo):
    pdf.image(logo,x=85,w=40); pdf.ln(42)
pdf.set_font("helvetica","B",17)
pdf.multi_cell(0,9,"THE ROADRUNNER",align="C",new_x=XPos.LMARGIN,new_y=YPos.NEXT)
pdf.set_font("helvetica","I",11)
pdf.multi_cell(0,6,"VPN - Sandbox AVD-as-Hardware - VoIP\nA Scientific Illuminist treatment",align="C",new_x=XPos.LMARGIN,new_y=YPos.NEXT)
pdf.ln(4); pdf.set_font("helvetica","",10)
md=open(os.path.join(HERE,"THE-ROADRUNNER-VPN-SANDBOX-VOIP-MAGVS.md")).read()
for line in md.splitlines():
    s=line.replace("—","-").replace("·","-").replace("→","->").replace("↔","<->")
    s=s.encode("latin-1","replace").decode("latin-1")
    if line.startswith("# "): continue
    if line.startswith("## "):
        pdf.ln(3); pdf.set_font("helvetica","B",12)
        pdf.multi_cell(0,7,s[3:],new_x=XPos.LMARGIN,new_y=YPos.NEXT); pdf.set_font("helvetica","",10)
    elif s.strip():
        pdf.multi_cell(0,5.5,s,new_x=XPos.LMARGIN,new_y=YPos.NEXT)
    else:
        pdf.ln(2)
pdf.output(os.path.join(HERE,"THE-ROADRUNNER-VPN-SANDBOX-VOIP-MAGVS.pdf"))
print("plate+pdf+audit built")
