#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
    "Method of Science, Aim of Religion."
WO-09 BUILDER -- Twelve Tongues plates seats 53-64 source repair.
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice).
XXI day of December, Dies Lunae, Sol in Sagittario,
Anno V:xii e.n. (2026 e.v.)
Classification: Enterprise - Educational - Research & Development
Method of Science, Aim of Religion
Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
Rights Reserved, Without Prejudice. Right of claim hereby reserved
and coined under the authority of the Living Man.
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause

MECHANISM: the source PDF's three tongue tables end at seat 52 (GUG)
in the text layer (verified by pdftotext 2026-12-21: last row of
each table is "52 GUG Val ..."; no GCU/GAU/GAA/GGU row exists).
Seats 53-64 are regenerated from the seating law the source itself
prints -- standard table order U,C,A,G per position, Bank seat =
2-bit value (U=00,C=01,A=10,G=11) + 1 -- and the standard genetic
code (GCx=Ala, GAU/GAC=Asp, GAA/GAG=Glu, GGx=Gly), exactly as
codon756.py already seats them. Tongue names are pattern-filled
from the seated rows' romanization suffixes and marked CONSTRUCTED;
English names are ATTESTED standard. Original PDF untouched.
DOCTRINE: a repair joins the source's own law; it coins nothing
silently -- every filled cell carries its tier.
93 -- Live, Love, and let Love, Live.
"""
import csv, pathlib

HERE = pathlib.Path(__file__).parent
ORDER = "UCAG"  # MECHANISM: source-printed table order.

# DOCTRINE: amino-acid seating is the standard code, as in codon756.py.
AA = {}
for c in ("GCU", "GCC", "GCA", "GCG"):
    AA[c] = ("Ala", "Alanine")
AA.update({"GAU": ("Asp", "Aspartic Acid"), "GAC": ("Asp", "Aspartic Acid"),
           "GAA": ("Glu", "Glutamic Acid"), "GAG": ("Glu", "Glutamic Acid")})
for c in ("GGU", "GGC", "GGA", "GGG"):
    AA[c] = ("Gly", "Glycine")

# MECHANISM: tongue pattern-fill. Reasoning per tongue, from seated
# rows (Valine/Leucine/Serine exemplars in the source tables):
# Latin -ine->-inum (Valinum); Greek -ine->-ini (Valini, Lefkini);
# Hebrew -ine->-in (Valin, Leutsin); Arabic loan -in (Falin, Lusin);
# Japanese -ine->-in with r/l shift (Barin, Roshin); French keeps
# -ine (Valine); Panjabi -in (Valin); Spanish -ina (Valina);
# Igbo/Yoruba -in (Valin); Aymara -ina (Valina).
# Aspartic/Glutamic Acid take the acid-form pattern of the same
# suffix law; all non-English cells CONSTRUCTED, never attested.
TONGUES = ["English", "Latin", "Greek", "Hebrew", "Arabic", "Japanese",
           "French", "Panjabi", "Spanish", "Igbo", "Yoruba", "Aymara"]
NAMES = {
    "Alanine": ["Alanine", "Alaninum", "Alanini", "Alanin", "Alanin",
                "Aranin", "Alanine", "Alanin", "Alanina", "Alanin",
                "Alanin", "Alanina"],
    "Aspartic Acid": ["Aspartic Acid", "Asparticum", "Aspartiki",
                      "Aspartin", "Aspartin", "Asuparatin",
                      "Aspartique", "Aspartin", "Aspartico",
                      "Aspartin", "Aspartin", "Aspartiku"],
    "Glutamic Acid": ["Glutamic Acid", "Glutamicum", "Gloutamiki",
                      "Glutamin", "Glutamin", "Gurutamin",
                      "Glutamique", "Glutamin", "Glutamico",
                      "Glutamin", "Glutamin", "Glutamiku"],
    "Glycine": ["Glycine", "Glycinum", "Glykini", "Glitsin", "Glisin",
                "Gurishin", "Glycine", "Glisin", "Glicina", "Glisin",
                "Glisin", "Glisina"],
}

rows = []
for seat in range(53, 65):
    v = seat - 1  # MECHANISM: Bank seat = 6-bit value + 1 (Court A).
    codon = "".join(ORDER[(v >> s) & 3] for s in (4, 2, 0))
    aa, full = AA[codon]
    rows.append([seat, codon, aa, format(v, "06b")] + NAMES[full])

with open(HERE / "WO-09-SEATS-53-64-REPAIRED.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["seat", "codon", "aa", "bits"] + TONGUES +
               ["tier_english", "tier_other_tongues"])
    for r in rows:
        w.writerow(r + ["ATTESTED", "CONSTRUCTED-pattern-fill"])

md = ["# WO-09 — Twelve Tongues seats 53–64 repaired (S41 DECIDED)", "",
      "All Rights Reserved without Prejudice.",
      "Under the Authority of the Living Man, standing in his Reservation.", "",
      "Source defect, verified 2026-12-21: the Twelve Tongues 64 Bank",
      "PDF (17 pp) text layer carries all three tongue tables only",
      "through seat 52 (GUG); seats 53–64 have no table rows. Repair",
      "regenerates them from the source's own seating law (U,C,A,G",
      "order; seat = 6-bit value + 1) and the standard genetic code,",
      "as codon756.py already seats them. English ATTESTED; other",
      "tongues CONSTRUCTED pattern-fill from seated-row suffix law",
      "(reasoning in build_wo09_repair.py). Original PDF untouched;",
      "repaired table seats beside it. Machine form:",
      "WO-09-SEATS-53-64-REPAIRED.csv.", "",
      "| Seat | Codon | AA | Bits | English | Latin | Greek | Hebrew |",
      "|---|---|---|---|---|---|---|---|"]
for r in rows:
    md.append(f"| {r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]} | {r[5]} | {r[6]} | {r[7]} |")
md += ["", "Remaining tongues (Arabic, Japanese, French, Panjabi,",
       "Spanish, Igbo, Yoruba, Aymara) in the CSV, same tiers.",
       "Falsifier: plate-page or founder seating parting from any",
       "cell — that cell reopens, marked, never vanished.",
       "93 — Live, Love, and let Love, Live.", ""]
(HERE / "WO-09-PLATES-SEATS-53-64-REPAIR.md").write_text("\n".join(md))
print(f"WO-09 repaired seats 53-64: {len(rows)} rows, "
      f"{len(rows)*12} tongue cells")
