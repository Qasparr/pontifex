# 93 — Do what thou wilt shall be the whole of the Law.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism: Method of Science, Aim of Religion.
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 binds this work.
# MECHANISM: fpdf2 Teacher's Edition build; multi_cell always with
# new_x=LMARGIN/new_y=NEXT (pen gotcha, AGENTS.md 2026-10-04); footer
# page numbers resolve via {nb} alias; logo heads the title block.
# DOCTRINE: Flagpole front and back, SP-ARR-001 v1.2 byte-exact,
# four-element test, Table of Authorities, colophon, closing 93.
from fpdf import FPDF
from fpdf.enums import XPos, YPos
import pathlib, shutil
P=pathlib.Path(__file__).parent
LOGO=pathlib.Path.home()/"workspace/templates/doctrine-logo.png"
class PDF(FPDF):
    def footer(self):
        self.set_y(-15); self.set_font("fam","",8)
        self.cell(0,10,f"— {self.page_no()} of {{nb}} — | All Rights Reserved, Without Prejudice | Flagpole of Claim and Coinage reserved",align="C")
pdf=PDF(); pdf.set_auto_page_break(True,20)
import os
F66=os.path.expanduser("~/workspace/pontifex/fonts/lex-stellarrvm")
# MECHANISM: house Unicode fonts carry em-dash/apostrophe seats core fonts cannot.
pdf.add_font("fam","",os.path.join(F66,"LexStellarrvm-Serif.ttf"))
pdf.add_font("fam","B",os.path.join(F66,"LexStellarrvm-SerifBold.ttf"))
pdf.add_font("fam","I",os.path.join(F66,"LexStellarrvm-Oblique.ttf"))
pdf.add_page()
if LOGO.exists(): pdf.image(str(LOGO),x=85,w=40); pdf.ln(42)
def C(t,size=11,style="",align="L"):
    pdf.set_font("fam",style,size)
    pdf.multi_cell(0,6,t,new_x=XPos.LMARGIN,new_y=YPos.NEXT,align=align)
