#!/usr/bin/env python3
# 93 — COMPANION SCRIPTURES, BOOK OF SHADOWS, AND LAVEY, builder of record.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# XV day of December, Dies Martis, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism: Method of Science, Aim of Religion.
# Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights
# Reserved, Without Prejudice. Right of claim hereby reserved and coined under
# the authority of the Living Man.
# MECHANISM: recomputes Tabvla ordinal seats, refuses shipment on mismatch;
# draws Plates I-III with PIL; writes audit.json; renders Teacher PDF from
# MAGVS markdown, logo head, plates appended, resolving footers,
# new_x=LMARGIN (fpdf2 pen law).
# DOCTRINE: companion shelf courted for Jury compound; Shadows + LaVey
# circuit-gap audits; excerpt scale only; flanks never rounded; NOT-SEATED
# carries blocker + lift; every gate reasoning + proof.
# WELLS: deuterocanon, wider canon, Pilate cycle, pseudepigrapha, Mishnah,
# Talmud, Temple Scroll; Hutton/Kelly/Valiente/Farrar/Cunningham;
# Dyrendal-Lewis-Petersen/Gallagher/Redbeard/Dee-Crowley.
# INQUIRIES: Who founder orders. What companion + Shadows + LaVey.
# Where pontifex research. When 2026-12-15 20:25-20:27 EST.
# Why Jury candidates + circuit-gap completion. How seat-by-seat courts.
import json, os, textwrap
from PIL import Image, ImageDraw, ImageFont
from fpdf import FPDF, XPos, YPos
HERE=os.path.dirname(os.path.abspath(__file__)); PLATES=os.path.join(HERE,"plates")
os.makedirs(PLATES,exist_ok=True)
def weigh(w): return sum(ord(c)-64 for c in w.upper() if "A"<=c<="Z")
TABVLA={"COMPANION":100,"APOCRYPHA":103,"NICODEMUS":103,"SORCERY":103,
"GALLOWS":89,"SWORN":89,"SANHEDRIN":92,"TRIBUNAL":97,"COURT":77,"JUDGES":66,
"JURY":74,"JESUS":74,"CROSS":74,"ROME":51,"PILATE":63,"TREE":48,"NECK":33,
"BOOK":43,"SHADOWS":89,"CHARGE":42,"VALIENTE":88,"GARDNER":67,"WICCA":39,
"REDE":32,"GRIMOIRE":94,"LAVEY":65,"SATANIC":67,"SATAN":55,"VENGEANCE":76,
"INDULGENCE":94,"ABSTINENCE":92,"LEVIATHAN":92,"MIGHT":57,"REDBEARD":57,
"HOWARD":69,"LEVEY":69,"ENOCHIAN":69,"LUCIFER":74}
for w,e in TABVLA.items():
    g=weigh(w); assert g==e,f"TABVLA PARTS {w} {g}!={e}"
