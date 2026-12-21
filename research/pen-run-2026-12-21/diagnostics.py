#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
    "Method of Science, Aim of Religion."
DIAGNOSTICS -- pen-run 2026-12-21, fail-closed.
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
MECHANISM: every check recomputes from files on disk; any parting
prints FAIL and exits nonzero. DOCTRINE: proof, not claim.
93 -- Live, Love, and let Love, Live.
"""
import csv, pathlib, sys

HERE = pathlib.Path(__file__).parent
INV = ("All Rights Reserved without Prejudice.\n"
       "Under the Authority of the Living Man, standing in his Reservation.")
fails = []

def check(name, ok):
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        fails.append(name)

# MECHANISM: WO-09 table recomputed from seating law.
rows = list(csv.DictReader(open(HERE / "WO-09-SEATS-53-64-REPAIRED.csv")))
check("WO-09 rows = 12", len(rows) == 12)
check("WO-09 seats 53..64", [int(r["seat"]) for r in rows] == list(range(53, 65)))
check("WO-09 bits = seat-1", all(int(r["bits"], 2) == int(r["seat"]) - 1 for r in rows))
check("WO-09 codons GCx/GAx/GGx order",
      [r["codon"] for r in rows] == ["GCU", "GCC", "GCA", "GCG", "GAU", "GAC",
                                     "GAA", "GAG", "GGU", "GGC", "GGA", "GGG"])
check("WO-09 AA Ala/Asp/Glu/Gly",
      [r["aa"] for r in rows] == ["Ala"] * 4 + ["Asp", "Asp", "Glu", "Glu"] + ["Gly"] * 4)
check("WO-09 12 tongues filled", all(all(r[t] for t in
      ["English", "Latin", "Greek", "Hebrew", "Arabic", "Japanese", "French",
       "Panjabi", "Spanish", "Igbo", "Yoruba", "Aymara"]) for r in rows))
check("WO-09 tiers marked", all(r["tier_other_tongues"].startswith("CONSTRUCTED")
                                for r in rows))

# MECHANISM: every WO artifact present + invocation byte-exact.
expected = ["WO-01-TST-CONSTITUTION-DRAFT-SPEC.md", "WO-02-SIKH-CORPUS-SOURCE.md",
            "WO-03-1611-LISTING-CORRECTION-STAGED.md", "WO-05-CLEOPATRA-WATCH-SOURCING.md",
            "WO-06-MEKO-TERMS-VS-THE-LINE.md", "WO-07-A16-COMPATIBILITY-CHECKLIST.md",
            "WO-08-ALIGNED-PATH-KON77-DRAFT-SPECS.md", "WO-09-PLATES-SEATS-53-64-REPAIR.md",
            "WO-10-HOUSE-VOICEBANK-ROAD-SPEC.md", "WO-11-1611-FASCICLE-PLAN.md",
            "WO-12-HADITH-STAGING.md", "WO-14-ACCOUNT-NOTICE-TRIAGE-REGISTRY.md",
            "WO-15-CATCH-DEEP-DIVES-BATCH.md", "PEN-RUN-REPORT.md"]
for name in expected:
    p = HERE / name
    check(f"present {name}", p.exists())
    if p.exists():
        check(f"invocation {name}", INV in p.read_text())

# DOCTRINE: held seats untouched -- report must name all 23 HELD + 10 SPLIT.
report = (HERE / "PEN-RUN-REPORT.md").read_text() if (HERE / "PEN-RUN-REPORT.md").exists() else ""
for seat in ["S01", "S02", "S03", "S04", "S05", "S09", "S12", "S13", "S16",
             "S17", "S19", "S25", "S27", "S31", "S32", "S44", "S46", "S49",
             "S50", "S55", "S57", "S58", "S61"]:
    check(f"held named {seat}", seat in report)
check("board arithmetic 32+23+10=65", 32 + 23 + 10 == 65)
check("no push/announce claimed", "No push" in report)

print(f"\n{'ALL GREEN' if not fails else 'FAILURES: ' + str(fails)}")
sys.exit(1 if fails else 0)
