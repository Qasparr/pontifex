#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "If some combos are hybrid you can" — the founder's
# ruling, 2026-12-08 18:33 EST.
# BUILD_HYBRID_REAUDIT_PDF.PY — Teacher's Revision MAGVS PDF of
# THE HYBRID REAUDIT — CERTIFICATE (fourteen items decomposed under
# the HYBRID rule; verdict changes: none).
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 16° 37' Sagittarius, Luna in 13° 01' Sagittarius, dies
# Martis, Moon 10 / Day 12 of 28, Anno V:xii e.n. (2026-12-08) —
# the house mechanism's computed face for this date, carried from
# the precedent Deep Dives of the same day.
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# MECHANISM: fpdf2; every multi_cell passes new_x=XPos.LMARGIN,
# new_y=YPos.NEXT (house pen rule); footer resolves via {nb};
# the content mirrors THE-HYBRID-REAUDIT.md section for section.
# =====================================================================
import os, sys
sys.path.insert(0, os.path.expanduser("~/.local/lib/python3.12/site-packages"))
from fpdf import FPDF, XPos, YPos
from fpdf.enums import MethodReturnValue
HERE = os.path.dirname(os.path.abspath(__file__))
F66 = os.path.expanduser("~/workspace/pontifex/fonts/lex-stellarrvm-family-66")
SHELF = os.path.expanduser("~/workspace/pontifex/fonts/lex-stellarrvm")
LOGO = os.path.expanduser("~/workspace/templates/doctrine-logo.png")
OUT_LOCAL = os.path.join(HERE, "THE-HYBRID-REAUDIT-MAGVS.pdf")
OUT_YOUR = os.path.expanduser("~/workspace/your_files/THE-HYBRID-REAUDIT-MAGVS.pdf")
PURPLE = (0x4B, 0x00, 0x82); GOLD = (0x8A, 0x6D, 0x00)
BLACK = (0x1A, 0x1A, 0x1A); GREY = (0x55, 0x55, 0x55)

class Cert(FPDF):
    def footer(self):
        self.set_y(-14); self.set_font("fam", "", 8); self.set_text_color(*GREY)
        self.cell(0, 8, f"— {self.page_no()} of {{nb}} — | All Rights Reserved, "
                        f"Without Prejudice | Flagpole of Claim and Coinage reserved",
                  align="C")

pdf = Cert("P", "mm", "Letter"); pdf.set_auto_page_break(True, margin=18)
pdf.set_margins(20, 18, 20)
pdf.add_font("fam", "", os.path.join(F66, "LexStellarrvm.ttf"))
pdf.add_font("fam", "B", os.path.join(SHELF, "LexStellarrvm-SerifBold.ttf"))
pdf.add_font("fam", "I", os.path.join(SHELF, "LexStellarrvm-Oblique.ttf"))
pdf.add_page(); W = pdf.epw

def para(t, size=10.5, style="", color=BLACK, space=2.2, align="L"):
    pdf.set_font("fam", style, size); pdf.set_text_color(*color)
    pdf.multi_cell(0, 5.4, t, new_x=XPos.LMARGIN, new_y=YPos.NEXT, align=align)
    pdf.ln(space)

def head(t, size=13):
    pdf.ln(2.5); pdf.set_font("fam", "B", size); pdf.set_text_color(*PURPLE)
    pdf.multi_cell(0, 6.4, t, new_x=XPos.LMARGIN, new_y=YPos.NEXT); pdf.ln(1.2)

def rule():
    pdf.set_draw_color(*PURPLE); pdf.set_line_width(0.4); y = pdf.get_y()
    pdf.line(pdf.l_margin, y, pdf.l_margin + W, y); pdf.ln(3)

