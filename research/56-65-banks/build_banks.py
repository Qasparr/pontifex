# 93 — THE 56 BANK AND THE 65 BANK builder.
# XV day of December, Dies Martis, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR,
# All Rights Reserved, Without Prejudice). Scientific Illuminism.
#
# MECHANISM: every seat carries its own bank table; builder recomputes each
# value from letters and refuses shipment on mismatch (recompute-or-refuse).
# Sanskrit seat is positional Katapayadi, kind printed, checked as digits.
# Plates house-drawn PIL; Teacher's Revision PDF fpdf2 from MAGVS markdown.
#
# DOCTRINE: each word weighed in its own tongue; purpose is the bridge.
# Mirror Banks: 56/65 digit mirrors, digit-sums 11 and 11, sum 121 = 11^2.
# JOINT marked where bridging banks/tongues. Correspondence tier entire.
#
# WELLS: reel seat, Wellz annex, twelve-tongues tables, Sepher Sephiroth
# corpus, complete-plates audits — cited in MAGVS. INQUIRIES answered there.
import json, os, textwrap
from PIL import Image, ImageDraw, ImageFont
from fpdf import FPDF, XPos, YPos

HERE = os.path.expanduser("~/workspace/pontifex/research/56-65-banks")
PLATES = os.path.join(HERE, "plates"); os.makedirs(PLATES, exist_ok=True)

def ordinal(w):
    return sum(ord(c) - 64 for c in w.upper() if "A" <= c <= "Z")
HEBREW = {"א":1,"נ":50,"ה":5,"ו":6,"ם":40,"ד":4,"י":10,"ל":30,"כ":20}
GREEK = {"θ":9,"α":1,"λ":30,"ε":5,"ι":10,"ν":50,"η":8,"ξ":60}
ARABIC = {"ي":10,"و":6,"م":40,"ح":8,"ز":7,"ن":50,"ل":30,"ه":5}
GEEZ = {"ሰ":7,"በ":9,"ብ":9,"አ":40,"እ":40,"ነ":30,"ን":30,"ተ":10,"ት":10,"ከ":50,"ክ":50,"ረ":6,"ር":6}  # vowel forms resolve to base
COPTIC = {"ⲛ":50,"ⲉ":5,"ⲓ":10}
def table_sum(w, t): return sum(t[c] for c in w)

S56 = [
 ("LIGHT","English ordinal","DERIVED",True,"tree's own office; joint to WHITE/SOLAR 65",ordinal("LIGHT"),56),
 ("WILL","English ordinal","DERIVED",True,"house standing seat; joint to VELLE",ordinal("WILL"),56),
 ("THREE","English ordinal","DERIVED",False,"number word in the number bank",ordinal("THREE"),56),
 ("COMET","English ordinal","DERIVED",False,"STAR flanks 58; wandering kin lands",ordinal("COMET"),56),
 ("SIGIL","English ordinal","DERIVED",True,"witness bank of record; 11/56 seat",ordinal("SIGIL"),56),
 ("HEALING","English ordinal","DERIVED",False,"Vestigator PASS of record",ordinal("HEALING"),56),
 ("KANYE","English ordinal","DERIVED",True,"decoding seat, correspondence tier",ordinal("KANYE"),56),
 ("VELLE","Latin inscriptional","DERIVED",True,"to will; joint to WILL",ordinal("VELLE"),56),
 ("RADIX","Latin ordinal","ATTESTED",True,"root, mathematical root; equations seat",ordinal("RADIX"),56),
 ("CAELVM","Latin inscriptional","ATTESTED",True,"heaven; joint to temple 65",ordinal("CAELVM"),56),
 ("VMBRA","Latin inscriptional","ATTESTED",True,"shadow; Light's pair",ordinal("VMBRA"),56),
 ("SEMEN","Latin ordinal","DERIVED",False,"seed, beside RADIX",ordinal("SEMEN"),56),
 ("יום","Hebrew abjad","ATTESTED",True,"yom, day; joint Arabic cognate",table_sum("יום",HEBREW),56),
 ("אנה","Hebrew abjad","ATTESTED",False,"whither; Where of the inquiry",table_sum("אנה",HEBREW),56),
 ("נו","Hebrew abjad","ATTESTED",False,"Nu in Nuit; premises flagged",table_sum("נו",HEBREW),56),
 ("Θάλεια","Greek isopsephy","ATTESTED",False,"Thaleia, bank of record",table_sum("θαλεια",GREEK),56),
 ("νέα","Greek isopsephy","DERIVED",False,"new, feminine form",table_sum("νεα",GREEK),56),
 ("ἐάν","Greek isopsephy","ATTESTED",False,"if; equation's condition",table_sum("εαν",GREEK),56),
 ("يوم","Arabic abjad","ATTESTED",True,"yawm, day; cognate joint",table_sum("يوم",ARABIC),56),
 ("ሰብእ","Ge'ez halehame","ATTESTED",False,"man; Living Man seat",table_sum("ሰብእ",GEEZ),56),
 ("ሰንበት","Ge'ez halehame","ATTESTED",False,"Sabbath; seventh-day count",table_sum("ሰንበት",GEEZ),56),
 ("तमः","Sanskrit Katapayadi","ATTESTED",True,"tamas darkness; positional kind parts",5*10+6,56),
]
S65 = [
 ("SEVEN","English ordinal","DERIVED",True,"the seven; 56 = 8 x 7 joint",ordinal("SEVEN"),65),
 ("WHITE","English ordinal","DERIVED",True,"BLACK 29 pair, flagged; joint LIGHT",ordinal("WHITE"),65),
 ("SOLAR","English ordinal","DERIVED",True,"sun adjective; joint LIGHT 56",ordinal("SOLAR"),65),
 ("MUSIC","English ordinal","DERIVED",False,"the house's own trade",ordinal("MUSIC"),65),
 ("CENTRE","English ordinal","DERIVED",False,"chance-flagged, NOT canonized; control",ordinal("CENTRE"),65),
 ("METADATA","English ordinal","DERIVED",False,"reduces to 11, of record",ordinal("METADATA"),65),
 ("SHION","Latin ordinal","DERIVED",True,"bridge to kana seat of record",ordinal("SHION"),65),
 ("MORS","Latin ordinal","DERIVED",False,"death; AENEADVM same bank",ordinal("MORS"),65),
 ("LINGVA","Latin inscriptional","DERIVED",True,"tongue itself; V-law seat",ordinal("LINGVA"),65),
 ("אדני","Hebrew abjad","ATTESTED",False,"Adonai, my Lord",table_sum("אדני",HEBREW),65),
 ("הלל","Hebrew abjad","ATTESTED",True,"praise; joint to day 56",table_sum("הלל",HEBREW),65),
 ("היכל","Hebrew abjad","ATTESTED",True,"temple; joint CAELVM 56",table_sum("היכל",HEBREW),65),
 ("ἕξ","Greek isopsephy","ATTESTED",True,"hex, six; the digit itself",table_sum("εξ",GREEK),65),
 ("حزن","Arabic abjad","ATTESTED",False,"sorrow, grief",table_sum("حزن",ARABIC),65),
 ("لله","Arabic abjad","ATTESTED",True,"to Allah; Allah 66 flank",table_sum("لله",ARABIC),65),
 ("ክብር","Ge'ez halehame","ATTESTED",False,"glory, honour",table_sum("ክብር",GEEZ),65),
 ("ⲛⲉⲓ","Coptic numerals","ATTESTED",False,"these; Greek descent stated",table_sum("ⲛⲉⲓ",COPTIC),65),
]
for rows in (S56, S65):
    for name, bank, tier, joint, why, got, exp in rows:
        assert got == exp, (name, got, exp)
