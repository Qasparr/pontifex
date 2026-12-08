#!/usr/bin/env python3
# THE SHAMS AL-MA'ARIF AUDIT — Teacher's Revision MAGVS PDF builder (fpdf2).
# House rule: every multi_cell passes new_x=XPos.LMARGIN, new_y=YPos.NEXT.
# Assembles: Agent A audit + Agent B Pontifex/ABC (read verbatim from the
# audit folder when present; an absent sibling prints as a GAP, never invented),
# Agent C Tabvla tables + Vestigator summary, plates embedded.
import os, re, sys
sys.path.insert(0, os.path.expanduser("~/.local/lib/python3.12/site-packages"))
from fpdf import FPDF, XPos, YPos

BASE = os.path.expanduser("~/workspace/pontifex/research/arabic-scriptures-audit/shams-al-maarif")
F66 = os.path.expanduser("~/workspace/pontifex/fonts/lex-stellarrvm-family-66")
SHELF = os.path.expanduser("~/workspace/pontifex/fonts/lex-stellarrvm")
LOGO = os.path.expanduser("~/workspace/templates/doctrine-logo.png")
OUT1 = os.path.expanduser("~/workspace/your_files/THE-SHAMS-AL-MAARIF-AUDIT-MAGVS.pdf")
OUT2 = os.path.join(BASE, "THE-SHAMS-AL-MAARIF-AUDIT-MAGVS.pdf")
PURPLE=(0x4B,0x00,0x82); GOLD=(0x8A,0x6D,0x00); BLACK=(0x1A,0x1A,0x1A); GREY=(0x55,0x55,0x55)

DATE_LINE = ("Sol in 16° 37' Sagittarius (256° 37' ecliptical), Luna in 13° 01' "
             "Sagittarius (253° 01' ecliptical), dies Martis, Moon 10 / Day 12 of 28, "
             "Anno V:xii e.n.")

class Doc(FPDF):
    def footer(self):
        self.set_y(-14); self.set_font("fam","",8); self.set_text_color(*GREY)
        self.cell(0,8,f"— {self.page_no()} of {{nb}} — | All Rights Reserved, Without Prejudice | Flagpole of Claim and Coinage reserved",align="C")

pdf = Doc("P","mm","Letter"); pdf.set_auto_page_break(True,margin=18); pdf.set_margins(20,18,20)
pdf.add_font("fam","",os.path.join(F66,"LexStellarrvm.ttf"))
pdf.add_font("fam","B",os.path.join(SHELF,"LexStellarrvm-SerifBold.ttf"))
pdf.add_font("fam","I",os.path.join(SHELF,"LexStellarrvm-Oblique.ttf"))
pdf.add_font("ara","",os.path.join(F66,"LexStellarrvm-Arabic.ttf"))
try: pdf.set_text_shaping(True)
except Exception: pass
pdf.add_page(); W = pdf.epw

def para(t,size=10.5,style="",color=BLACK,space=2.2,align="L"):
    pdf.set_font("fam",style,size); pdf.set_text_color(*color)
    pdf.multi_cell(0,5.4,t,new_x=XPos.LMARGIN,new_y=YPos.NEXT,align=align); pdf.ln(space)
def head(t,size=13):
    pdf.ln(2.5); pdf.set_font("fam","B",size); pdf.set_text_color(*PURPLE)
    pdf.multi_cell(0,6.4,t,new_x=XPos.LMARGIN,new_y=YPos.NEXT); pdf.ln(1.2)
def rule():
    pdf.set_draw_color(*PURPLE); pdf.set_line_width(0.4); y=pdf.get_y()
    pdf.line(pdf.l_margin,y,pdf.l_margin+W,y); pdf.ln(3)
def clean(t):
    t = re.sub(r"[*_`#>]", "", t)
    t = t.replace("—","-").replace("–","-").replace("’","'").replace("“",'"').replace("”",'"')
    return t.strip()