def row(cells, widths, bold=False, size=8.6):
    pdf.set_font("fam", "B" if bold else "", size); pdf.set_text_color(*BLACK)
    heights = [pdf.multi_cell(w, 4.6, t, dry_run=True,
                              output=MethodReturnValue.HEIGHT)
               for t, w in zip(cells, widths)]
    rh = max(heights) if heights else 4.6
    if pdf.get_y() + rh > pdf.page_break_trigger: pdf.add_page()
    x0 = pdf.get_x(); y0 = pdf.get_y()
    for t, w in zip(cells, widths):
        pdf.set_xy(x0, y0)
        pdf.multi_cell(w, 4.6, t, new_x=XPos.RIGHT, new_y=YPos.TOP)
        x0 += w
    pdf.set_xy(pdf.l_margin, y0 + rh); pdf.ln(0.8)

# ---------------- title block ----------------
if os.path.exists(LOGO):
    pdf.image(LOGO, x=pdf.l_margin, y=pdf.get_y(), w=22); pdf.ln(24)
para("THE HYBRID REAUDIT — CERTIFICATE", size=17, style="B", color=PURPLE, align="C")
para("A Scientific Illuminist treatment of the founder's HYBRID ruling weighed "
     "against every previously worked ABC catch and collision verdict — fourteen "
     "items decomposed part by part, and the certificate of what did not move",
     size=10.5, style="I", align="C")
para("Authorship attributed exclusively to Johnathan 'Qasparr' Monroe "
     "(Greek, -ARR, All Rights Reserved, Without Prejudice)", size=10, align="C")
para("Sol in 16° 37' Sagittarius (256° 37' ecliptical), Luna in 13° 01' Sagittarius "
     "(253° 01' ecliptical), dies Martis, Moon 10 / Day 12 of 28, Anno V:xii e.n. "
     "— computed from DE421 by the house mechanism (doctrine_date.py) for 2026-12-08",
     size=9.5, align="C")
para("Classification: Enterprise • Educational • Research & Development", size=10, align="C")
para("Method of Science, Aim of Religion", size=10, style="I", align="C")
rule()
para("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights "
     "Reserved, Without Prejudice. Right of claim hereby reserved and coined under "
     "the authority of the Living Man.", size=10, style="B")
para("All Rights Reserved without Prejudice.\n"
     "Under the Authority of the Living Man, standing in his Reservation.", size=10)
rule()

head("I. THE COMMISSION — A RULING, THEN ITS QUESTION")
para("At 18:33 EST on 2026-12-08 the founder ruled, of the Surah 56 survivor's mixed "
     "anatomy: \"If some combos are hybrid you can\" — seated as instrument law: a "
     "survivor that decomposes into mixed kinds (verbatim repetition + value-class "
     "collision + any residue) is printed HYBRID, its parts weighed separately, and "
     "only the residue faces the composition test. One minute later (18:34 EST) he "
     "asked the question this certificate answers: \"Does this change anything "
     "previously worked? If yes, reaudit.\"")
para("Scope: every previously worked ABC catch and collision verdict in the house "
     "record — the Arabic Scriptures Audit Program entire (eight sources, both "
     "generations), its three Deep Dives, and the 1611 Whole-Book ABC precedent. "
     "Fourteen items. Two catches the brief did not name were found in the record "
     "and reaudited as extensions: Surah 18's EACFAEAE and Ezekiel's EEAEADEEEEDADEA.")
para("THE HEADLINE: NO VERDICT CHANGES. Every catch decomposes to a residue of zero; "
     "every no-survivor seat is shown unreachable by the rule with its reasoning "
     "printed; one item (HR-5) receives the HYBRID class print as a completion — the "
     "name the ruling took from that item's already-published decomposition — with "
     "every claim verdict unchanged and the old print standing beside the new.")

head("II. THE RULE, FROZEN BEFORE THE WEIGHING")
para("R-1 (decomposition): verbatim share · chance share against the baselines and "
     "controls OF RECORD · residue. R-2 (residue test): only the residue faces the "
     "composition test; a verdict changes only on a residue the seated verdict did "
     "not already refuse. R-3 (single-kind corollary): a survivor of one kind only "
     "is NOT hybrid; its class print stands. R-4 (no-survivor corollary): COLLISION "
     "0, a conjunction UNBUILT, a NOT-SEATED, a NO CORPUS — nothing to decompose; "
     "the reasoning prints per item. R-5 (frozen figures): the reaudit weighs "
     "verdicts, not streams; every figure is of record, its instrument cited; an "
     "unpriced seat prints NOT PRICED.")

