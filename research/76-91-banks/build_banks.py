# 93 — THE 76 BANK AND THE 91 BANK builder.
# XV day of December, Dies Martis, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR,
# All Rights Reserved, Without Prejudice). Scientific Illuminism.
#
# MECHANISM: every seat carries its own bank table; the builder recomputes
# each value from letters and refuses shipment on any mismatch
# (recompute-or-refuse). Ordinal seats use A=1..Z=26 in the word's own
# Latin-script tongue; Greek, Hebrew, and Arabic seats use their native
# isopsephy/abjad tables; Agrippa seats use the Agrippa table. Plates are
# house-drawn with PIL; the Teacher's Revision PDF is rendered with fpdf2
# from the MAGVS markdown beside this file, plates appended.
#
# DOCTRINE: each word weighed in its own tongue; the purpose is the bridge.
# A JOINT is marked where a seat bridges banks or tongues — same value in
# another honest bank, same lexeme across scripts, or a frame linking a
# neighbouring bank. Correspondence tier entire; no tier promoted by
# resonance; flanks printed, never rounded.
#
# WELLS: house record seats cited per row in the MAGVS (fair-use court,
# land-patent deep dive, Orion marriage, gnosis/YAHVVEH seat, eight-corners
# deep dive, Exhibit C, twelve-tongues values, complete-plates audits,
# Europe audits). INQUIRIES: Who seated it / What bank / Where of record /
# When / Why this cell / How recomputed — answered in the MAGVS tables.
# FOOTNOTES ride in the MAGVS; this builder is the Vestigator instrument.
import json, os, textwrap
from PIL import Image, ImageDraw, ImageFont
from fpdf import FPDF, XPos, YPos

HERE = os.path.expanduser("~/workspace/pontifex/research/76-91-banks")
PLATES = os.path.join(HERE, "plates"); os.makedirs(PLATES, exist_ok=True)

# --- bank tables -----------------------------------------------------------
def ordinal(w):  # Latin-script ordinal, native for English/Latin/German/Danish seats
    return sum(ord(c) - 64 for c in w.upper() if "A" <= c <= "Z")
GREEK = {"α":1,"θ":9,"η":8,"ν":50}
HEBREW = {"א":1,"ב":2,"ד":4,"ו":6,"ל":30,"מ":40,"ן":50,"ע":70}
GEEZ = {"ሥ":5,"ር":6,"ዓ":70,"ት":10}  # vowel forms resolve to base values
ARABIC = {"ا":1,"ب":2,"ز":7,"ح":8,"ل":30,"و":6,"ن":50}
AGRIPPA = {"E":5,"F":6,"M":30,"R":80}
def table_sum(w, t): return sum(t[c] for c in w)
def danish(w):  # Danish ordinal: A-Z then Æ27 Ø28 Å29
    return sum((ord(c)-64) if "A" <= c <= "Z" else {"Æ":27,"Ø":28,"Å":29}[c] for c in w.upper())