def ingest(path, max_lines=1500):
    """Render a sibling markdown file plainly: headings as heads, rest as paras."""
    lines = open(path, encoding="utf-8").read().splitlines()[:max_lines]
    buf=[]
    def flush():
        if buf:
            para(clean(" ".join(buf))); buf.clear()
    for ln in lines:
        s=ln.strip()
        if s.startswith("#"):
            flush(); head(clean(s), 12)
        elif s.startswith("|"):
            flush(); para(clean(s), 8.5, space=1.0)
        elif not s:
            flush()
        else:
            buf.append(s)
    flush()

# ---- Title block ----
if os.path.exists(LOGO):
    pdf.image(LOGO, x=(216-40)/2+0, w=40); pdf.ln(2)
para("THE SHAMS AL-MA'ARIF AUDIT", 20, "B", PURPLE, 1.5, "C")
para("A Scientific Illuminist treatment of Ahmad ibn Ali al-Buni's Shams al-Ma'arif wa Lata'if al-'Awarif - its letter-science, its abjad arithmetic, and its wafq squares, weighed claim by claim", 11, "I", BLACK, 3, "C")
para("Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)", 10.5, "", BLACK, 1.5, "C")
para(DATE_LINE, 10.5, "", BLACK, 1.5, "C")
para("Classification: Enterprise - Educational - Research & Development | Method of Science, Aim of Religion", 10.5, "", BLACK, 1.5, "C")
para("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.", 10.5, "B", PURPLE, 2, "C")
rule()
para("THE FOUR-ELEMENT CONTENT TEST. Inputs: the audit brief (Source 5 of the Arabic Scriptures Audit Program); Agent A's audit, Agent B's Pontifex + ABC, Agent C's tables struck from reached public standards. Processes: claims frozen and weighed in their own courts; every number re-struck independently (Pontifex / Vestigator); plates drawn from the verified tables only. Outputs: this MAGVS volume - audit, bridges, tables, proofing report, plates. Tolerances: a value without a reached source prints NOT REACHED; an absent sibling audit prints as a GAP; no verdict is invented for a missing part.")
para("Standing note on the text itself (DESCRIBED): the Shams al-Ma'arif ('The Sun of Knowledge and the Subtleties of Elevated Things'), attributed to Ahmad ibn Ali al-Buni (d. 622 AH / c. 1225 CE), is the most widely circulated manual of Arabic letter-science ('ilm al-huruf) and wafq construction. This volume audits its system; it does not teach its operations.")

audit_path = os.path.join(BASE,"AUDIT-MAGVS.md")
pont_path  = os.path.join(BASE,"PONTIFEX-ABC.md")
have_a = os.path.exists(audit_path); have_b = os.path.exists(pont_path)

head("I. THE AUDIT (Agent A)")
if have_a: ingest(audit_path)
else: para("GAP - NOT RECEIVED: Agent A's AUDIT-MAGVS.md was not present in the audit folder when this volume was built. The gap is printed, per the commission; no verdict of the missing audit is stated or implied anywhere in this volume. The volume is to be re-struck when the audit lands.")

head("II. PONTIFEX + ABC - THE BRIDGES WEIGHED (Agent B)")
if have_b: ingest(pont_path)
else: para("GAP - NOT RECEIVED: Agent B's PONTIFEX-ABC.md was not present in the audit folder when this volume was built. The gap is printed, per the commission; no bridge verdict of the missing file is stated or implied anywhere in this volume. The volume is to be re-struck when the file lands.")

head("III. TABVLA - THE SEAT TABLES (Agent C)")
ingest(os.path.join(BASE,"TABVLA.md"))

head("IV. VESTIGATOR - THE PROOFING (Agent C, summary)")
vest = os.path.join(BASE,"VESTIGATOR-REPORT.md")
if os.path.exists(vest): ingest(vest)
else: para("GAP: VESTIGATOR-REPORT.md not found at build time.")