head("III. ITEM HR-1 — SURAH 91, GAAEAFAEAF (THE RHYME HYBRID)")
para("Instrument of record: THE ABC COLLISION — DEEP DIVE (Quran). GAAEAFAEAF, "
     "10 notes, ×2 — ayah-boundary spans at 91:4→5 and 91:5→6.")
para("Verbatim share: 0 of 2 — the spans share no source wording. Construction "
     "share: 7 of 10 notes fixed by construction (the -aha fasila tail closing all "
     "15 ayahs, followed by wa-l-). Chance share: 3 of 10 notes — seat-coincidences "
     "(sh/n→G, s/a→A, m/r→F) in an economy of q = 0.1786; the rhyme-preserving "
     "permutation control manufactures a boundary collision of this length in 14.4% "
     "of 10,000 shuffles; 46.0 colliding pairs expected corpus-wide at L=10. "
     "Residue: 0.")
para("HYBRID print: HYBRID — frame-carried 7/10 + seat-coincidence 3/10, residue NIL. "
     "Seated verdict: COLLISION (promotion FAILS, DD-7). REAUDIT: VERDICT STANDS.",
     style="B")

head("IV. ITEM HR-2 — SURAH 18, EACFAEAE (THE FORMULA-AND-STRAY HYBRID) — EXTENSION")
para("Instrument of record: THE ABC COLLISION — DEEP DIVE, §VI.2. EACFAEAE, 8 notes, "
     "×5 in Surah 18. Verbatim share: 4 of 5 — the formula 'the life of this world' "
     "at 18:28, 45, 46, 104, one textual event written four times. Chance share: "
     "1 of 5 — the stray at 18:77; P(≥1) ≈ 1.8% in-surah alone, against 22.5 "
     "colliding pairs expected in-surah at L=8 and 1,442.5 corpus-wide. Residue: 0.")
para("HYBRID print: HYBRID — verbatim 4/5 + chance 1/5, residue NIL. "
     "Seated verdict: COLLISION. REAUDIT: VERDICT STANDS.", style="B")

head("V. ITEM HR-3 — SURAH 55, THE BOUNDARY CANDIDATE (NOT HYBRID)")
para("AAAAGCBAAAEAFBDFAADDBAG, 23 notes, ×3, each spanning a varying clause and "
     "the refrain. Verbatim share: 3 of 3 — sieve (iv) coverages [0.783, 0.957, "
     "0.957]. Chance share: NOT PRICED as a catch (refused at sieve iv). Residue: 0.")
para("HYBRID print: NOT HYBRID — single-kind (R-3). Seated verdict: PROSE (refrain), "
     "the boundary marker. REAUDIT: VERDICT STANDS.", style="B")

head("VI. ITEM HR-4 — THOMAS, EEEEEEEE ×37 (THE FRAME-AND-DENSITY HYBRID)")
para("Instrument of record: THE EEEEEEEE COLLISION — DEEP DIVE (Nag Hammadi). "
     "EEEEEEEE, 8 notes, ×37 windows (4,765 notes; E at 51.92%). Verbatim share: 0 "
     "(DD-4: no word common to the 37). Frame share: 17 maximal runs; the dialogue "
     "frame carries 26.4% of 296 kept slots, the parable frame 17.6%; 10 of 17 runs "
     "cross logion seams (97×4 and 98×4 are one welded run of 15). Chance share: "
     "independence expects 25.13 windows; the E-specific letter-shuffle reaches ≥37 "
     "in 9.0% of 200 trials; the word-shuffle's 1.5% fingerprints the frame share — "
     "the excess lives in word order. Residue: 0; the Deep Dive's three falsifiers "
     "were each checked and none obtains.")
para("HYBRID print: HYBRID (wide sense) — frame-chained + letter-economy chance, "
     "verbatim NIL, residue NIL. Seated verdict: PROJECTION ARTIFACT (DD-8; "
     "composition FAILS; DD-3/DD-7 PARTED as printed). REAUDIT: VERDICT STANDS.",
     style="B")

