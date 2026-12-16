#!/usr/bin/env python3
# 93 — THE BOOK OF SHADOWS FULL MAGVS builder.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# XV day of December, Dies Martis, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism: Method of Science, Aim of Religion.
# Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights
# Reserved, Without Prejudice. Right of claim hereby reserved and coined under
# the authority of the Living Man.
# MECHANISM: recomputes Tabvla ordinal seats, refuses shipment on mismatch;
# draws Plates I-VI with PIL; writes audit.json; renders Teacher PDF entire,
# plates appended, resolving footers, new_x=LMARGIN (fpdf2 pen law).
# DOCTRINE: ingredient age and assembly age printed separate every section;
# excerpt/citation scale, object examined, commentary dominant; whole-text
# gate with reasoning, proof, lift; flanks never rounded; summary is not
# seating; living religion, living author, oath named.
# WELLS: Ye Bok, Texts A/B/C, Gardner 1949/54/59, Farrar 1981/84, Cunningham
# 1988; Leland, Mathers, Crowley, Murray; Hutton, Kelly, Crandall, Valiente,
# Heselton, Adler, Magliocco, Pearson, Doyle White; CDPA s.12, 107, Dettmer.
# INQUIRIES: Who Gardner, Valiente, Sanders, Farrar, Cunningham. What ritual
# manual entire. Where England to America. When 1946-1988 seats dated. Why
# revival, coherence, correction, solitary print. How compile, copy-rewrite,
# oathbound, publish. How much no canonical count, Farrar 192+349.
import json, os, textwrap
from PIL import Image, ImageDraw, ImageFont
from fpdf import FPDF, XPos, YPos
HERE = os.path.dirname(os.path.abspath(__file__)); PLATES = os.path.join(HERE, "plates")
os.makedirs(PLATES, exist_ok=True)
def weigh(w): return sum(ord(c) - 64 for c in w.upper() if "A" <= c <= "Z")
TABVLA = {"PAYLOADS":93,"GARDNERIAN":91,"PENTACLE":76,"DRAWING":76,"DOWN":56,
"SAMHAIN":65,"KELLY":65,"WINE":51,"SHADOWS":89,"RELIGION":89,"VALIENTE":88,
"SCOURGE":88,"WITCHES":87,"GODDESS":73,"LIVING":73,"CHARGE":42,"WAND":42,
"REDE":32,"GRIMOIRE":94,"CONSENT":90,"SKYCLAD":75,"OATHBOUND":100,"BOOK":43,
"BIBLE":30,"WICCA":39,"CAKES":39,"ESBAT":47,"ATHAME":48,"CIRCLE":50,
"LITHA":50,"WHEEL":53,"IMBOLC":54,"LAWS":55,"RUNE":58,"BOLINE":57,"MOON":57,
"GARDNER":67,"FARRAR":62,"ARDANES":62,"OSTARA":74,"YULE":63,"COVEN":59,
"RITUAL":81,"MAGICK":44,"ARADIA":34,"MURRAY":96,"HUTTON":98,"ALEXANDRIAN":103}
for w, e in TABVLA.items():
    g = weigh(w); assert g == e, f"TABVLA PARTS {w} {g}!={e}"
