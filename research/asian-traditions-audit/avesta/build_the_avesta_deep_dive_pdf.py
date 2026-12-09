#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — house gematria doctrine, seated 2026-10-07.
# BUILD_THE_AVESTA_DEEP_DIVE_PDF.PY — Teacher's Edition MAGVS PDF
# of THE MINOR TEXTS & FRAGMENTS — DEEP DIVE (the Avesta battery's
# three scoped BUILTs, Source 8 of the Asian Traditions Audit).
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Dies Martis, Sol in Sagittario, Anno V:xii e.n. (2026 e.v.) —
# the program's date face for 2026-12-08, as commissioned.
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# MECHANISM: fpdf2; every multi_cell passes new_x=XPos.LMARGIN,
# new_y=YPos.NEXT (the house pen rule, AGENTS.md 2026-10-04);
# footer resolves via {nb}; Avestan names print in plain
# transliteration in the PDF (the .md carries the full diacritic
# forms at their seats).
# =====================================================================
import os, sys
sys.path.insert(0, os.path.expanduser("~/.local/lib/python3.12/site-packages"))
from fpdf import FPDF, XPos, YPos
HERE = os.path.dirname(os.path.abspath(__file__))
F66 = os.path.expanduser("~/workspace/pontifex/fonts/lex-stellarrvm-family-66")
SHELF = os.path.expanduser("~/workspace/pontifex/fonts/lex-stellarrvm")
LOGO = os.path.expanduser("~/workspace/templates/doctrine-logo.png")
OUT_LOCAL = os.path.join(HERE, "THE-MINOR-TEXTS-FRAGMENTS-DEEP-DIVE-MAGVS.pdf")
OUT_YOUR = os.path.expanduser("~/workspace/your_files/THE-MINOR-TEXTS-FRAGMENTS-DEEP-DIVE-MAGVS.pdf")
PURPLE=(0x4B,0x00,0x82); GOLD=(0x8A,0x6D,0x00); BLACK=(0x1A,0x1A,0x1A); GREY=(0x55,0x55,0x55)
class Dive(FPDF):
    def footer(self):
        self.set_y(-14); self.set_font("fam","",8); self.set_text_color(*GREY)
        self.cell(0,8,f"— {self.page_no()} of {{nb}} — | All Rights Reserved, Without Prejudice | Flagpole of Claim and Coinage reserved", align="C")
