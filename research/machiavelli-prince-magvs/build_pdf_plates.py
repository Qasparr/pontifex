#!/usr/bin/env python3
# 93 - build Prince MAGVS PDF + plates. Authorship: Johnathan 'Qasparr' Monroe, ARR/WP.
# Method of Science, Aim of Religion. EE-ARR-FR 1.2.
import json, pathlib
from PIL import Image, ImageDraw, ImageFont
from fpdf import FPDF
from fpdf.enums import XPos, YPos
B=pathlib.Path(__file__).parent; A=json.loads((B/'audit.json').read_text())
def font(sz,bold=False):
    for p in [f"/usr/share/fonts/truetype/dejavu/DejaVuSans{'-Bold' if bold else ''}.ttf"]:
        try: return ImageFont.truetype(p,sz)
        except: pass
    return ImageFont.load_default()
def plate(path,title,lines):
    im=Image.new('RGB',(1600,1000),(12,10,24)); d=ImageDraw.Draw(im)
    d.rectangle([30,30,1570,970],outline=(212,175,55),width=4)
    d.text((80,70),title,font=font(54,True),fill=(212,175,55))
    y=180
    for ln in lines:
        d.text((80,y),ln,font=font(36),fill=(240,235,220)); y+=58
    d.text((80,910),"93 - Live, Love, and let Love, Live.",font=font(30),fill=(120,200,140))
    im.save(path)
it,en=A['italian'],A['english']
plate(B/'plates/PLATE-I-THE-SEATS.png',"THE PRINCE - ABC AUDIT",[
 f"Italian: {it['notes']:,} notes · E modal {it['modal_share']*100:.2f}% · 26/26 chapters",
 f"  TVD {it['tvd']} · musical candidates {it['musical_candidates']:,} · COMPOSITION BUILT",
 f"English: {en['notes']:,} notes · E modal {en['modal_share']*100:.2f}% · 26/26 chapters",
 f"  TVD {en['tvd']} under 0.05 floor · COMPOSITION UNBUILT",
 "The tune is in the mother tongue;",
 "translation damps it below the floor.",
 "VIRTV 91 · FORTVNA 96 · PRINCE 65 · ARMS 51"])
plate(B/'plates/PLATE-II-TABVLA.png',"TABVLA - THE PRINCE",[
 "VIRTV 91 = YAHVVEH = DETROIT = LIBERTY",
 "FORTVNA 96 = KNOWLEDGE = RHETORIC",
 "PRINCIPE 90 · one short of VIRTV",
 "ARMS 51 = LEONE 51 = CESARE 51",
 "POWER 77 · FAITH 44 · PROPRIE 97",
 "MACHIAVELLI 95 = FORTUNA = NECESSITA",
 "Ends justify means: FAILS as quotation"])
class PDF(FPDF):
    def footer(self):
        self.set_y(-15); self.set_font('helvetica','',8)
        self.cell(0,10,f"- {self.page_no()} of {{nb}} - | All Rights Reserved, Without Prejudice | Flagpole of Claim and Coinage reserved",align='C')
pdf=PDF(); pdf.set_auto_page_break(True,20); pdf.add_page()
try: pdf.image(str(pathlib.Path.home()/'workspace/templates/doctrine-logo.png'),x=85,w=40); pdf.ln(42)
except: pass
md=(B/'THE-PRINCE-MAGVS-TEACHERS-REVISION.md').read_text()
for line in md.splitlines():
    s=line.replace('**','').replace('#','').strip()
    if not s: pdf.ln(3); continue
    pdf.set_font('helvetica','B' if line.startswith('#') else '',13 if line.startswith('# ') else 10)
    pdf.multi_cell(0,6,s.encode('latin-1','replace').decode('latin-1'),new_x=XPos.LMARGIN,new_y=YPos.NEXT)
pdf.output(str(B/'THE-PRINCE-MAGVS-TEACHERS-REVISION.pdf'))
print("built",pdf.pages_count)