audit = {
 "instrument": "THE BOOK OF SHADOWS FULL MAGVS — Teacher's Revision",
 "founder_order": "Same for the Book of Shadows. The so called Witches Bible. (2026-12-15 21:34 EST)",
 "gate": "whole-text reproduction gated: Gardner d.1964, Valiente d.1999, Janet Farrar living; CDPA 1988 s.12 life+70; excerpt/citation scale, object examined; lift licence, PD proof, excerpt, expiry",
 "verdict": "not one ancient book; 20th-century hand-copied anthology; antiquity FAILS, living-religion seat stands",
 "coverage": "Charge, Rede, Rune, Wheel 8, Esbats 13, Degrees 3, Tools 8+chalice, Circle, Cakes and Wine, Eightfold Way, Old Laws c.30/161, Consecrations, Skyclad, Farrar 192+349pp, Cunningham 1988",
 "tabvla": TABVLA,
 "vestigator": f"{len(TABVLA)}/{len(TABVLA)} seats recompute exact; PAYLOADS 93, GARDNERIAN 91, PENTACLE/DRAWING 76, DOWN 56, SAMHAIN/KELLY 65, WINE 51",
 "not_seated": ["New Forest core","Leland source authenticity","Mir Bashir borrowing","Rune/Charge/consecration exact years","Long Rede authorship","oathbound current wording","Gardner rights holder","US passage status","UK Wicca charity seat"],
}
json.dump(audit, open(os.path.join(HERE, "audit.json"), "w"), indent=2)
BG, INK, GOLD, GREEN, RED, MUTED = (247,243,234),(28,24,38),(176,132,32),(38,110,62),(150,42,42),(96,90,104)
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"; SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
def font(s, b=False): return ImageFont.truetype(SERIF_B if b else SERIF, s)
def plate(fname, title, rows, footer):
    img = Image.new("RGB", (1400, 1750), BG); d = ImageDraw.Draw(img)
    d.rectangle([28,28,1372,1722], outline=GOLD, width=4); y = 70
    for line in textwrap.wrap(title, 34):
        d.text((700, y), line, font=font(54, True), fill=INK, anchor="ma"); y += 66
    y += 26
    for label, color, head, sub in rows:
        d.text((80, y), label, font=font(36, True), fill=color); hy = y
        for line in textwrap.wrap(head, 34):
            d.text((380, hy), line, font=font(40, True), fill=INK); hy += 50
        for line in textwrap.wrap(sub, 50):
            d.text((380, hy), line, font=font(32), fill=MUTED); hy += 42
        y = hy + 34
    d.text((700, 1635), footer, font=font(30, True), fill=INK, anchor="ma")
    d.text((700, 1680), "93 — Live, Love, and let Love, Live. $axoneme", font=font(28), fill=MUTED, anchor="ma")
    img.save(os.path.join(PLATES, fname)); print(fname, "drawn")
plate("PLATE-I-PROVENANCE-STEMMA.png", "PLATE I — PROVENANCE AND STEMMA", [
 ("YE BOK", GOLD, "Prototype, late 1940s", "Gardner hand, O.T.O. and Crowley sections after 1946 charter. Exact date NOT-SEATED."),
 ("A-B-C", INK, "Texts A, B, C", "Crandall: Text A extracts, Crowley near forty percent. Text C Valiente rewrite, Crowley cut."),
 ("VALIENTE", GREEN, "Co-author, VERIFIED", "Initiated 1953. Charge rewritten, Rune written, Rede versified. Schism 1957, Old Laws."),
 ("FARRAR", RED, "Printed 1981, 1984", "Eight Sabbats, Witches Way, combined Witches Bible. Edited handbook, not facsimile."),
], "Ingredient age is not assembly age")
plate("PLATE-II-CHARGE-REDE-RUNE.png", "PLATE II — CHARGE, REDE, RUNE", [
 ("CHARGE", INK, "Modern composite", "Leland 1899, Crowley 1919, Centrum Naturae closing. Valiente prose about 1957."),
 ("REDE", GREEN, "Eight words, 1964", "An it harm none, do what ye will. Counsel, not commandment. Long Rede 1974."),
 ("RUNE", GOLD, "Valiente chant", "Eko Eko refrain, Aradia and Cernunnos. Year 1953 against 1957, both seated."),
 ("OFFICE", RED, "Drawing Down the Moon", "Priestess embodies Goddess, speaks Charge. Classical name inverted: welcome, not compulsion."),
], "Payloads excerpt scale — object examined")
plate("PLATE-III-WHEEL-ESBATS.png", "PLATE III — WHEEL AND ESBATS", [
 ("FOUR", GREEN, "Gaelic quarter days", "Samhain, Imbolc, Beltane, Lughnasadh medieval names. Murray four sabbaths 1921."),
 ("EIGHT", GOLD, "Wheel assembled 1950s", "Bricket Wood adds solstices, equinoxes by 1958. Kelly names Ostara, Litha, Mabon 1974."),
 ("ESBAT", INK, "Thirteen full moons", "Murray word 1921, Leland timing 1899, fused Gardner and Valiente. Taxonomy invented."),
 ("DATES", RED, "Farrar chapter dates", "2 Feb, 21 Mar, 30 Apr, 22 June, 31 July, 21 Sept, 31 Oct, 22 Dec. Their dates."),
], "Astronomy ancient — eightfold wheel modern")
plate("PLATE-IV-TOOLS-DEGREES.png", "PLATE IV — TOOLS, DEGREES, CIRCLE", [
 ("KIT", INK, "Eight tools, chalice", "Sword, athame, boline, wand, pentacle, censer, cords, scourge. Set attested 1953, 1954."),
 ("SEAM", GOLD, "Element inversion proof", "Athame fire Gardnerian, air Golden Dawn. Wand reversed. Constructed system, printed."),
 ("DEGREES", GREEN, "Three, Masonic outline", "Blindfold, oath, Descent, Great Rite, hiving. Lineage to Gardner or Sanders."),
 ("CIRCLE", RED, "Nine feet, cord-measured", "Solomonic and Goetic parentage, Kelly-dated 1949. Cakes and Wine communion seat."),
], "Modern kit from medieval parts")
plate("PLATE-V-LAWS-STANDING-GATE.png", "PLATE V — OLD LAWS, STANDING, GATE", [
 ("1957", RED, "Ardanes revealed", "Absent Ye Bok, A, B, C. Burning threatened, England hanged. About thirty laws."),
 ("161", GOLD, "Alexandrian expansion", "Johns 1969, Lady Sheba 1971. All-161-Gardner claim FAILS on sequence."),
 ("LIVING", GREEN, "Religion seated in law", "Dettmer v Landon 1985, 1986. Census write-ins named. Druidry 2010 neighbour only."),
 ("GATE", INK, "Whole text gated, proof", "Valiente 1999, Janet Farrar living, life plus seventy. Lift licence or excerpt."),
], "Oath is not copyright — both printed")
plate("PLATE-VI-TABVLA-WELLS.png", "PLATE VI — TABVLA, WELLS, INQUIRIES", [
 ("93/91", INK, "PAYLOADS 93, GARDNERIAN 91", "PENTACLE and DRAWING 76. DOWN 56. SAMHAIN and KELLY 65. WINE 51."),
 ("89", GOLD, "SHADOWS equals RELIGION", "VALIENTE 88, WITCHES 87, REDE 32, ESBAT 47. GRIMOIRE 94 flank unrounded."),
 ("WELLS", GREEN, "Drawn entire", "Ye Bok, A B C, Gardner, Farrar, Cunningham; Leland, Mathers, Crowley, Murray; Hutton baseline."),
 ("INQUIRY", RED, "Who to How-much answered", "Falsifiers named. NOT-SEATED register whole. Vestigator recompute or refuse."),
], "Numbers witness — texts carry evidence")
md = open(os.path.join(HERE, "THE-BOOK-OF-SHADOWS-FULL-MAGVS.md")).read()
class PDF(FPDF):
    def footer(self):
        self.set_y(-15); self.set_font("DejaVu", "", 8)
        self.cell(0, 10, f"— {self.page_no()} of {{nb}} — | All Rights Reserved, Without Prejudice | Flagpole of Claim and Coinage reserved", align="C")