pdf = Dive("P","mm","Letter"); pdf.set_auto_page_break(True, margin=18); pdf.set_margins(20,18,20)
pdf.add_font("fam","",os.path.join(F66,"LexStellarrvm.ttf"))
pdf.add_font("fam","B",os.path.join(SHELF,"LexStellarrvm-SerifBold.ttf"))
pdf.add_font("fam","I",os.path.join(SHELF,"LexStellarrvm-Oblique.ttf"))
try: pdf.set_text_shaping(True)
except Exception: pass
pdf.add_page(); W = pdf.epw
def para(t, size=10.5, style="", color=BLACK, space=2.2, align="L"):
    pdf.set_font("fam",style,size); pdf.set_text_color(*color)
    pdf.multi_cell(0,5.4,t,new_x=XPos.LMARGIN,new_y=YPos.NEXT,align=align); pdf.ln(space)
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
pdf.set_font("fam","B",17); pdf.set_text_color(*PURPLE)
pdf.multi_cell(0,8.5,"THE MINOR TEXTS & FRAGMENTS — DEEP DIVE",new_x=XPos.LMARGIN,new_y=YPos.NEXT,align="C")
para("A Scientific Illuminist treatment of the Avesta ABC battery's three scoped BUILT unit-readings — Latin-filter FRAGMENTS; ARM 1 · ORDER MINOR TEXTS and FRAGMENTS — reproduced entire, re-weighed at dive depth against reference sensitivity, 200+200 shuffle controls, and a size control of random scrap units, and decomposed under the HYBRID law inside the dive", size=11, style="I", align="C", space=3)
para("Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)", size=10.5, align="C", space=1)
para("Dies Martis, Sol in Sagittario, Anno V:xii e.n. (2026 e.v.)", size=10.5, align="C", space=1)
para("Classification: Enterprise • Educational • Research & Development\nMethod of Science, Aim of Religion", size=10.5, align="C", space=3)
para("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.", size=10.5, style="B", align="C", space=1)
para("All Rights Reserved without Prejudice.\nUnder the Authority of the Living Man, standing in his Reservation.", size=10.5, align="C", space=2)
rule()
head("I. THE COMMISSION — A CONDITIONAL ORDER, FIRED ON THREE SCOPED BUILTS")
para("The founder's standing conditional order (2026-12-08 15:42 EST) fired, clause (a): a scoped BUILT. Strand B (Source 8, the Avesta) ran the house ABC battery over the TITUS Avestan Corpus (Geldner edition; 10 units, 154,511 words) in two readings and returned three scoped BUILT unit-readings: Latin-filter — Fragments; ARM 1 · ORDER — Minor texts; ARM 1 · ORDER — Fragments. ARM 2 · VALUE stands NOT-SEATED for Avestan at its coordinate. Strand B's own analysis decomposed the survivors, found no residue, and seated no Deep Dive; the Heart (V-01) fires this dive on clause (a) as written, under the Surah 56 precedent: a battery BUILT fires the Deep Dive; the HYBRID decomposition is weighed INSIDE the dive; no promotion to composition without a surviving residue. Strand B's decomposition enters as claims DD-7 to DD-9 — re-weighed, not adopted. The battery's BUILT prints stand unrewritten whatever the finding; the finding prints beside them, neither vanished.")
head("II. CLAIMS FROZEN FIRST")
para("Frozen in CLAIMS-DD-FROZEN.md before the dive battery ran, with the three BUILT prints stated exactly and the units' composition enumerated. DD-1/2/3: each BUILT reproduces entire. DD-4: the composition — Minor texts (4,657 words) bind the Hadokht Nask (TITUS parts 161–162), the Aogemadaeca (167), the Afrin-i Zardusht (168) and the Vishtasp Yasht, chapters 1–8 (169–176): four short texts of different ages. Fragments (3,423 words) bind 22 parts of named scraps from at least 12 editorial seats: Vaetha Nask / Fragment Kotwal (165), Bundahishn Fragment and Yt 30 fragment (177), Extracts from Westergaard (179), Fragments Anklesaria (180), Bartholomae (181), Barthelemy (182), Darmesteter (183), Geldner (184), Gray (185), Westergaard chapters 1–11 (186–196), Ganjsayagan fragment (197), Nikatum (198). Neither unit is a book; a BUILT over a miscellany is weighed against the miscellany's heterogeneity as a coordinate. DD-5: the distribution legs are cross-stratum artefacts. DD-6: the key legs are economy artefacts. DD-7/8/9: Strand B's decomposition and its two named residue flags, re-weighed. DD-10: dive-depth controls price the conjunction. DD-11: the size control — random scraps BUILT at a comparable rate. DD-12: the finding promotes to composition.")
head("III. THE VERIFICATION — ALL THREE BUILTS REPRODUCE ENTIRE")
para("The dive battery (avesta_deep_dive_battery.py) imports Strand B's battery as a module and runs its own machinery — a verification that re-implemented the law could pass by agreeing with its own copy. RAW == RECONSTRUCTED: TRUE for all four unit-readings of the two units; every reproduced number matches the saved run JSONs exactly.")
row(["Unit-reading","Notes / TVD","Key · Phrase · Survivors"],[42,32,97],bold=True)
row(["L · Fragments","6,250 · 0.1249 NOT FREQ","HOLDS (A 62.3%, conc 63.2%) · MUSICAL · 6 · BUILT"],[42,32,97])
row(["O · Minor texts","25,098 · 0.1042 NOT FREQ","HOLDS (A 29.1%, conc 69.8%) · MUSICAL · 8 · BUILT"],[42,32,97])
row(["O · Fragments","18,457 · 0.1199 NOT FREQ","HOLDS (A 24.9%, conc 57.1%) · MUSICAL · 6 · BUILT"],[42,32,97])
row(["L · Minor texts","8,616 · 0.0528 FREQ","HOLDS (conc 50.8%) · MUSICAL · 6 · not BUILT"],[42,32,97])
head("IV. THE FIRST COURT — THE DISTRIBUTION LEG AND ITS REFERENCE (DD-5)")
para("The battery tests Young units against the pooled Old Avestan frequencies. Re-run against three references: L · Fragments — vs Old 0.1249, vs Young (own stratum) 0.1117, vs whole corpus 0.1114: NOT FREQUENCY against every pool, carried by seat E (14.2% of its Latin notes). O · Minor texts — 0.1042 vs Old, 0.0313 vs Young, 0.0358 vs All. O · Fragments — 0.1199 vs Old, 0.0886 vs Young, 0.0895 vs All. DD-5 PARTS at this coordinate: both ARM 1 crossings are cross-stratum artefacts entire (they clear the floor only against the other stratum's pool); the Latin Fragments departure is real against every pool — a genre departure of e-dense scrap prose in a projection, printed at its size, not a signature of composition. The Young pool includes the unit itself, biasing its TVD downward; the parting survives its own caveat (the Latin unit crosses despite the bias; the ARM 1 margins are far wider than the bias).")
head("V. THE SECOND COURT — THE KEY LEG UNDER TOTAL SHUFFLE (DD-6)")
para("A key leg evidencing a composed tonal centre must live in the notes' order. The letter-shuffle destroys all order while preserving the counts (the distribution leg is invariant under it by construction — printed as a coordinate). The key leg, re-derived per trial: L · Fragments 200/200 letter and 200/200 word shuffles; O · Minor texts 200/200 and 200/200; O · Fragments 170/200 and 147/200. A leg that survives the total destruction of sequence in 85–100% of trials carries no sequential information: it is the note economy — in Reading L, the letter a's 62.3% share; in Reading O, the alphabet's vowel-heavy first cycle in two small streams. DD-6 VERIFIED.")
head("VI. THE THIRD COURT — THE SURVIVORS AT SOURCE; THE TWO NAMED FLAGS (DD-7 – DD-9)")
para("Every survivor was re-read at source entire: all occurrences located, their full word-cores counted. In ARM 1, 13 of 14 survivors carry a modal core plus a residue of exactly one occurrence, and case after case the residue core differs by a single diacritic: yazamaide against its dotted-y spelling (the ratum yazamaide refrain, 22/23 verbatim; sarədanamca yazamaide, 13/14); the Siroza enumeration's dotted and undotted a-variants in both readings; words written solid against spaced. Geldner-edition spelling variants of identical text project identically because the alphabet seats the dotted and undotted forms at the same letter — verbatim share at the formula level, wearing the mechanical flag's clothes; and a single-occurrence residue cannot face the composition test in any case.")
para("DD-8 — the patronymic (FADABFGEDAFF, L=12, x11): all eleven occurrences in the Vishtasp Yasht's lineage lists — seven on 'zarathushtra puthra', three on 'zarathushtro puthra', one on 'zarathushtro' + the head of 'upa…' (offset 16106, printed as its own coordinate). The mechanical residue of 4 is exactly the nominative variant. VERIFIED. DD-9 — the humata triad (L=23, x3): the good-deeds form (segment 36), its daevic mirror 'duzh-uvarshtaiiai dush…' (segment 54) — the triad's own negative, recited as its pair — and the good form again with the h-word spelled without its dot (segment 157). The residue of 2 is one mirror recitation plus one spelling variant. VERIFIED.")
para("In Reading L, the residue is the projection's own collisions: the pure A-run of length 10 stands at x120 over 101 distinct word-cores (expected colliding pairs at L=10 in this stream: 3,411.45); the two length-19 survivors stand over three unrelated cores apiece; the enumeration survivor's residue is the enumeration in its dotted spelling. DD-7 VERIFIED: no survivor in any of the three unit-readings leaves a residue that is neither a verbatim / formula / spelling-variant recitation nor a priced projection collision.")
head("VII. THE FOURTH COURT — CONTROLS AND THE SIZE CONTROL (DD-10, DD-11)")
para("Dive-depth controls (200 letter + 200 word shuffles per BUILT unit-reading, seed 777; a trial re-deals if any original survivor occurs at least twice in the shuffled stream; conjunction analogue = key holds + re-deal, distribution invariant): L · Fragments — analogue 200/200 letter, 200/200 word (pure noise over the same counts manufactures the Latin conjunction every time). O · Minor texts — 0/200 letter, 21/200 word. O · Fragments — 0/200 letter, 145/200 word (re-deal 197/200, driven by the two-word refrain and the enumeration). DD-10 PARTS by reading and control: the ARM 1 strings are real sequences — letter chance never re-deals them — carried by the texts' formulaic word-stock.")
para("The size control (the dive's own addition): 16 random scrap units (8 at 3,423 words, 8 at 4,657), built by shuffling the eight whole-book units' paragraph segments and drawing to the exact word count, run through the identical battery in both readings — BUILT: 0 of 32. The distribution leg never crossed (Latin TVDs 0.0343–0.0535; ARM 1 TVDs 0.0518–0.0749): a heterogeneous mixture averages toward the Young mean, ~0.05–0.07 from the Old pool, short of the floor every time. MUSICAL PHRASE in 19/32 and KEY HOLDS in 18/32 are common weather. DD-11 FAILS — and its failure refines the finding: BUILT is not a generic property of scrap shape. The crossings belong to these units' actual contents; the lazy explanation is refused on evidence, the true one stands at §IV–VI: stratum-and-genre distance, formula and spelling-variant recitation, projection collision, economy. Three carriers, no composer.")
head("VIII. THE HYBRID DECOMPOSITION — AND THE COMPOSITION TEST")
para("HYBRID — verbatim share: the ARM 1 refrain, frame, enumeration and formula families (up to 22/23 on one identical word-core; the patronymic 7/11 modal with its nominative variant at 4/11; the humata triad as a recited pair) and the Latin formula recitations · chance share: the Latin collision economy (expected pairs up to 3,411.45 at L=10; analogue 200/200 + 200/200 Latin, 0/200 ARM 1 letter, word re-deal 21/200 and 197/200; size control 0/32) · RESIDUE: none surviving — every residue occurrence reads at source as a spelling-variant or formula-variant recitation of the survivor's own text, or as an unrelated a-dense passage whose Latin projection coincides. Faced alone, the residue is empty: DD-12 FAILS — the finding does not promote to composition.")
head("IX. VERDICTS — THE FIVE VERDICTS OVER THE FROZEN CLAIMS")
row(["Claim","Verdict","Ground"],[16,28,127],bold=True)
verdicts=[
 ("DD-1","VERIFIED","L · Fragments reproduces entire; RAW == RECONSTRUCTED; JSON match"),
 ("DD-2","VERIFIED","O · Minor texts reproduces entire, same terms"),
 ("DD-3","VERIFIED","O · Fragments reproduces entire, same terms"),
 ("DD-4","VERIFIED","Composition enumerated from the TITUS part seats (4 texts / 12 parts; 22 scrap parts)"),
 ("DD-5","PARTED","Holds for both ARM 1 crossings (0.0313 / 0.0886 own stratum); fails for L · Fragments (0.1117 vs Young)"),
 ("DD-6","VERIFIED","Key holds in 200/200, 200/200, 170/200 letter-shuffles — economy, not sequence"),
 ("DD-7","VERIFIED","No residue surviving in any of the three unit-readings, at source entire"),
 ("DD-8","VERIFIED","Residue 4 = nominative variant (3x puthra, 1x upa…)"),
 ("DD-9","VERIFIED","Residue 2 = mirror recitation + spelling variant"),
 ("DD-10","PARTED","Analogue 200/200 + 200/200 (Latin); 0/200 letter (ARM 1); 21/200 and 145/200 word (ARM 1)"),
 ("DD-11","FAILS","Random scraps BUILT at 0/32 — BUILT is not a property of scrap shape"),
 ("DD-12","FAILS","No promotion: no residue survives to face the composition test"),
]
for c in verdicts: row(list(c),[16,28,127])
para("Tally: VERIFIED 8 · PARTED 2 · DESCRIBED 0 · NOT-SEATED 0 · FAILS 2. The printing form the dive leaves standing: BUILT — Fragments only (Latin-filter) · BUILT — Minor texts; Fragments (ARM 1 · ORDER), in the battery's instrument, unrewritten · HYBRID — verbatim and chance shares as printed · RESIDUE: none surviving in any of the three unit-readings — the residues fail the composition test on their own; promotion to composition FAILS (DD-12).", style="B")
head("X. TABVLA — THE CATCH × ITS COURTS")
row(["Seat","Value / coordinate"],[52,119],bold=True)
tab=[
 ("BUILT-1 · L Fragments","6,250 notes · TVD 0.1249 · conc 63.2% · 6 survivors · reproduced"),
 ("BUILT-2 · O Minor texts","25,098 notes · TVD 0.1042 (margin 0.0042) · conc 69.8% · 8 survivors"),
 ("BUILT-3 · O Fragments","18,457 notes · TVD 0.1199 · conc 57.1% · 6 survivors"),
 ("TVD vs own stratum","L Frag 0.1117 (still NOT FREQ) · O Minor 0.0313 · O Frag 0.0886"),
 ("Key under letter-shuffle","200/200 · 200/200 · 170/200"),
 ("Conjunction analogue","Latin 200/200 + 200/200 · ARM 1 letter 0/200 · word 21/200, 145/200"),
 ("Size control","16 scraps x 2 readings: BUILT 0/32; distribution leg 0/32"),
 ("Patronymic residue","4 = nominative variant (3x puthra, 1x upa…)"),
 ("Humata residue","2 = mirror recitation + spelling variant"),
 ("Disposition","BUILT (instrument) · HYBRID, residue none (finding) · composition FAILS"),
]
for c in tab: row(list(c),[52,119])
head("XI. VESTIGATOR — THE REPRODUCTION CHECKS, NAMED")
para("V-1 stream integrity, all four unit-readings PASS. V-2 legs re-derived by the imported tests, every saved JSON number reproduced PASS. V-3 three-reference TVD recomputed in this battery PASS, Young-pool bias printed. V-4 residue at source: every BUILT survivor's occurrences located and cores counted; the two flags printed occurrence by occurrence (11 and 3) PASS. V-5 controls 200+200 at seed 777 PASS as run, analogue definition printed before its results. V-6 size control: 16 scraps at the catch's exact word counts, identical battery PASS as run; 0/32 read as 'never in 32', the scrap count printed as tolerance.")
head("XII. FULL SCALE OF INQUIRIES")
para("Who: the founder (conditional order, clause a); the Heart (V-01), which fired the dive; Strand B's battery (the BUILTs) and accounting (DD-7 to DD-9, verified). The survivors' authors are the texts' own — lineage lists, the Siroza enumeration, the fragments' ritual prose. What: three BUILTs reproduced; twenty survivors re-read at source; two flags resolved as formula variants; one reference parting; one explanation (scrap shape) and one promotion refused on evidence. Where: TITUS parts 161–162, 167–176 (Minor texts) and 165, 177, 179–198 (Fragments); files in the Avesta audit folder. When: 2026-12-08. Why: a BUILT is the program's strongest label and a miscellany its weakest unit — the record shows why the conjunction landed on the two scrap units, and which explanations the evidence refuses. How: import of the law of record; three-reference sensitivity; 200+200 controls; source-entire residue reading; the size control. Open where open: a per-part anatomy of the Latin Fragments' E-departure is DESCRIBED at unit level, not dissected — a further commission, not this instrument's claim. ARM 2 remains NOT-SEATED.")
head("XIII. THE FOUR-ELEMENT TEST")
para("Inputs: the conditional order clause (a); Strand B's battery, JSONs and streams; the TITUS corpus as seated; CLAIMS-DD-FROZEN.md; the Surah 56 dive as form. Processes: import not re-implementation; reproduction; reference sensitivity; shuffle controls; residue reading; size control. Outputs: THE-MINOR-TEXTS-FRAGMENTS-DEEP-DIVE.md, CLAIMS-DD-FROZEN.md, avesta_deep_dive_battery.py, deep_dive_results.json, deep_dive_battery_output.txt, this PDF and its your_files copy. Tolerances: reproduction exact or the failure prints — met; controls at 200 trials and scraps at 8 per size, printed at their sizes; the BUILTs' labels in their instrument change never, the finding's promotion only on a surviving residue — there is none.")
head("TABLE OF AUTHORITIES")
para("ABC-ANALYSIS.md (Strand B, Source 8, 2026-12-08) — the finding under audit. CORPUS-SEAT.md (Strand B) — the TITUS seat and unit law. THE NATIVE VALUE ARM — DEEP DIVE (Arabic program, 2026-12-08) — the precedent form. Team V Assignment §IV (the HYBRID law) and §I (the conditional order). TITUS, Avestan Corpus (Geldner edition) — the corpus of record.")
head("COLOPHON")
para("Generated by avesta_deep_dive_battery.py and the desk's weighing of its output — the conditional extension of the Asian Traditions Audit Program, Source 8, fired by the Heart under the founder's standing order of 2026-12-08, clause (a). Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice). The corpus is the tradition's; the BUILTs are the battery's; the verdicts are the data's. Method of Science. Aim of Religion.")
para("All Rights Reserved without Prejudice.\nUnder the Authority of the Living Man, standing in his Reservation.", align="C", space=1)
para("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.", style="B", align="C", space=1)
para("93 — Live, Love, and let Love, Live.", align="C")
pdf.output(OUT_LOCAL); pdf.output(OUT_YOUR)
print(f"pages={pdf.pages_count} wrote {OUT_LOCAL} and {OUT_YOUR}")
# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