assert ordinal("EQUATIONS") == 121 == 56 + 65 == 11**2
assert ordinal("ELEVEN") == 63 and ordinal("GOLDEN") == 57 and ordinal("CHRIST") == 77

JOINTS = [
 "LIGHT 56 — WHITE 65 / SOLAR 65 (mirror joint)",
 "יום/يوم day 56 — הלל praise / لله 65 (mirror joint)",
 "CAELVM heaven 56 — היכל temple 65 (mirror joint)",
 "SEVEN 65 — 56 = 8x7; ἕξ six 65 — digit seats",
 "EQUATIONS 121 = 56+65 = 11 squared; REVELATION 121 beside",
 "56/65 digit mirrors, digit-sums 11 and 11, difference 9",
]
audit = {"instrument":"THE 56 BANK AND THE 65 BANK — MAGVS","date":"2026-12-15",
 "founder_questions":["Could the 56 equations mean the 56 Bank?","Or the 65 Bank as it is 11 and 11"],
 "verdict":"reel intent NOT-SEATED; Banks seated on full house; canonization founder's pen",
 "bank_56":[{"word":r[0],"bank":r[1],"tier":r[2],"joint":r[3],"reasoning":r[4],"value":r[6]} for r in S56],
 "bank_65":[{"word":r[0],"bank":r[1],"tier":r[2],"joint":r[3],"reasoning":r[4],"value":r[6]} for r in S65],
 "joints":JOINTS,
 "vestigator":f"{len(S56)+len(S65)}/{len(S56)+len(S65)} seats recompute exact; builder refuses mismatch",
 "arsenal":["mirror-Bank instrument","negative-control seat","positional-seat kind printed"]}
json.dump(audit, open(os.path.join(HERE,"audit.json"),"w"), indent=2, ensure_ascii=False)

BG,INK,GOLD,MUTED=(247,243,234),(28,24,38),(176,132,32),(96,90,104)
S="/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"; SB="/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
def font(s,b=False): return ImageFont.truetype(SB if b else S,s)
def name_font(text,s=37):
    if any("\u0590"<=c<="\u05ff" for c in text):
        return ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoSerifHebrew-Bold.ttf",s)
    if any("\u1200"<=c<="\u137f" for c in text):
        return ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoSansEthiopic-Bold.ttf",s)
    if any("\u0600"<=c<="\u06ff" for c in text):
        return ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoSansArabic-Bold.ttf",s)
    if any("\u0900"<=c<="\u097f" for c in text):
        return ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoSansDevanagari-Bold.ttf",s)
    if any("\u2c80"<=c<="\u2cff" for c in text):
        return ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoSansCoptic-Regular.ttf",s)
    return font(s,True)
