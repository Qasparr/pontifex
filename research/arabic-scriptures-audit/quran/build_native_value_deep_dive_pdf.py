#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — house gematria doctrine, seated 2026-10-07.
# BUILD_NATIVE_VALUE_DEEP_DIVE_PDF.PY — Teacher's Revision MAGVS
# PDF of THE NATIVE VALUE ARM — DEEP DIVE (Surah 56 BUILT, ARM 2).
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 16° 37' Sagittarius, Luna in 13° 01' Sagittarius, dies
# Martis, Moon 10 / Day 12 of 28, Anno V:xii e.n. (2026-12-08) —
# the precedent Deep Dive's computed face for this date, carried.
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# MECHANISM: fpdf2; every multi_cell passes new_x=XPos.LMARGIN,
# new_y=YPos.NEXT (house pen rule); footer via {nb}; Arabic spans
# in the Familia Arabic face on their own lines.
# =====================================================================
import os, sys
sys.path.insert(0, os.path.expanduser("~/.local/lib/python3.12/site-packages"))
from fpdf import FPDF, XPos, YPos
HERE = os.path.dirname(os.path.abspath(__file__))
F66 = os.path.expanduser("~/workspace/pontifex/fonts/lex-stellarrvm-family-66")
SHELF = os.path.expanduser("~/workspace/pontifex/fonts/lex-stellarrvm")
LOGO = os.path.expanduser("~/workspace/templates/doctrine-logo.png")
OUT_LOCAL = os.path.join(HERE, "THE-NATIVE-VALUE-ARM-DEEP-DIVE-MAGVS.pdf")
OUT_YOUR = os.path.expanduser("~/workspace/your_files/THE-NATIVE-VALUE-ARM-DEEP-DIVE-MAGVS.pdf")
PURPLE=(0x4B,0x00,0x82); GOLD=(0x8A,0x6D,0x00); BLACK=(0x1A,0x1A,0x1A); GREY=(0x55,0x55,0x55)
class Dive(FPDF):
    def footer(self):
        self.set_y(-14); self.set_font("fam","",8); self.set_text_color(*GREY)
        self.cell(0,8,f"— {self.page_no()} of {{nb}} — | All Rights Reserved, Without Prejudice | Flagpole of Claim and Coinage reserved", align="C")
pdf = Dive("P","mm","Letter"); pdf.set_auto_page_break(True, margin=18); pdf.set_margins(20,18,20)
pdf.add_font("fam","",os.path.join(F66,"LexStellarrvm.ttf"))
pdf.add_font("fam","B",os.path.join(SHELF,"LexStellarrvm-SerifBold.ttf"))
pdf.add_font("fam","I",os.path.join(SHELF,"LexStellarrvm-Oblique.ttf"))
pdf.add_font("ara","",os.path.join(F66,"LexStellarrvm-Arabic.ttf"))
try: pdf.set_text_shaping(True)
except Exception: pass
pdf.add_page(); W = pdf.epw
def para(t, size=10.5, style="", color=BLACK, space=2.2, align="L"):
    pdf.set_font("fam",style,size); pdf.set_text_color(*color)
    pdf.multi_cell(0,5.4,t,new_x=XPos.LMARGIN,new_y=YPos.NEXT,align=align); pdf.ln(space)
def arabic(t, size=12, space=2.2, align="R"):
    pdf.set_font("ara","",size); pdf.set_text_color(*BLACK)
    pdf.multi_cell(0,6.4,t,new_x=XPos.LMARGIN,new_y=YPos.NEXT,align=align); pdf.ln(space)
def head(t, size=13):
    pdf.ln(2.5); pdf.set_font("fam","B",size); pdf.set_text_color(*PURPLE)
    pdf.multi_cell(0,6.4,t,new_x=XPos.LMARGIN,new_y=YPos.NEXT); pdf.ln(1.2)
def rule():
    pdf.set_draw_color(*PURPLE); pdf.set_line_width(0.4); y=pdf.get_y()
    pdf.line(pdf.l_margin,y,pdf.l_margin+W,y); pdf.ln(3)
