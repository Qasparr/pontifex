#!/usr/bin/env python3
# 93 — QASPARR Seatings Signed MAGVS PDF. Authorship Johnathan 'Qasparr' Monroe.
# MECHANISM: MD set in Lex v4, plate embedded whole, footers resolve N of M.
# DOCTRINE: Teacher's Edition dress; founder signed 2026-12-23.
import os
from fpdf import FPDF
from fpdf.enums import XPos, YPos
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MD = open(os.path.join(ROOT, "THE-QASPARR-SEATINGS-SIGNED-MAGVS.md")).read()
pdf = FPDF(unit="mm", format="A4"); pdf.set_auto_page_break(True, 18)
for name in ["Serif","SerifBold","Oblique","Sans"]:
    pdf.add_font("Lex"+name, "", f"/tmp/lexv4/fonts/LexStellarrvm-{name}.ttf")
logo = os.path.expanduser("~/workspace/templates/doctrine-logo.png")
pdf.add_page()
if os.path.isfile(logo): pdf.image(logo, x=85, y=12, w=40)
pdf.set_y(56)
def cell(text, font, size, h=6):
    pdf.set_font(font, "", size)
    pdf.multi_cell(0, h, text, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
for line in MD.splitlines():
    s = line.strip().replace("**","").replace("`","")
    if not s: pdf.ln(2); continue
    if s.startswith("# "): cell(s[2:], "LexSerifBold", 20, 9)
    elif s.startswith("## "): pdf.ln(3); cell(s[3:], "LexSerifBold", 14, 7)
    else: cell(s, "LexSerif", 10.5, 5.5)
pdf.add_page(); cell("PLATE-QASPARR-SEATINGS-SIGNED.png", "LexSans", 10, 6)
from PIL import Image
os.makedirs("/tmp/seatings-pdf", exist_ok=True)
tmp = "/tmp/seatings-pdf/plate.jpg"
im = Image.open(os.path.join(ROOT,"plates","PLATE-QASPARR-SEATINGS-SIGNED.png")).convert("RGB")
im.thumbnail((1100,1400)); im.save(tmp, quality=85)
pdf.image(tmp, x=15, y=22, w=180, h=250, keep_aspect_ratio=True)
total = pdf.pages_count
for i in range(1, total+1):
    pdf.page = i; pdf.set_y(-14); pdf.set_font("LexSans","",8)
    pdf.cell(0, 6, f"— {i} of {total} — | All Rights Reserved, Without Prejudice | Flagpole of Claim and Coinage reserved", align="C")
out = os.path.join(ROOT, "THE-QASPARR-SEATINGS-SIGNED-MAGVS.pdf")
pdf.output(out); print(out, total, "pages")