head("V. PLATES")
for p, cap in [("PLATE-I-ABJAD-SEAT.png","Plate I - The Abjad Seat Plate (ATTESTED values; the six moving seats marked)."),
               ("PLATE-II-WAFQ-BUDUH.png","Plate II - The Wafq Plate: the Buduh square, Saturn 3x3, all lines 15 (re-verified)."),
               ("PLATE-III-CORRESPONDENCE.png","Plate III - Correspondence Plate (DESCRIBED: the text's system, not house doctrine).")]:
    fp = os.path.join(BASE,"plates",p)
    if os.path.exists(fp):
        if pdf.get_y() > 150: pdf.add_page()
        pdf.image(fp, x=pdf.l_margin, w=W); pdf.ln(2); para(cap, 9.5, "I", GREY, 4, "C")
    else:
        para(f"PLATE GAP: {p} not rendered at build time.")

head("TABLE OF AUTHORITIES (condensed)")
for a in [
 "Wikipedia, 'Abjad numerals' - the Mashriqi and Maghrebi seat tables (reached 2026-12-08).",
 "OpenArabic.org, Abjad Calculator - independent rendering of both orders; basmala 786.",
 "AmalKit, Abjad Calculator - third rendering; Allah 66, Muhammad 92.",
 "Agrippa, Three Books of Occult Philosophy, Bk II ch. 22 (1533) - the seven planetary squares, via aetherforge.one/sigil/method; constants cross-checked at meanings-tarot.com and esorion.com.",
 "John Friend Publishing, 'Buduh Square & the 7 Magic Squares' and 'Lettrism in al-Buni' - the Buduh naming; the fourfold letter classification.",
 "DjinnGuide, 'Planetary Kameas & Seals' - wafq history; al-Buni presenting squares in the Shams al-Ma'arif.",
 "InsightFromLove, 'The Wafq Magic Squares Reading' - wafq al-a'dad, 'the harmonious arrangement of numbers'.",
 "Al-Simiya survey, 'The Esoteric Science of Arabic Letters' (Scribd) - the element cycle: alif fire, ba air, jim water, dal earth.",
 "Qur'an - cited as a tradition-well for the footnotes; where a well had nothing genuine for a section, nothing was drawn.",
 "Black's Law Dictionary, 2nd ed. - for the standing legal sense of audit and attestation used in the Colophon.",
]:
    para("- " + a, 10, "", BLACK, 1.2)

head("FOOTNOTES - THE TRADITIONS AT THE TABLE")
para("Law: an audit, in the Black's sense, is an official examination of accounts - this volume examines the text's accounts (its numbers) and reports what balances and what does not. Scripture: the basmala whose letters total 786 in the Mashriqi order stands at the head of the Qur'an's chapters; the number is the tradition's own checksum, re-struck here and found exact. Hip-hop oral maxim: 'numbers don't lie' - the desk's working form: every number in this volume was made to show its work. Classical: the 3x3 square is China's Lo Shu, Islam's Buduh, and Agrippa's Saturn square - one object under three names, and the agreement of three traditions on one grid is itself a finding. Where a tradition's well was dry for a claim, the dry well is printed in the Tabvla as NOT REACHED rather than padded.")

head("COLOPHON")
para("Generated under the Doctrine, Teacher's Edition format. Tables struck from reached public sources on 2026-12-08 and re-verified arithmetically by the Vestigator pass; plates drawn from the verified tables only. Authorship attributed exclusively to Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Method of Science. Aim of Religion.")
rule()
para("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.", 10.5, "B", PURPLE, 2, "C")
para("All Rights Reserved without Prejudice.", 10.5, "", BLACK, 1, "C")
para("Under the Authority of the Living Man, standing in his Reservation.", 10.5, "", BLACK, 2, "C")
para("93 - Live, Love, and let Love, Live.", 11, "B", PURPLE, 1, "C")

pdf.output(OUT1); pdf.output(OUT2)
print("pages:", pdf.pages_count, "| A:", have_a, "| B:", have_b)