def row(cells, widths, bold=False, size=9.0):
    from fpdf.enums import MethodReturnValue
    pdf.set_font("fam","B" if bold else "",size); pdf.set_text_color(*BLACK)
    heights=[pdf.multi_cell(w,4.8,t,dry_run=True,output=MethodReturnValue.HEIGHT) for t,w in zip(cells,widths)]
    rh=max(heights) if heights else 4.8
    if pdf.get_y()+rh > pdf.page_break_trigger: pdf.add_page()
    x0=pdf.l_margin; y0=pdf.get_y()
    for t,w in zip(cells,widths):
        pdf.set_xy(x0,y0); pdf.multi_cell(w,4.8,t,new_x=XPos.RIGHT,new_y=YPos.TOP); x0+=w
    pdf.set_xy(pdf.l_margin, y0+rh+1.2)

if os.path.exists(LOGO):
    pdf.image(LOGO, x=(pdf.w-26)/2, w=26); pdf.ln(2)
pdf.set_font("fam","B",18); pdf.set_text_color(*PURPLE)
pdf.multi_cell(0,8.5,"THE NATIVE VALUE ARM — DEEP DIVE",new_x=XPos.LMARGIN,new_y=YPos.NEXT,align="C")
para("A Scientific Illuminist treatment of the Native-Tongue Notation Test's first conjunctive BUILT — ARM 2 (the VALUE arm) on Surah 56 (al-Waqi'a), its survivor FAEAAAFAAE weighed in the chance court and explained by the conditional frame that made it", size=11, style="I", align="C", space=3)
para("Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)", size=10.5, align="C", space=1)
para("Sol in 16° 37' Sagittarius (256° 37' ecliptical), Luna in 13° 01' Sagittarius (253° 01' ecliptical), dies Martis, Moon 10 / Day 12 of 28, Anno V:xii e.n. (2026 e.v.)", size=10.5, align="C", space=1)
para("Classification: Enterprise • Educational • Research & Development\nMethod of Science, Aim of Religion", size=10.5, align="C", space=3)
para("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.", size=10.5, style="B", align="C", space=1)
para("All Rights Reserved without Prejudice.\nUnder the Authority of the Living Man, standing in his Reservation.", size=10.5, align="C", space=2)
rule()
head("I. THE COMMISSION — A CONDITIONAL ORDER, FIRED ON A BUILT")
para("The founder's standing conditional order (2026-12-08 15:42 EST) fired, clause (a): a BUILT verdict on an arm. The Native-Tongue Notation Test (ARM 2 seats each Arabic letter by (abjad value − 1) mod 7 — tier CONSTRUCTED) ran the Quran entire and returned the program's first conjunctive BUILT: Surah 56 (al-Waqi'a). This instrument is the Deep Dive and full MAGVS of that finding. The native battery's ARM 2 verdict stands in its own instrument whatever is found here; if the finding's promotion fails, the failure prints beside the BUILT, neither vanishing — the precedent's office (THE ABC COLLISION — DEEP DIVE).")
head("II. CLAIMS FROZEN FIRST")
claims=[
 ("DD-1","Distribution leg reproduces: 1,745 notes, TVD 0.1082, p < Bonferroni bar, NOT ARABIC FREQUENCY — margin over the 0.10 floor: 0.0082."),
 ("DD-2","Key leg reproduces: KEY HOLDS, modal A, tonal concentration 64.4%."),
 ("DD-3","Phrase leg reproduces: one survivor, FAEAAAFAAE, L=10, ×3, at 56:87/90/92; RAW == RECONSTRUCTED."),
 ("DD-4","The conditional-frame mechanism explains the survivor; 56:90/92 carry the same opening clause."),
 ("DD-5","The surah's fasila manufactures the survivor, as Surah 91's did in the precedent."),
 ("DD-6","The survivor exceeds the chance baseline under letter independence at the arm's own frequencies."),
 ("DD-7","Surah 56's joint coordinate is exceptional against ARM 2's background (other not-frequency surahs; 78 KEY HOLDS)."),
 ("DD-8","The BUILT is robust to the TVD floor and to the seating convention."),
 ("DD-9","The finding promotes from BUILT-as-tested to composition."),
]
for k,v in claims: para(f"{k}. {v}", space=1.2)
head("III. THE VERIFICATION — THE BUILT REPRODUCES ENTIRE")
para("The battery (native_value_deep_dive_battery.py) imports the native battery as a module and reads its published stream. RAW == RECONSTRUCTED: TRUE — streams/quran/Surah-56__arm2.txt (1,745 notes) equals the rebuilt stream exactly. Test 3': TVD 0.1082, chi-square 100.31, p = 2.16×10^-19 vs the Bonferroni bar 4.39×10^-4 — NOT ARABIC FREQUENCY; the margin over the floor is 0.0082, printed as commissioned. Test 1': KEY HOLDS — mode A (35.9%), ayah-agreement 74.0% over 96 ayahs, concentration 64.4%. Test 2: 43 maximal repeats; sieves (i) 21, (ii) 1, 8 testable, (iii) 5, (iv) 4 word-carried — one survivor, FAEAAAFAAE ×3, offsets 1570, 1623, 1665.")
row(["Occ.","Source","Anatomy"],[16,52,103],bold=True)
row(["1570","56:87","tail of tarji'unaha (…FAEA) + in (AA) + kuntum (FAAE)"],[16,52,103])
row(["1623","56:90","wa-amma (FAEA) + in (AA) + kana (FAA) + first note of min (E)"],[16,52,103])
row(["1665","56:92","identical to 56:90"],[16,52,103])
arabic("تَرْجِعُونَهَا إِن كُنتُمْ — وَأَمَّا إِن كَانَ مِنْ")
para("Corrected at their coordinates (the desk's by-reading note, marked not vanished): (1) 56:90 and 56:92 are NOT verbatim ayahs — the full ayah texts differ; what is verbatim is the opening clause WA-AMMA IN KANA MIN, four words carrying the whole string. (2) Occurrence 1 is a different conditional construction (IN KUNTUM, 'if you are') from occurrences 2–3 (IN KANA MIN, 'if he is among'); the only word all three share is IN itself.")
head("IV. THE FIRST COURT — THE PROJECTION'S MECHANICS (ARM 2)")
para("ARM 2 seats by value: seat A gathers values 1, 8, 50, 400… (alif, ha', nun, ta' among them). The reference through ARM 2 reads A 28.99% · B 20.43% · C 11.61% · D 9.55% · E 13.85% · F 10.06% · G 5.51%. Collision index of the corpus-empirical ARM 2 economy: q = 0.1964 (reference 0.1807; unit-local 0.2086; uniform 0.1429) — higher than the precedent seat's 0.1786; this arm concentrates the economy further (pooled A alone 33.4%). The survivor is FAEA | AA | FAAE-shaped in all three occurrences — a head that is not the same word (the tail of one verb at 87; wa-amma entire at 90/92), the conditional particle IN (AA, identical by identity), and differing tails. What coincides is the value-class walk of two different conditional openings — a collision in the precedent's accounting, wearing a formula's frame.")
head("V. THE SECOND COURT — THE FRAME AND THE RHYME")
para("The conditional frame (the carrier that holds): Surah 56's closing movement (ayahs 83–96) is a cascade of conditionals, and the survivor lives entirely inside it — one verbatim clause repeated (90 = 92 at the carrying clause) plus one seat-collision of a sibling conditional (87). Sieve (ii) missed it because the core-word LCS across all three occurrences is [IN] alone. It passed sieve (iv) not as a composition's differing vocabularies differ, but because a collision between two phrases is definitionally low in shared vocabulary — the finding's sharpest coordinate.")
para("The fasila (the carrier that does not hold): no total rhyme — 88 distinct final words over 96 ayahs, 37 distinct last-three-note tails, the largest at 11. The occurrences are ayah-initial/interior, not boundary spans. The fasila-preserving control (final words held, interior shuffled, 200 trials, seed 777) contained FAEAAAFAAE in 1 of 200 trials. DD-5 fails on evidence — and parts this finding from the precedent's mechanism.")
head("VI. THE THIRD COURT — CHANCE (ARITHMETIC SHOWN)")
para("Under letter independence (W = 1,736 windows at L = 10): corpus-empirical p(s) = 4.224×10^-7, lambda = 7.33×10^-4, P(>=3) = 6.6×10^-11; reference-Arabic P(>=3) = 1.3×10^-12; unit-local P(>=3) = 4.5×10^-10. The survivor exceeds every independence baseline — and independence cannot price the verbatim clause. Honest companions: expected colliding pairs at L=10 inside Surah 56 are 0.129 (corpus economy); corpus-wide across 114 surahs, 118.8 pairs are expected at L=10 under ARM 2. Controls (200 trials, seed 777): letter-shuffle — survivor 0/200; word-shuffle — the survivor reassembles in 8/200 (the surah's own word economy re-deals it); fasila-preserving — 1/200. Effective independent occurrences: two texts.")
head("VII. THE FOURTH COURT — BACKGROUND AND SENSITIVITY")
para("Background: ARM 2 holds a KEY in 78 of 114 surahs; MUSICAL PHRASE in 28; NOT ARABIC FREQUENCY in 9 — 53 (TVD 0.1333, conc 83.1%), 55 (0.1064, 94.0%), 56 (0.1082, 64.4%), 72 (0.1056, 74.3%), 78 (0.1221, 76.8%), 79 (0.1101, 100.0%), 81 (0.1198, NO KEY), 92 (0.1430, 93.4%), 94 (0.2246, NO KEY, n=103). All but 56 read PROSE REPEATS ONLY. Surah 56's TVD is second-lowest of the nine and its concentration the lowest of the class's KEY HOLDS — its uniqueness sits in the phrase leg alone. Sensitivity (coordinates, method not re-fit): the BUILT stands at TVD floors <= 0.1082 and falls at floors >= 0.11. Under seat = value mod 7, legs 3'/1' are identical (a one-seat relabelling) while FAEAAAFAAE occurs 0 times — the distinctive leg is convention-bound. DD-8 parts at both coordinates.")
head("VIII. VERDICTS — THE FIVE VERDICTS OVER THE FROZEN CLAIMS")
row(["Claim","Verdict","Ground"],[16,28,127],bold=True)
verdicts=[
 ("DD-1","VERIFIED","TVD 0.1082, p = 2.16×10^-19, reproduced; margin 0.0082"),
 ("DD-2","VERIFIED","KEY HOLDS, conc 64.4%, agreement 74.0%"),
 ("DD-3","VERIFIED","RAW == RECONSTRUCTED; ×3 at offsets 1570/1623/1665"),
 ("DD-4","VERIFIED","Conditional cascade; IN sole shared word; 90/92 clause verbatim (desk note corrected to clause level)"),
 ("DD-5","FAILS","No total fasila; occurrences not boundary spans; control 1/200"),
 ("DD-6","VERIFIED","P(>=3) = 6.6×10^-11 corpus economy; baseline's limit printed at §VI"),
 ("DD-7","DESCRIBED","TVD/concentration ordinary in-class; uniqueness is the phrase leg alone"),
 ("DD-8","PARTED","Stands <= 0.1082, falls >= 0.11; survivor convention-bound"),
 ("DD-9","FAILS","No promotion: one clause ×2 + one value-class collision. BUILT as tested; COLLISION-shaped as a finding"),
]
for c in verdicts: row(list(c),[16,28,127])
para("Tally: VERIFIED 5 · PARTED 1 · DESCRIBED 1 · FAILS 2 · NOT-SEATED 0. The BUILT stands untouched in the native instrument; as a finding it parts — legs 1'/3' are the arm's common weather, and leg 2, its only distinctive leg, is a collision over a conditional frame. Neither half vanishes.", style="B")
head("IX. TABVLA — THE FINDING × ITS COURTS")
row(["Seat","Value / coordinate"],[52,119],bold=True)
tab=[
 ("Notes (ARM 2)","1,745 — RAW == RECONSTRUCTED, TRUE"),
 ("Test 3'","TVD 0.1082 — margin 0.0082; falls at floor >= 0.11"),
 ("Test 1'","KEY HOLDS 64.4% — arm background 78/114"),
 ("Survivor","FAEAAAFAAE L=10 ×3 — offsets 1570/1623/1665"),
 ("Effective occurrences","2 texts (90/92 = one clause ×2)"),
 ("Chance","P(>=3) 6.6×10^-11; corpus-wide pairs 118.8 expected"),
 ("Controls","letter 0/200 · word 8/200 · fasila 1/200"),
 ("Alt convention","legs identical; survivor ×0"),
 ("Disposition","BUILT (instrument) · COLLISION-shaped (finding)"),
]
for c in tab: row(list(c),[52,119])
head("X. VESTIGATOR — THE REPRODUCTION CHECKS, NAMED")
para("V-1 stream integrity PASS. V-2 legs 3'/1' re-derived, every printed number reproduced PASS. V-3 survivor search, exactly 3 occurrences PASS. V-4 verbatim pair: full ayahs differ, opening clause identical — PASS as corrected, desk note marked in place. V-5 three 200-trial controls at seed 777 PASS as run, trial count printed as tolerance. V-6 floor/convention sweeps by the imported machinery PASS.")
head("XI. FULL SCALE OF INQUIRIES")
para("Who: the founder (conditional order, clause a); the native battery (the BUILT); the precedent Deep Dive (the form). The survivor's author is the text's own conditional cascade. What: one BUILT reproduced entire; one survivor decomposed; one promotion refused; two sensitivity coordinates. Where: Surah 56, offsets 1570/1623/1665; files in the Quran audit folder, native battery at ../native-tongue-abc/. When: 2026-12-08. Why: a BUILT is the program's strongest label and is owed a weighing, not an anointing. How: import of the law of record, stream reconstruction, three-economy baselines, three permutation controls, fasila census, class background, sensitivity sweeps. Open where open: other arms' BUILTs are the native battery's record — NOT REACHED here; the word-shuffle rate is weighed at 200 trials, its width unprinted beyond the count.")
head("XII. THE FOUR-ELEMENT TEST")
para("Inputs: the conditional order clause (a); the native battery's instrument, results, streams; Tanzil Uthmani v1.1 at its seat; the precedent as form. Processes: import not re-implementation; reconstruction; word-level anatomy; baselines; controls; census; sensitivity. Outputs: this instrument (.md), native_value_deep_dive_battery.py, native_value_deep_dive_output.txt, this PDF and its your_files copy. Tolerances: reproduction exact or the failure prints — met; controls at 200 trials printed at their size; the BUILT's label in its instrument changes never, the finding's promotion only on evidence — it did not promote.")
head("TABLE OF AUTHORITIES")
para("The Native-Tongue Notation Test (2026-12-08) — the finding under audit. THE ABC COLLISION — DEEP DIVE (2026-12-08) — the precedent form. PONTIFEX AND ABC — THE QURAN (Strand B) — untouched. Tanzil Project, Quran Text (Uthmani v1.1), CC-BY 3.0. The published general-Arabic letter-frequency table, as seated in the Quran battery.")
head("COLOPHON")
para("Generated by native_value_deep_dive_battery.py and the desk's weighing of its output — the conditional extension of the Arabic Scriptures Audit Program, fired by the founder's standing order of 2026-12-08, clause (a). Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice). The corpus is the tradition's; the BUILT is the battery's; the verdicts are the data's. Method of Science. Aim of Religion.")
para("All Rights Reserved without Prejudice.\nUnder the Authority of the Living Man, standing in his Reservation.", align="C", space=1)
para("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.", style="B", align="C", space=1)
para("93 — Live, Love, and let Love, Live.", align="C")
pdf.output(OUT_LOCAL); pdf.output(OUT_YOUR)
print(f"pages={pdf.pages_count} wrote {OUT_LOCAL} and {OUT_YOUR}")
# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