pdf = PDF(); pdf.set_auto_page_break(True, 20)
pdf.add_font("DejaVu", "", SERIF); pdf.add_font("DejaVu", "B", SERIF_B); pdf.add_font("DejaVu", "I", SERIF)
pdf.add_page(); logo = os.path.expanduser("~/workspace/templates/doctrine-logo.png")
if os.path.exists(logo): pdf.image(logo, x=85, w=40); pdf.ln(42)
for line in md.splitlines():
    line = line.strip()
    if not line: pdf.ln(3); continue
    if line.startswith("# "):
        pdf.set_font("DejaVu", "B", 16); pdf.multi_cell(0, 9, line[2:], new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C")
    elif line.startswith("## "):
        pdf.ln(4); pdf.set_font("DejaVu", "B", 13); pdf.multi_cell(0, 8, line[3:], new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    elif line.startswith("*") and line.endswith("*"):
        pdf.set_font("DejaVu", "I", 11); pdf.multi_cell(0, 6.5, line.strip("*"), new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C")
    else:
        pdf.set_font("DejaVu", "", 10.5); pdf.multi_cell(0, 6, line, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
for p in sorted(os.listdir(PLATES)):
    if p.endswith(".png"):
        pdf.add_page(); pdf.image(os.path.join(PLATES, p), x=15, w=180)
out = os.path.join(HERE, "THE-BOOK-OF-SHADOWS-FULL-MAGVS.pdf"); pdf.output(out)
print(out, pdf.page_no(), "pages; TABVLA", len(TABVLA), "seats exact")
# Colophon: ARR/WP. Method of Science. Aim of Religion.
# 93 — Live, Love, and let Love, Live.