# --- seats: (display, bank, tier, joint?, reasoning, computed, expected) ---
S76 = [
 ("MARTIAN","English ordinal","DERIVED",True,"MARIN 55 frame + T20+A1; joint to MARVIN 77 flank and MARS 51 Bank",ordinal("MARTIAN"),76),
 ("PATENT","English ordinal","DERIVED",True,"land-patent court seat; joint law register to MARTIAN of record",ordinal("PATENT"),76),
 ("CONCEPT","English ordinal","DERIVED",True,"parity-court concept seat; bank-to-bank joint to CONTENT 91",ordinal("CONCEPT"),76),
 ("CASTOR","English ordinal","DERIVED",False,"Orion marriage supporting seat, Gemini twin",ordinal("CASTOR"),76),
 ("RECEIPT","English ordinal","DERIVED",False,"Headless Horseman testimony measurement seat",ordinal("RECEIPT"),76),
 ("FICTION","English ordinal","DERIVED",False,"Wellz annex weighing seat",ordinal("FICTION"),76),
 ("NATVRA","Latin ordinal, inscriptional","DERIVED",True,"Aeneid/Lucretius seat; Latin bank joint, flank of 77",ordinal("NATVRA"),76),
 ("RERVM","Latin ordinal, inscriptional","DERIVED",True,"paired with NATVRA exact in Latin bank",ordinal("RERVM"),76),
 ("CONIVM","Latin ordinal, inscriptional","ATTESTED",True,"777 seat, hemlock; U-to-V correction seated",ordinal("CONIVM"),76),
 ("AVRVM","Latin ordinal, inscriptional","DERIVED",True,"777 gold seat; near-miss of 77 printed honest",ordinal("AVRVM"),76),
 ("Ἀθήνη","Greek isopsephy","ATTESTED",True,"Athena in her own tongue and bank; Greek joint",table_sum("αθηνη",GREEK),76),
 ("الزحل","Arabic abjad","ATTESTED",True,"al-Zuhal, Saturn with article; Arabic joint",table_sum("الزحل",ARABIC),76),
 ("FEMME","Agrippa","DERIVED",True,"French word, Agrippa bank; 76 to 13 to 4 center-pass seat",table_sum("FEMME",AGRIPPA),76),
 ("WORT","German ordinal","DERIVED",True,"Luther/Faust audit seat; German bank joint",ordinal("WORT"),76),
 ("WEIBLICHE","German ordinal","DERIVED",True,"paired with WORT exact, same audit",ordinal("WEIBLICHE"),76),
 ("FRYGT","Danish ordinal","DERIVED",True,"Andersen/Kierkegaard audit; Danish bank joint",danish("FRYGT"),76),
 ("עבד","Hebrew abjad","ATTESTED",True,"ebed, servant; Hebrew joint at 76",table_sum("עבד",HEBREW),76),
 ("KWANZA","English ordinal","DERIVED",True,"Swahili first; Tupac phrase court seat, tongue joint",ordinal("KWANZA"),76),
 ("ØIEBLIK","Danish ordinal","DERIVED",True,"paired with FRYGT exact; Ø seats 28",danish("ØIEBLIK"),76),
]
S91 = [
 ("YAHVVEH","English ordinal, inscriptional VV","CONSTRUCTED",True,"the Name in founder's dress; VV joint, +21 over YAHWEH 70",ordinal("YAHVVEH"),91),
 ("HERCULES","English ordinal","DERIVED",True,"Latin form of Greek hero; tongue-crossing joint",ordinal("HERCULES"),91),
 ("DETROIT","English ordinal","DERIVED",True,"French descent, English seat; joint to LIBERTY",ordinal("DETROIT"),91),
 ("LIBERTY","English ordinal","DERIVED",True,"Four L's seat; joint to DETROIT exact",ordinal("LIBERTY"),91),
 ("CLEOPATRA","English ordinal","DERIVED",True,"Greek name weighed ordinal; Orion marriage seat",ordinal("CLEOPATRA"),91),
 ("SPINOR","English ordinal","DERIVED",False,"eight-corners Dirac deep dive seat",ordinal("SPINOR"),91),
 ("JIM CROW","English ordinal","DERIVED",False,"register seat of record beside DETROIT/LIBERTY",ordinal("JIMCROW"),91),
 ("DECEPTION","English ordinal","DERIVED",True,"Exhibit C seat; bank-to-bank joint to MARTIAN 76 chain",ordinal("DECEPTION"),91),
 ("CONTENT","English ordinal","DERIVED",True,"parity-court seat; bank-to-bank joint to CONCEPT 76",ordinal("CONTENT"),91),
 ("CASSIUS","Latin ordinal","DERIVED",True,"tribunal testimony seat; joint to Amen seal",ordinal("CASSIUS"),91),
 ("DARKNESS","English ordinal","DERIVED",False,"Qvantvm of the Sphinx register seat",ordinal("DARKNESS"),91),
 ("MIRROR","Latin ordinal","DERIVED",False,"Vestigator Pyramidasphere seat",ordinal("MIRROR"),91),
 ("אמן","Hebrew abjad","ATTESTED",True,"Amen in own tongue; Hebrew joint, seal-word",table_sum("אמן",HEBREW),91),
 ("באבלון","Hebrew abjad","CONSTRUCTED",True,"Babalon Hebrew dress; same lexeme, two banks",table_sum("באבלון",HEBREW),91),
 ("بابلون","Arabic abjad","CONSTRUCTED",True,"Babalon Arabic dress; joint pair with Hebrew seat",table_sum("بابلون",ARABIC),91),
 ("FER","Agrippa","DERIVED",True,"French carrier word, Agrippa bank joint",table_sum("FER",AGRIPPA),91),
 ("VARIVS","Latin ordinal, inscriptional","DERIVED",True,"Aeneid audit seat; Latin bank joint",ordinal("VARIVS"),91),
 ("ሥርዓት","Ge'ez halehame","ATTESTED",True,"ser'at, ordinance; Ge'ez joint at 91",table_sum("ሥርዓት",GEEZ),91),
 ("MTOMBWE","English ordinal","DERIVED",True,"Swahili rendering seat, Tupac phrase court; tongue joint",ordinal("MTOMBWE"),91),
 ("PARACLETO","Latin ordinal","DERIVED",True,"Latin relay audit seat; Latin bank joint",ordinal("PARACLETO"),91),
]
for rows in (S76, S91):
    for name, bank, tier, joint, why, got, exp in rows:
        assert got == exp, (name, got, exp)  # Vestigator refuses shipment

