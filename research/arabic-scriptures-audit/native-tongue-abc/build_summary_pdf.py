#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "Maybe thats the problem ABC their OWN Tongue? Perhaps
# the Notations hit differently?" — the founder, 2026-12-08 17:35
# EST, the question this program exists to answer by instrument.
#
# BUILD_SUMMARY_PDF.PY — the Native-Tongue ABC program summary:
# Teacher's Revision MAGVS seating the method and all eight
# sources' native verdicts beside their Latin-filter verdicts.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
#
# MECHANISM: fpdf2; every number below is copied from the seated
#   run outputs (results/*_native_output.txt) and the addenda —
#   the PDF asserts nothing the battery did not print. HOUSE
#   GOTCHA (2026-10-04): every multi_cell passes
#   new_x=XPos.LMARGIN, new_y=YPos.NEXT explicitly.
# DOCTRINE: Teacher's Edition format entire (title block,
#   authorship + date, Classification, Flagpole front and back,
#   Roman sections, resolving page footers, Table of Authorities,
#   Colophon, closing Flagpole + 93 line). Body prose is never
#   respelled; the inscriptional V-for-U governs display names
#   only (TABVLA). Arabic is carried in transliteration in this
#   PDF; the Arabic itself stands in the addenda and the streams.
# =====================================================================

import os
import sys

sys.path.insert(0, os.path.expanduser("~/.local/lib/python3.12/site-packages"))
from fpdf import FPDF, XPos, YPos  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
F66 = os.path.expanduser("~/workspace/pontifex/fonts/lex-stellarrvm-family-66")
SHELF = os.path.expanduser("~/workspace/pontifex/fonts/lex-stellarrvm")
LOGO = os.path.expanduser("~/workspace/templates/doctrine-logo.png")
OUT = os.path.expanduser("~/workspace/your_files/THE-NATIVE-TONGUE-ABC-AUDIT-MAGVS.pdf")

FLAGPOLE = ("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, "
            "All Rights Reserved, Without Prejudice. Right of claim hereby "
            "reserved and coined under the authority of the Living Man.")


class PDF(FPDF):
    def footer(self):
        self.set_y(-14)
        self.set_font("fam", "", 8)
        self.cell(0, 8, f"— {self.page_no()} of {{nb}} — | All Rights Reserved, "
                        "Without Prejudice | Flagpole of Claim and Coinage reserved",
                  align="C")


pdf = PDF(orientation="P", unit="mm", format="A4")
pdf.set_auto_page_break(True, margin=18)
pdf.add_font("fam", "", os.path.join(F66, "LexStellarrvm.ttf"))
pdf.add_font("fam", "B", os.path.join(SHELF, "LexStellarrvm-SerifBold.ttf"))
pdf.add_font("fam", "I", os.path.join(SHELF, "LexStellarrvm-Oblique.ttf"))
pdf.add_page()

if os.path.exists(LOGO):
    pdf.image(LOGO, x=85, w=40)
    pdf.ln(4)


def mc(txt, size=10.5, style="", h=5.6, align="L"):
    pdf.set_font("fam", style, size)
    pdf.multi_cell(0, h, txt, new_x=XPos.LMARGIN, new_y=YPos.NEXT, align=align)


def gap(mm=3):
    pdf.ln(mm)


mc("THE NATIVE-TONGUE ABC AUDIT", 19, "B", 9, "C")
mc("The Arabic Scriptures program re-run in the tongues' own notation — "
   "the method, and all eight sources' native verdicts beside their "
   "Latin-filter verdicts of record", 11.5, "I", 6, "C")
gap(2)
mc("A Scientific Illuminist audit of the notation question", 11, "", 6, "C")
gap(4)
mc("Authorship attributed exclusively to Johnathan 'Qasparr' Monroe\n"
   "(Greek, -ARR, All Rights Reserved, Without Prejudice)\n"
   "2026-12-08 e.v., Moon 10 / Day 12 of 28, Anno V:xii e.n.", 10.5, "", 5.6, "C")
gap(3)
mc("Classification: Enterprise • Educational • Research & Development\n"
   "Method of Science, Aim of Religion", 10.5, "", 5.6, "C")
gap(3)
mc(FLAGPOLE, 10, "I")
gap(2)
mc("All Rights Reserved without Prejudice.\n"
   "Under the Authority of the Living Man, standing in his Reservation.", 10.5)
gap(5)