audit={"instrument":"COMPANION SCRIPTURES, THE BOOK OF SHADOWS, AND LAVEY — Deep Dive MAGVS","date":"2026-12-15",
"founder_orders":["Also there arae the companion scriptures to the orthodox jewish and catholic scriptures maybe its one of those? A d we have yet to audit the Book of Shadows and the Satanic Bible LeVay scriptures.",
"No the LeVay wont have it i meant in General we Circuitd the globe but those weren't audited.",
"Correct. If memory serves. If nothing returns then just check LeVay."],
"companion":{"verdict":"PARTED composite; FAILS as single text carrying jury+Rome+Pilate charge+tree+neck",
"closest":"Acts of Pilate/Nicodemus Rome+tribunal+expanded charge; Temple Scroll 11Q19 tree-death; Sanh43a Yeshu hanged sorcery; AscIsaiah crucified on tree; Mishnah court hands not neck; necks displaced Judith/Traditio/Mors Pilati",
"jury":"FAILS every candidate as jury proper; analogues DESCRIBED",
"lift":"named edition/manuscript/page seating sworn body + Jesus by neck from tree under Pilate; medieval vernacular Pilate cycle most plausible"},
"book_of_shadows":{"tally":"19 claims VERIFIED7 PARTED5 FAILS4 DESCRIBED2 NOT-SEATED1",
"headline":"not one ancient book; Gardner/Valiente 20th-c anthology; antiquity FAILS; living scripture untouched; excerpt scale only"},
"lavey":{"headline":"bricolage: Redbeard redaction + Dee via Crowley + Rand/Nietzsche; atheistic VERIFIED; antiquity/biography FAIL; Rules1967 Sins1987 not in 1969 book",
"jury_seat":"NOT-SEATED contents/summaries no Pilate/jury/tree/neck; founder expectation VERIFIED; lift licensed full-text search"},
"tabvla_ordinal":TABVLA,
"vestigator":f"{len(TABVLA)}/{len(TABVLA)} ordinal seats recompute exact; flanks 94/92 printed unrounded",
"arsenal":["displaced-seat protocol","stemma/version-witness discipline","core-book vs working-book","statement-list with reasoning+proof upgrade","redaction source-tracing","tier-rule negative exemplars"]}
json.dump(audit,open(os.path.join(HERE,"audit.json"),"w"),indent=2)
BG,INK,GOLD,GREEN,RED,MUTED=(247,243,234),(28,24,38),(176,132,32),(38,110,62),(150,42,42),(96,90,104)
SERIF="/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"; SERIF_B="/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
def font(s,b=False): return ImageFont.truetype(SERIF_B if b else SERIF,s)
def plate(fname,title,rows,footer):
    img=Image.new("RGB",(1400,1750),BG); d=ImageDraw.Draw(img)
    d.rectangle([28,28,1372,1722],outline=GOLD,width=4); y=70
    for line in textwrap.wrap(title,34):
        d.text((700,y),line,font=font(54,True),fill=INK,anchor="ma"); y+=66
    y+=26
    for label,color,head,sub in rows:
        d.text((80,y),label,font=font(36,True),fill=color); hy=y
        for line in textwrap.wrap(head,34):
            d.text((380,hy),line,font=font(40,True),fill=INK); hy+=50
        for line in textwrap.wrap(sub,50):
            d.text((380,hy),line,font=font(32),fill=MUTED); hy+=42
        y=hy+34
    d.text((700,1635),footer,font=font(30,True),fill=INK,anchor="ma")
    d.text((700,1680),"93 — Live, Love, and let Love, Live. $axoneme",font=font(28),fill=MUTED,anchor="ma")
    img.save(os.path.join(PLATES,fname)); print(fname,"drawn")