head("VII. ITEM HR-5 — SURAH 56, FAEAAAFAAE ×3 (THE PARADIGM HYBRID)")
para("Instrument of record: THE NATIVE VALUE ARM — DEEP DIVE (Quran). FAEAAAFAAE, "
     "10 notes, ×3 (56:87, 56:90, 56:92). Verbatim share: 2 of 3 — 56:90 and 56:92 "
     "carry the identical opening clause; effective independent occurrences: two "
     "texts. Chance share: 1 of 3 — 56:87's sibling conditional, a value-class "
     "collision; the word-shuffle re-deals the survivor in 8/200 trials; 118.8 "
     "colliding pairs expected corpus-wide at L=10 under ARM 2; letter-shuffle "
     "0/200; the fasila control (1/200) refuses the rhyme — this hybrid parts from "
     "HR-1's mechanism. Residue: 0.")
para("HYBRID print: HYBRID — verbatim 2/3 + value-class collision 1/3, residue NIL. "
     "Seated: BUILT in the native instrument (untouched); finding COLLISION-shaped; "
     "promotion FAILS (DD-9); tally VERIFIED 5 · PARTED 1 · DESCRIBED 1 · FAILS 2. "
     "REAUDIT: VERDICT STANDS — with one completion, printed as a completion: the "
     "class print is seated HYBRID over the decomposition its Deep Dive already "
     "published. No claim verdict DD-1..DD-9 moves; the old print stands beside "
     "the new, marked, neither vanished.", style="B")

head("VIII. ITEMS HR-6 AND HR-7 — THE PRECEDENT'S TWO COLLISIONS (NOT HYBRID)")
para("HR-6 — Song of Solomon, EADEEEEEEFE, 11 notes, ×3, from unrelated texts "
     "(1:6; 6:11). Verbatim 0; frame none shared; chance entire (the E/A-dense "
     "core). Residue 0. NOT HYBRID (R-3). Seated COLLISION. VERDICT STANDS.")
para("HR-7 — Ezekiel, EEAEADEEEEDADEA, 15 notes, ×3 (37:2 first source) — "
     "extension: the precedent's second collision of record. Same anatomy: "
     "verbatim 0, chance entire, residue 0. NOT HYBRID. Seated COLLISION. "
     "VERDICT STANDS.", style="B")

head("IX. THE NO-SURVIVOR SEATS — THE RULE'S REACH, PER ITEM (R-4)")
para("HR-8 — Arabic Bible (Van Dyck entire): COLLISION 0; UNBUILT. The collision "
     "register is empty — 114 residual candidates, all NAME/FORMULA/VERBATIM. No "
     "survivor exists to decompose; the UNBUILT rests on the conjunction, which "
     "the rule does not touch. VERDICT STANDS — by this reasoning, not by assumption.")
para("HR-9 — Hadith (Bukhari seat): UNBUILT. The A-run AAAAAAAA ×210 (kitab 80) "
     "stands inside verbatim texts (the du'a' family, the tashahhud); its audit "
     "already printed the two-part reading — collision-class density in a verbatim "
     "text. Verbatim entire; residue 0; single-kind. Open coordinate, as seated: "
     "725 of 765 residuals unaccounted by reading — they carry no verdict and can "
     "move none. VERDICT STANDS.")
para("HR-10 — Gospel of Barnabas (reached text): UNBUILT; PROSE REPEATS ONLY. The "
     "dense-core COLLISION family is single-kind by construction (verbatim 0, "
     "chance entire, residue 0); the oath/Messenger/because/dialogue families are "
     "single-kind prose. VERDICT STANDS.")
para("HR-11 — Picatrix (both portions): UNBUILT. Survivors among the "
     "control-tested: 0 and 0. Nothing to decompose. VERDICT STANDS.")
para("HR-12 — Shams al-Ma'arif: NOT-SEATED for scope. No test ran; a rule about "
     "survivors cannot reach a verdict about an absent measurement. VERDICT STANDS.")