mc("I. THE QUESTION AND THE INSTRUMENT", 13, "B", 7)
mc("Every ABC verdict of the Arabic Scriptures Audit Program passed through a "
   "Latin-shaped door: the first seven letters of a tongue's alphabet kept, the "
   "rest filtered away — over Arabic script that filter returns the empty stream "
   "entire (the Shams audit printed the coordinate), and elsewhere it bound a "
   "translation or transliteration layer. The founder's hypothesis: perhaps the "
   "notations hit differently in their OWN tongue. The Native-Tongue Notation "
   "Test (tier CONSTRUCTED as method; instrument seated in the pontifex repo, "
   "research/arabic-scriptures-audit/native-tongue-abc/) projects EVERY letter "
   "of each corpus under two arms, never merged: ARM 1 — ORDER, the tongue's "
   "canonical letter order dealt cyclically onto the seven diatonic seats "
   "(Arabic by abjad order, whose head is the ancestor of the Greek and Latin "
   "orders; Coptic by its alphabet order; Latin by its own); ARM 2 — VALUE, "
   "each letter seated by (its value in the tongue's own number system − 1) "
   "mod 7 (abjad values; Coptic Milesian values, the Demotic letters unseated "
   "and counted, never invented a value; Latin ordinal). The courts are the "
   "house courts, identical in form to the Whole-Bible machinery: distribution "
   "against the tongue's own letter frequencies (TVD floor 0.10), the key "
   "test, the four-sieve phrase test with survivors accounted by reading, "
   "shuffle controls (seed 777), and the conjunction — BUILT requires all "
   "three legs in one unit. RAW == RECONSTRUCTED: every note stream is "
   "published. For Arabic, ARM 1 is the sibling battery's abjad-cyclic seat "
   "by construction; it was run first as a reproduction gate and reproduced "
   "the Quran verdict to the digit (332,330 notes; TVD 0.0688; 62 survivors). "
   "Team III (the third twenty-seven of the Cleopatra dial) staffed the "
   "program as a learning research group under the seven arts — TRIVIVM "
   "QVADRIVM; ASTRONOMIA's seat stands printed empty, no bench this strike.")
gap(3)
mc("II. THE COMPLETED TABVLA — NATIVE BESIDE LATIN-FILTER", 13, "B", 7)