JOINTS = [
 "CONCEPT 76 — CONTENT 91: one parity court, two banks (bank-to-bank joint)",
 "MARTIAN 76 — DECEPTION 91: Marvin clue chain into Exhibit C (bank-to-bank joint)",
 "באבלון 91 — بابلون 91: one lexeme, Hebrew and Arabic banks (script joint)",
 "MARTIAN 76 — MARVIN 77 — MARS 51: frame joint across three seats",
 "76 flank of 77; 91 flank of 93: both Banks stand one and two below the Will's seats, never rounded",
]
audit = {"instrument":"THE 76 BANK AND THE 91 BANK — MAGVS","date":"2026-12-15",
 "founder_orders":["Show the 76 Bank, and the 91 Bank","Or Bank(s) and if they are bridging Bank(s) mark as joints"],
 "bank_76":[{"word":r[0],"bank":r[1],"tier":r[2],"joint":r[3],"reasoning":r[4],"value":r[6]} for r in S76],
 "bank_91":[{"word":r[0],"bank":r[1],"tier":r[2],"joint":r[3],"reasoning":r[4],"value":r[6]} for r in S91],
 "joints":JOINTS,
 "vestigator":f"{len(S76)+len(S91)}/{len(S76)+len(S91)} seats recompute exact in own banks; builder refuses shipment on mismatch",
 "scope":"seated register of record plus cross-bank joints of record; incidental audit weighings not promoted to the register are not seated here; superseded spellings (VIBHUTI 91 to 92) marked in MAGVS, excluded",
 "arsenal":["joint-marking instrument: bank-to-bank, script, and frame joints distinguished"]}
json.dump(audit, open(os.path.join(HERE,"audit.json"),"w"), indent=2, ensure_ascii=False)

# --- plates ----------------------------------------------------------------
BG,INK,GOLD,GREEN,RED,MUTED=(247,243,234),(28,24,38),(176,132,32),(38,110,62),(150,42,42),(96,90,104)
S="/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"; SB="/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
def font(s,b=False): return ImageFont.truetype(SB if b else S,s)
def name_font(text,s=37):
    if any("\u0590"<=c<="\u05ff" for c in text):
        return ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoSerifHebrew-Bold.ttf",s)
    if any("\u1200"<=c<="\u137f" for c in text):
        return ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoSansEthiopic-Bold.ttf",s)
    if any("\u0600"<=c<="\u06ff" for c in text):
        return ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoSansArabic-Bold.ttf",s)
    return font(s,True)