C("THE MAYA — POPOL VUH & GLYPHS AUDIT",16,"B","C")
C("A Scientific Illuminist treatment of the deep written seat of North America",11,"I","C")
C("North America Traditions Audit Program, Source 1 of 8",11,"","C"); pdf.ln(4)
C("Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)",10,"","C")
C("XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)",10,"","C")
C("Classification: Enterprise - Educational - Research & Development",10,"","C")
C("Method of Science, Aim of Religion",10,"","C"); pdf.ln(3)
C("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.",10,"I","C")
C("All Rights Reserved without Prejudice.",10,"B","C")
C("Under the Authority of the Living Man, standing in his Reservation.",10,"B","C")
C("EE-ARR-FR 1.2 (Free to Learn, Visible Credit, Billions Clause; source-available, not open-source) binds this work.",9,"","C")
SECTIONS=[
("I. THE TALLY OF RECORD","VERIFIED 23 - PARTED 8 - DESCRIBED 2 - NOT-SEATED 1 - FAILS 2, of 36 claims frozen before weighing (CLAIMS-FROZEN.md). The arithmetic verifies entire; celebrated round numbers part at their counting seats; the 2012 apocalypse fails; the restricted seat is not seated, gate proof printed."),
("II. POPOL VUH PROVENANCE","K'iche', Latin alphabet, c.1554-1558, anonymous nobles; oldest surviving copy Ximenez c.1701 at Santo Tomas Chichicastenango, parallel K'iche'/Spanish, Newberry Ayer MS 1515. A pre-contact hieroglyphic original entire PARTS at the lost-manuscript coordinate. Hero Twins and maize humankind DESCRIBED from published record (Spence 1908 PD seat: 12,566 words, Xibalba 31, maize 14). Goetz/Morley not seated as PD: renewal R682965 (1977) parts the sacred-texts claim; lift printed in CORPUS-SEAT."),
("III. THE SCRIPT","Logo-syllabic, logograms plus CV syllabograms, only fully developed pre-Columbian American writing. Inventory PARTED: 800+ recorded / 1,000+ known, at most 500 in use at one time. Decipherment PARTED: 80% sound value, ~60% meaning. Syllabary PARTED: ~200 signs / ~80 syllables against ~100 confirmed. Knorozov 1952 cu-tzu/tzu-lu proof VERIFIED. Landa, Mani, 12 July 1562, 27 books. Four codices survive: Dresden, Madrid, Paris, Maya Codex of Mexico."),
("IV. CALENDAR AND NUMBER","Dresden Venus 584 = 236+90+250+8, recomputed; 5x584 = 8x365 = 2,920; true 583.92, error 0.08 d. Long Count k'in 1, winal 20, tun 360 (18-break), k'atun 7,200, b'ak'tun 144,000. Era base 13.0.0.0.0 4 Ajaw 8 Kumk'u, GMT 584283, 11 Aug 3114 BCE. 13 b'ak'tun = 1,872,000 days completing 21 Dec 2012 - arithmetic VERIFIED, apocalypse FAILS: no text predicts world-end, inscriptions project beyond. Tzolk'in 260, Haab' 365, Calendar Round 18,980. Zero independent, explicit Uaxactun 8.16.0.0.0 (357 CE); first-in-world-entire PARTED at Babylonian and epi-Olmec seats."),
("V. SOUND","Yucatec five vowel qualities i e a o u, each in four shapes - short, long low, long high, glottalized-creaky - 20 nuclei VERIFIED. All-Mayan-tonal FAILS: Yucatec one of only three tonal Mayan languages. Ejectives and implosive b' VERIFIED. Family ~30 languages, 6+ million speakers; largest-language PARTED at census year (Q'eqchi' 1,371,606 vs K'iche' 1,055,407, 2020 list seat); Yucatec ~800,000."),
("VI. TABVLA, ABC, WEIGHING","27 K'iche' chairs tabled with reasoning inline (TABVLA.md). ABC both arms on 12 corpus units: ORDER 47,245 notes UNBUILT, VALUE 46,208 UNBUILT, Latin-filter 20,043 UNBUILT; VALUE collision catch (ch=ch', k=k', q=q', t=t', tz=tz') fired Deep Dive unasked; composition verdict honest, nothing promoted. Weighing DERIVED banks: POPOL 64/240/74, WUJ 54/unseated/54; 93 seat EMPTY, flanks Q'UMARKAJ 92 bridge, WUQUB' 87 ordinal. Vestigator ten checks recomputed live, all OK."),
("VII. FULL INQUIRY","Who: K'iche' nobles, Classic scribes, Ximenez/Landa/Knorozov, living Maya peoples. What: logo-syllabic script, council book, exact-integer calendar. Where: Q'umarkaj/Chichicastenango, Mani, Uaxactun, Copan. When: zero 357 CE, codices 11th-15th c., Popol Vuh 1554-58, burning 1562, decipherment 1952-. Why: dynastic record, almanac, Venus/eclipse prediction, council memory. How: bar-dot positional arithmetic, CV syllabary, screenfold books, alphabetic transcription."),
("VIII. FOUR-ELEMENT TEST AND BLOBS","Inputs: Spence PD corpus, calendar integers, census/handbook apparatus, charter. Processes: freeze 36, count, court, ABC, weigh, vestigate. Outputs: audit, seven instruments, this PDF. Tolerances: counts recomputed; NOT-SEATED over invention; restricted gate never crossed. Forward blobs queued (Layer Law, none absorbed): Yucatec 20 nuclei; zero stages; syllabary vs Cherokee; Venus correction; Mani burning; census-year method. Six blobs."),
("IX. TABLE OF AUTHORITIES (condensed)","Spence 1908 (Gutenberg 56550, PD); Brasseur de Bourbourg 1861; Ximenez ms c.1701 (Newberry Ayer MS 1515); Knorozov 1952; Coe & Van Stone, Reading the Maya Glyphs (2005); Blume, Maya Concepts of Zero (2011); Frazier, Yucatec laryngeal complexity; Davies Maya handbook seats; Britannica Popol Vuh; Mexico census 2020; Copyright Renewals 1978 R682965. Footnotes: law well - EE-ARR-FR 1.2/SP-ARR-001 v1.2 house instruments, no legal effect claimed; scripture well - Popol Vuh published record, Qur'an 96:1 parallel on the written word; classical well - Knorozov/Coe/Blume; hip-hop oral well dry at this seat, stated, never padded."),
]
for title,body in SECTIONS:
    pdf.ln(4); C(title,13,"B"); C(body,11)
# MECHANISM: full instruments ride in the PDF body, headers stripped,
# so the Teacher's Edition carries the audit entire, not a summary.
for fname in ("MAGVS-AUDIT.md","TABVLA.md","ABC-ANALYSIS.md","DEEP-DIVE.md","PONTIFEX-WEIGHING.md","VESTIGATOR-REPORT.md","CORPUS-SEAT.md","CLAIMS-FROZEN.md"):
    raw=(P/fname).read_text()
    body=raw.split("---",1)[1].rsplit("---",1)[0] if "---" in raw else raw
    pdf.add_page(); C(fname,13,"B")
    for para in body.split("\n\n"):
        t=" ".join(para.split()).replace("**","").replace("`","")
        if t: C(t,10); pdf.ln(2)
pdf.ln(6); C("COLOPHON",13,"B")
C("Generated at the desk under the North America charter, Source 1 of 8, from seated corpus and recomputed courts. Exclusive authorship as headed. All Rights Reserved, Without Prejudice. Method of Science. Aim of Religion.",10)
pdf.ln(3)
C("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.",10,"I","C")
C("All Rights Reserved without Prejudice.",10,"B","C")
C("Under the Authority of the Living Man, standing in his Reservation.",10,"B","C")
C("93 — Live, Love, and let Love, Live.",12,"B","C")
out=P/"THE-MAYA-POPOL-VUH-AUDIT-MAGVS.pdf"; pdf.output(str(out))
dest=pathlib.Path.home()/"workspace/your_files"; dest.mkdir(exist_ok=True)
shutil.copy(out,dest/out.name)
print(out, pdf.page_no(), "pages")
# 93 — Live, Love, and let Love, Live.