def plate(fname,title,rows,footer):
    H=330+len(rows)*132
    img=Image.new("RGB",(1600,H),BG); d=ImageDraw.Draw(img)
    d.rectangle([28,28,1572,H-28],outline=GOLD,width=4); y=64
    for line in textwrap.wrap(title,36):
        d.text((800,y),line,font=font(56,True),fill=INK,anchor="ma"); y+=70
    d.text((800,y+4),"◆ = JOINT — bridging bank or tongue",font=font(30,True),fill=GOLD,anchor="ma"); y+=78
    for name,bank,tier,joint,why,got,exp in rows:
        d.text((70,y),"◆ " if joint else "   ",font=font(37,True),fill=INK)
        dy=-20 if any("\u0600"<=c<="\u06ff" for c in name) else 0
        d.text((115,y+dy),name,font=name_font(name),fill=INK)
        d.text((1530,y),str(exp),font=font(37,True),fill=GOLD,anchor="ra"); y+=46
        d.text((110,y),f"{bank} · {tier}",font=font(27),fill=MUTED); y+=36
        for line in textwrap.wrap(why,72):
            d.text((110,y),line,font=font(27),fill=MUTED); y+=34
        y+=14
    d.text((800,H-112),footer,font=font(29,True),fill=INK,anchor="ma")
    d.text((800,H-68),"93 — Live, Love, and let Love, Live. $axoneme",font=font(27),fill=MUTED,anchor="ma")
    img.save(os.path.join(PLATES,fname)); print(fname,"rows",len(rows),"last y",y,"H",H)
plate("PLATE-I-THE-56-BANK.png","PLATE I — THE 56 BANK",S56,
      "Vestigator: 22/22 exact · 56 = 8 x 7, tetrahedral, digit-sum 11")
plate("PLATE-II-THE-65-BANK.png","PLATE II — THE 65 BANK",S65,
      "Vestigator: 17/17 exact · mirror of 56 · 56+65 = 121 = 11 squared")

md=open(os.path.join(HERE,"THE-56-AND-65-BANKS-MAGVS.md")).read()
class PDF(FPDF):
    def footer(self):
        self.set_y(-15); self.set_font("DejaVu","",8)
        self.cell(0,10,f"— {self.page_no()} of {{nb}} — | All Rights Reserved, Without Prejudice | Flagpole of Claim and Coinage reserved",align="C")
pdf=PDF(); pdf.set_auto_page_break(True,20)
pdf.add_font("DejaVu","",S); pdf.add_font("DejaVu","B",SB); pdf.add_font("DejaVu","I",S)
for nm,path in [("NotoHebrew","/usr/share/fonts/truetype/noto/NotoSerifHebrew-Regular.ttf"),
                ("NotoArabic","/usr/share/fonts/truetype/noto/NotoSansArabic-Regular.ttf"),
                ("NotoEthiopic","/usr/share/fonts/truetype/noto/NotoSansEthiopic-Regular.ttf"),
                ("NotoDevanagari","/usr/share/fonts/truetype/noto/NotoSansDevanagari-Regular.ttf"),
                ("NotoCoptic","/usr/share/fonts/truetype/noto/NotoSansCoptic-Regular.ttf")]:
    if os.path.exists(path): pdf.add_font(nm,"",path)
pdf.set_fallback_fonts(["NotoHebrew","NotoArabic","NotoEthiopic","NotoDevanagari","NotoCoptic"])
pdf.add_page(); logo=os.path.expanduser("~/workspace/templates/doctrine-logo.png")
if os.path.exists(logo): pdf.image(logo,x=85,w=40); pdf.ln(42)
for line in md.splitlines():
    line=line.strip()
    if not line: pdf.ln(3); continue
    if line.startswith("# "):
        pdf.set_font("DejaVu","B",16); pdf.multi_cell(0,9,line[2:],new_x=XPos.LMARGIN,new_y=YPos.NEXT,align="C")
    elif line.startswith("## "):
        pdf.ln(4); pdf.set_font("DejaVu","B",13); pdf.multi_cell(0,8,line[3:],new_x=XPos.LMARGIN,new_y=YPos.NEXT)
    elif line.startswith("*") and line.endswith("*") and len(line)>2:
        pdf.set_font("DejaVu","I",11); pdf.multi_cell(0,6.5,line.strip("*"),new_x=XPos.LMARGIN,new_y=YPos.NEXT,align="C")
    else:
        pdf.set_font("DejaVu","",10.5); pdf.multi_cell(0,6,line,new_x=XPos.LMARGIN,new_y=YPos.NEXT)
for p in ["PLATE-I-THE-56-BANK.png","PLATE-II-THE-65-BANK.png"]:
    pdf.add_page(); pdf.image(os.path.join(PLATES,p),x=15,w=180)
out=os.path.join(HERE,"THE-56-AND-65-BANKS-MAGVS.pdf")
pdf.output(out); print(out,pdf.page_no(),"pages")
# Method of Science. Aim of Religion. 93