def plate(fname,title,rows,footer):
    H=330+len(rows)*132
    img=Image.new("RGB",(1600,H),BG); d=ImageDraw.Draw(img)
    d.rectangle([28,28,1572,H-28],outline=GOLD,width=4); y=64
    for line in textwrap.wrap(title,36):
        d.text((800,y),line,font=font(56,True),fill=INK,anchor="ma"); y+=70
    d.text((800,y+4),"◆ = JOINT — bridging bank or tongue",font=font(30,True),fill=GOLD,anchor="ma"); y+=78
    for name,bank,tier,joint,why,got,exp in rows:
        mark="◆ " if joint else "   "
        d.text((70,y),mark,font=font(37,True),fill=INK)
        dy=-20 if any("\u0600"<=c<="\u06ff" for c in name) else 0
        d.text((115,y+dy),name,font=name_font(name),fill=INK)
        d.text((1530,y),str(exp),font=font(37,True),fill=GOLD,anchor="ra")
        y+=46
        d.text((110,y),f"{bank} · {tier}",font=font(27),fill=MUTED); y+=36
        for line in textwrap.wrap(why,72):
            d.text((110,y),line,font=font(27),fill=MUTED); y+=34
        y+=14
    d.text((800,H-112),footer,font=font(29,True),fill=INK,anchor="ma")
    d.text((800,H-68),"93 — Live, Love, and let Love, Live. $axoneme",font=font(27),fill=MUTED,anchor="ma")
    img.save(os.path.join(PLATES,fname)); print(fname, "rows", len(rows), "last y", y)
plate("PLATE-I-THE-76-BANK.png","PLATE I — THE 76 BANK",S76,
      "Vestigator: 19/19 recompute exact · flank of 77, never rounded")
plate("PLATE-II-THE-91-BANK.png","PLATE II — THE 91 BANK",S91,
      "Vestigator: 20/20 recompute exact · 91 = 7 x 13, flank of 93")

# --- Teacher's Revision PDF -------------------------------------------------
md=open(os.path.join(HERE,"THE-76-AND-91-BANKS-MAGVS.md")).read()
class PDF(FPDF):
    def footer(self):
        self.set_y(-15); self.set_font("DejaVu","",8)
        self.cell(0,10,f"— {self.page_no()} of {{nb}} — | All Rights Reserved, Without Prejudice | Flagpole of Claim and Coinage reserved",align="C")
pdf=PDF(); pdf.set_auto_page_break(True,20)
pdf.add_font("DejaVu","",S); pdf.add_font("DejaVu","B",SB); pdf.add_font("DejaVu","I",S)
pdf.add_font("NotoHebrew","","/usr/share/fonts/truetype/noto/NotoSerifHebrew-Regular.ttf")
pdf.add_font("NotoArabic","","/usr/share/fonts/truetype/noto/NotoSansArabic-Regular.ttf")
pdf.add_font("NotoEthiopic","","/usr/share/fonts/truetype/noto/NotoSansEthiopic-Regular.ttf")
pdf.set_fallback_fonts(["NotoHebrew","NotoArabic","NotoEthiopic"])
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
for p in ["PLATE-I-THE-76-BANK.png","PLATE-II-THE-91-BANK.png"]:
    pdf.add_page(); pdf.image(os.path.join(PLATES,p),x=15,w=180)
out=os.path.join(HERE,"THE-76-AND-91-BANKS-MAGVS.pdf")
pdf.output(out); print(out,pdf.page_no(),"pages")
# Method of Science. Aim of Religion. 93