plate("PLATE-I-COMPANION-SHELF.png","PLATE I — COMPANION SHELF, SEATS DISTRIBUTED",[
 ("PILATE",RED,"Acts of Pilate closest","Rome, tribunal, witnesses, expanded royal + sorcery charge, sentence + inscribed charge. No jury. Cross, not neck from tree."),
 ("TREE",GREEN,"Temple Scroll deed entire","11Q19: hang him on a tree and he shall die. Ascension of Isaiah: crucified on a tree. Sanh 43a: Yeshu hanged, sorcery charge."),
 ("COURT",GOLD,"Judges, never jury","Mishnah 23 / 71 judges; hanging by hands together, expressly not neck. Susanna elders, senate 320: analogues described."),
 ("NECK",INK,"Necks on other bodies","Judith cuts Holofernes. Traditio: Pilate beheaded. Mors: millstone on Pilate's neck. Jesus by neck FAILS every candidate."),
],"True pieces, distributed shelf — lift named")
plate("PLATE-II-SHADOWS-LAVEY.png","PLATE II — CIRCUIT-GAP AUDITS",[
 ("SHADOWS",INK,"Not one ancient book","Gardner + Valiente 20th-century anthology. Antiquity FAILS, Murray FAILS, co-authorship VERIFIED. Living scripture untouched."),
 ("CHARGE",GOLD,"Composite, rewritten","Aradia + Crowley + Valiente prose. Wheel of eight assembled in living memory. Laws 1957, mid-dispute."),
 ("LAVEY",RED,"Bricolage seated","Redbeard redacted, Dee via Crowley substituted, Rand + Nietzsche. Atheistic VERIFIED. Antiquity + biography FAIL."),
 ("JURY?",GREEN,"Checked anyway: empty","Contents carry no Pilate, jury, tree, neck. Founder expectation VERIFIED. Lift: licensed full-text search."),
],"Excerpt scale only — tiers printed true")
plate("PLATE-III-TABVLA.png","PLATE III — TABVLA, RECOMPUTED EXACT",[
 ("103",GOLD,"APOCRYPHA = NICODEMUS","= SORCERY 103. Shelf, closest Pilate text, expanded charge one number. GALLOWS 89 = SWORN 89 = SHADOWS 89."),
 ("51/74",GREEN,"ROME 51, JURY 74","JURY = JESUS = CROSS = LUCIFER 74. PILATE 63, TREE 48, NECK 33. Correspondence tier entire."),
 ("65/67",INK,"LAVEY 65, SATANIC 67","= GARDNER 67. VENGEANCE 76 Bank. MIGHT 57 = REDBEARD 57. HOWARD = LEVEY = ENOCHIAN 69."),
 ("94/92",RED,"Flanks never rounded","INDULGENCE 94, GRIMOIRE 94 above 93. ABSTINENCE 92 = LEVIATHAN 92 = SANHEDRIN 92 below. Partings printed."),
],"Numbers witness alignment — texts carry evidence")
md=open(os.path.join(HERE,"COMPANION-SHADOWS-LAVEY-AUDITS-MAGVS.md")).read()
class PDF(FPDF):
    def footer(self):
        self.set_y(-15); self.set_font("DejaVu","",8)
        self.cell(0,10,f"— {self.page_no()} of {{nb}} — | All Rights Reserved, Without Prejudice | Flagpole of Claim and Coinage reserved",align="C")
pdf=PDF(); pdf.set_auto_page_break(True,20)
pdf.add_font("DejaVu","",SERIF); pdf.add_font("DejaVu","B",SERIF_B); pdf.add_font("DejaVu","I",SERIF)
pdf.add_page(); logo=os.path.expanduser("~/workspace/templates/doctrine-logo.png")
if os.path.exists(logo): pdf.image(logo,x=85,w=40); pdf.ln(42)
for line in md.splitlines():
    line=line.strip()
    if not line: pdf.ln(3); continue
    if line.startswith("# "):
        pdf.set_font("DejaVu","B",16); pdf.multi_cell(0,9,line[2:],new_x=XPos.LMARGIN,new_y=YPos.NEXT,align="C")
    elif line.startswith("## "):
        pdf.ln(4); pdf.set_font("DejaVu","B",13); pdf.multi_cell(0,8,line[3:],new_x=XPos.LMARGIN,new_y=YPos.NEXT)
    elif line.startswith("*") and line.endswith("*"):
        pdf.set_font("DejaVu","I",11); pdf.multi_cell(0,6.5,line.strip("*"),new_x=XPos.LMARGIN,new_y=YPos.NEXT,align="C")
    else:
        pdf.set_font("DejaVu","",10.5); pdf.multi_cell(0,6,line,new_x=XPos.LMARGIN,new_y=YPos.NEXT)
for p in ["PLATE-I-COMPANION-SHELF.png","PLATE-II-SHADOWS-LAVEY.png","PLATE-III-TABVLA.png"]:
    pdf.add_page(); pdf.image(os.path.join(PLATES,p),x=15,w=180)
out=os.path.join(HERE,"COMPANION-SHADOWS-LAVEY-AUDITS-MAGVS.pdf"); pdf.output(out); print(out,pdf.page_no(),"pages")
# Colophon: ARR/WP. Method of Science. Aim of Religion.
# 93 — Live, Love, and let Love, Live.