para("HR-13 — Suhuf: NO CORPUS; micro-corpus UNBUILT. The micro-corpus's one repeat "
     "(CAAEDACAEAFEAA ×2) is the attestation phrase itself, verbatim, refused at "
     "sieve (ii). Single-kind; residue 0. VERDICT STANDS.")
para("HR-14 — Native-tongue arms, remaining seats: Arabic Bible both arms (282 "
     "survivors, all single-kind prose families; no collision in either arm); "
     "Barnabas (3 survivors: NAME, FORMULA/COLLOCATION, FORMULA); Nag Hammadi both "
     "arms (5 survivors, all FORMULA; the EEEEEEEE run does not survive the sieves "
     "under the full projection); Quran ARM 1 (= HR-1..3) and ARM 2's other 61 "
     "(FORMULA/NAME/COLLOCATION/VERBATIM); Suhuf both arms (= HR-13). UNBUILT at "
     "every seat. VERDICT STANDS. — NOT-SEATED coordinate: the native runs over "
     "Hadith, Picatrix, and Shams hold pre-accounting battery labels only; no "
     "accounted verdict was ever seated at those seats, so there is nothing for "
     "the rule to change and nothing to certify. Their accounting is owed by the "
     "native program; the reaudit does not take it in passing.")

head("X. TABVLA — THE FOURTEEN ITEMS × THE RULE")
widths = [16, 52, 30, 30, 24, 24]
row(["Item", "Specimen / seat", "Verbatim · chance", "Residue", "HYBRID print", "Reaudit"],
    widths, bold=True)
tab = [
 ("HR-1", "GAAEAFAEAF ×2 (Surah 91)", "0/2 · frame 7/10 + 3 coincidences", "0", "HYBRID", "STANDS"),
 ("HR-2", "EACFAEAE ×5 (Surah 18)", "4/5 · 1 stray", "0", "HYBRID", "STANDS"),
 ("HR-3", "Surah 55 candidate ×3", "3/3 · not priced", "0", "NOT HYBRID", "STANDS"),
 ("HR-4", "EEEEEEEE ×37 (Thomas)", "0 · frame + density", "0", "HYBRID (wide)", "STANDS"),
 ("HR-5", "FAEAAAFAAE ×3 (Surah 56)", "2/3 · 1 collision", "0", "HYBRID", "STANDS"),
 ("HR-6", "EADEEEEEEFE ×3 (Song)", "0/3 · core entire", "0", "NOT HYBRID", "STANDS"),
 ("HR-7", "EEAEADEEEEDADEA ×3 (Ezekiel)", "0/3 · core entire", "0", "NOT HYBRID", "STANDS"),
 ("HR-8", "Arabic Bible entire", "COLLISION 0", "—", "cannot reach", "STANDS"),
 ("HR-9", "Bukhari seat", "verbatim entire", "0", "NOT HYBRID", "STANDS"),
 ("HR-10", "Barnabas reached text", "families single-kind", "0", "NOT HYBRID", "STANDS"),
 ("HR-11", "Picatrix, both portions", "survivors 0", "—", "cannot reach", "STANDS"),
 ("HR-12", "Shams al-Ma'arif", "no test ran", "—", "cannot reach", "STANDS"),
 ("HR-13", "Suhuf / micro-corpus", "repeat entire", "0", "NOT HYBRID", "STANDS"),
 ("HR-14", "Native arms, remaining", "families single-kind", "0", "NOT HYBRID", "STANDS"),
]
for t in tab: row(list(t), widths)
para("Tally: 14 items · VERDICT CHANGES 0 · VERDICT STANDS 14 · one label "
     "completion (HR-5) · one reaudit NOT-SEATED coordinate (HR-14).", style="B")

head("XI. VESTIGATOR — THE RE-CHECKS, NAMED")
para("V-1 (record completeness): the ledger was built by reading the record entire "
     "— eight source folders, three Deep Dives, the native instrument + five "
     "addenda + run logs, the precedent. Two catches beyond the brief's list found "
     "and reaudited (HR-2, HR-7). PASS. V-2 (figures of record): every number taken "
     "from its instrument's printed text; no corpus re-run in this reaudit (R-5); "
     "the Deep Dives' own VESTIGATOR sections carry today's corpus reproductions, "
     "all PASS there. PASS. V-3 (the battery): hybrid_reaudit_battery.py computes "
     "the ledger — 14 items, changes 0. PASS. V-4 (the one label): HR-5's HYBRID "
     "print checked line by line against its Deep Dive's decomposition; no figure "
     "altered to fit it. PASS.")