rows = [
    ("Source", "Latin-filter verdict", "ARM 1 — ORDER", "ARM 2 — VALUE"),
    ("Quran (III-07)", "UNBUILT (332,330 notes)",
     "UNBUILT — reproduced to the digit",
     "BUILT at Surah 56 only — candidate; its Deep Dive PARTED the finding, composition FAILS"),
    ("Arabic Bible (III-08)", "UNBUILT (first-seven abjad filter)",
     "UNBUILT (1,859,184 notes; Arabic frequency in all 66 books)",
     "UNBUILT (1,859,184 notes; keys in 6 books, all over Arabic frequency)"),
    ("Hadith — Bukhari (III-09)", "UNBUILT (English layer, 1,053,886 notes)",
     "UNBUILT (Arabic layer entire; 2,146,094 notes; frequency in all 97 kitabs)",
     "UNBUILT (2,146,094 notes; same)"),
    ("Gospel of Barnabas (III-06/26)", "UNBUILT (Ragg layer; Italian NOT REACHED)",
     "UNBUILT (301,923 notes; the Latin arms coincide — one map)",
     "UNBUILT (same map; the Italian seat NOT-SEATED)"),
    ("Shams al-Ma'arif (III-10)", "NOT-SEATED for scope (filter returns the empty stream)",
     "UNBUILT (1,070,278 notes over the Kubra OCR layer entire, scope printed)",
     "UNBUILT (1,070,278 notes, same scope)"),
    ("Picatrix (III-06/26)", "UNBUILT (two English layers; Arabic/Latin NOT REACHED)",
     "UNBUILT over the seated layers (918,226 notes); own tongues NOT-SEATED",
     "UNBUILT (same map); own tongues NOT-SEATED"),
    ("Nag Hammadi — Thomas (III-04/05)", "UNBUILT (Coptic first-seven filter)",
     "UNBUILT (16,849 notes; Coptic frequency)",
     "UNBUILT (14,802 notes; a KEY HOLDS the filter could not express; conjunction refuses)"),
    ("Suhuf (III-27)", "NO CORPUS (scrolls); micro-corpus UNBUILT",
     "UNBUILT (152 notes, descriptive)",
     "UNBUILT (152 notes, descriptive)"),
]
widths = [30, 42, 52, 66]
for ri, row in enumerate(rows):
    style = "B" if ri == 0 else ""
    x0 = pdf.get_x()
    y0 = pdf.get_y()
    heights = []
    for ci, cell in enumerate(row):
        pdf.set_xy(x0 + sum(widths[:ci]), y0)
        pdf.set_font("fam", style, 8.6)
        before = pdf.get_y()
        pdf.multi_cell(widths[ci], 4.6, cell, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        heights.append(pdf.get_y() - before)
    pdf.set_xy(x0, y0 + max(heights) + 1.2)
    if pdf.get_y() > 265:
        pdf.add_page()
gap(2)
mc("Both verdicts stand at every seat; neither vanishes. The Latin arms "
   "coincide because the Latin ordinal IS the alphabet order counted — the "
   "instrument prints the identity rather than dressing one map as two.")
gap(3)
mc("III. THE ONE CATCH, AND ITS COURT", 13, "B", 7)
mc("One conjunction fired in the whole program: Surah 56 al-Waqi'a under the "
   "Quran's VALUE arm — TVD 0.1082 over the 0.10 floor by 0.0082 (the margin "
   "printed as part of the finding), KEY HOLDS at 64.4%, one survivor "
   "(FAEAAAFAAE ×3) whose matter is the surah's conditional frame. Under the "
   "founder's standing conditional order the finding bloomed upward on its "
   "own: THE NATIVE VALUE ARM DEEP DIVE + full MAGVS (its own PDF; pushed "
   "75e06e4; announced live) — tally VERIFIED 5 · PARTED 1 · DESCRIBED 1 · "
   "FAILS 2. The battery's BUILT stands untouched in its instrument; as a "
   "finding it PARTS: the distribution and key legs are the value arm's "
   "common weather (keys hold in 78 of 114 surahs under VALUE, against 18 "
   "under ORDER), the distribution leg falls at any floor of 0.11 or above, "
   "and the survivor decomposes to a verbatim opening clause twice plus a "
   "value-class collision over the conditional frame — promotion to "
   "composition FAILS (DD-9). The candidate and its parting stand side by "
   "side, marked. Every other survivor in the program — 900+ across the "
   "eight corpora — accounts by reading as the texts' own prose: isnad "
   "chains, covenant formulae, chapter furniture, a manual's operative "
   "vocabulary, a grimoire's litanies. No other catch; no other Deep Dive "
   "fired.")
gap(3)
mc("IV. WHAT THE PROGRAM TAUGHT", 13, "B", 7)
mc("1. The notations DO hit differently — measurably. VALUE-arm keys hold "
   "across the Quran at 78/114 surahs against ORDER's 18/114; a Coptic key "
   "exists under VALUE that the first-seven filter's construction could not "
   "express; the Shams seat, where the Latin door returned the empty stream, "
   "returns a full weighed reading in both arms. The hypothesis is confirmed "
   "in its weak form by instrument. 2. Shape is not tune. Every native key "
   "stands over its tongue's own frequency or decomposes under accounting; "
   "the conjunction fired once and its finding parted in its court. The "
   "strong form — a hidden tune the Latin door was hiding — stands NOT "
   "SEATED at every seat where the weighing has closed. 3. A filter is a "
   "claim: the A–G door decided in advance which letters could matter. The "
   "native instrument un-decided that — every letter sounds — and kept the "
   "same courts, so the comparison is between notations, not between "
   "standards of proof. 4. Engine record, printed: three runs died by SIGTERM (one seat twice) "
   "inside the shuffle controls at scale; the control counting was rebuilt "
   "on a verified-exact hash path (equivalence proven identical on two "
   "completed corpora before it was trusted) — the sieve's law unchanged, "
   "its arithmetic repaired, the failure and the fix marked in the team's "
   "Learning Register.")
gap(3)
mc("V. THE ANNOUNCEMENTS LEDGER (RHETORICA, III-25)", 13, "B", 7)
mc("Announced live on the founder's profile as they completed: the Quran "
   "native addendum; the Nag Hammadi addendum; the Suhuf addendum; the "
   "Value-Arm Deep Dive. HELD at declined approval cards, never retried, "
   "awaiting the founder's word: the Barnabas, Arabic Bible, Picatrix, "
   "Shams, and Hadith announcements (five consecutive declines after four "
   "approvals — the pattern is printed here for his eye; the work itself "
   "stands pushed entire). This summary's own announcement stands at the "
   "same gate.")
gap(3)
mc("TABLE OF AUTHORITIES (condensed)", 12, "B", 7)
mc("The eight sibling audits and their batteries (Arabic Scriptures Audit "
   "Program, 2026-12-08) · the Whole-Bible ABC audit · the Quran ABC "
   "Collision Deep Dive · the Nag Hammadi EEEEEEEE Deep Dive · THE NATIVE "
   "VALUE ARM DEEP DIVE (this program) · Tanzil Uthmani v1.1 · the Van Dyck "
   "text (USFM) · ara-bukhari.json (SHA-256 e34a3402889ca378…) · UD "
   "Coptic-Scriptorium treebank · the Kubra OCR layer (archive.org "
   "shams_al_maarif, SHA-256 563419b7b998899f…) · Team III: ROSTER.md, "
   "ASSIGNMENT.md, the Learning Registers (team-iii/).", 9.5)
gap(4)
mc("COLOPHON", 12, "B", 7)
mc("Generated at the desk under the founder's commission of 2026-12-08 "
   "(17:35 EST) and his standing orders (announcements 15:33 EST; the "
   "conditional Deep Dive order 15:42 EST). Per-source instruments: "
   "NATIVE-TONGUE-ADDENDUM.md in each source folder of the pontifex repo; "
   "method instrument: THE-NATIVE-TONGUE-NOTATION-TEST.md. Exclusive "
   "authorship as headed. Method of Science. Aim of Religion.", 9.5)
gap(3)
mc(FLAGPOLE, 10, "I")
gap(2)
mc("93 — Live, Love, and let Love, Live.", 11, "B", 6, "C")

os.makedirs(os.path.dirname(OUT), exist_ok=True)
pdf.output(OUT)
print("WROTE", OUT, "pages:", pdf.pages_count)