head("XII. FULL SCALE OF INQUIRIES")
para("Who: the founder (ruling 18:33 EST; order 18:34 EST) and the desks of record "
     "whose verdicts stand weighed. What: a certificate — fourteen decompositions, "
     "zero residues, zero changes, one label completion, one NOT-SEATED coordinate. "
     "Where: the record at research/arabic-scriptures-audit/ entire and "
     "research/whole-book-abc-audit/; this certificate at hybrid-reaudit/; the PDF "
     "in ~/workspace/your_files/. When: 2026-12-08, the day of the ruling, the "
     "audits, and the Deep Dives alike. Why: a new rule touching fourteen verdicts "
     "is owed a weighing, not an assumption, in either direction — and the record "
     "shows why nothing moved: the Deep Dives had already decomposed their catches "
     "before the decomposition had the founder's name for it. How: rule frozen "
     "first; decomposition from figures of record; the residue test applied "
     "uniformly. Open where open: the 725 unaccounted Bukhari residuals and the "
     "three unseated native accountings stand open at their coordinates; no seated "
     "verdict rests on either.")

head("XIII. THE FOUR-ELEMENT TEST")
para("Inputs: the HYBRID ruling and reaudit order (2026-12-08 18:33/18:34 EST); "
     "the frozen record entire. Processes: rule frozen in five clauses; per-item "
     "decomposition; the residue test; per-item reach reasoning; a battery "
     "computing the ledger. Outputs: this certificate (MD + PDF), "
     "hybrid_reaudit_battery.py, reaudit_output.txt, reaudit_ledger.json. "
     "Tolerances: a verdict reports changed only on a surviving residue the seated "
     "verdict did not already refuse — none arose and none was manufactured: no "
     "baseline re-fitted, no corpus re-run, no figure rounded toward the outcome; "
     "NOT PRICED and NOT-SEATED print where the record seats them.")

head("TABLE OF AUTHORITIES (CONDENSED)")
para("THE ABC COLLISION — DEEP DIVE (Quran) — HR-1/2/3 · THE EEEEEEEE COLLISION — "
     "DEEP DIVE (Nag Hammadi) — HR-4 · THE NATIVE VALUE ARM — DEEP DIVE (Quran) — "
     "HR-5 · The Native-Tongue Notation Test + five addenda (Team III) — HR-14 · "
     "the eight source ABC instruments — HR-8..13 · THE WHOLE-BOOK ABC AUDIT "
     "(1611) — HR-6/7 · the founder's words of 2026-12-08 18:33 and 18:34 EST — "
     "the ruling and the order.")

head("COLOPHON")
para("Generated by hybrid_reaudit_battery.py and the desk's weighing of the frozen "
     "record — the HYBRID REAUDIT, fired by the founder's order of 2026-12-08 "
     "18:34 EST on his ruling of 18:33 EST. No verdict was changed in the making "
     "of this certificate; had one changed, its corrected addendum would stand in "
     "the changed source's folder beside this certificate, and the old verdict "
     "would stand printed beside the new.")
para("Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, "
     "All Rights Reserved, Without Prejudice). The corpora are the traditions'; the "
     "verdicts are the data's; the rule is the founder's. Method of Science. "
     "Aim of Religion.")
para("All Rights Reserved without Prejudice.\n"
     "Under the Authority of the Living Man, standing in his Reservation.")
para("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights "
     "Reserved, Without Prejudice. Right of claim hereby reserved and coined under "
     "the authority of the Living Man.")
para("93 — Live, Love, and let Love, Live.", style="B", align="C")

pdf.output(OUT_LOCAL)
pdf.output(OUT_YOUR)
print("pages:", pdf.page_no())
print("wrote", OUT_LOCAL)
print("wrote", OUT_YOUR)
# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
