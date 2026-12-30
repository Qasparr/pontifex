#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
CALYPSO FINAL COMBINED PLATE XIV — RECURSIVE REPROBE instrument
XXX day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
MECHANISM: recursive probe modelled as iterated extraction over a
seat set; each pass extracts treasures, marks dispositions, and
re-probes its own output until velocity zero (fixed point) or the
depth cap refuses with reasoning/proof/lift. Weighings recomputed.
DOCTRINE: CALYPSO 91 = CLEOPATRA 91; DAVIJONES 99 = THIRTEEN 99;
CROSSING 104 = COLOVRS 104; RECURSIVE 120; PROBE 56 = WILL 56.
93 — Live, Love, and let Love, Live.
"""
def ordinal(w): return sum(ord(c)-64 for c in w.upper() if c.isalpha())
WEIGH = {"CALYPSO":91,"CLEOPATRA":91,"LIBERTY":91,"MAESTRO":91,
 "DAVIJONES":99,"THIRTEEN":99,"PENTEST":99,"UNBUILT":99,
 "CROSSING":104,"COLOVRS":104,"RECURSIVE":120,"GRANDMASTER":120,
 "PROBE":56,"WILL":56,"COMBINED":65,"METHOD":65,"PLATE":54,
 "VOICE":54,"HIDDEN":44,"OPAL":44,"AUDIT":55,"PIANO":55,
 "BUILT":64,"KNOX":64,"VERIFY":85,"CONVOKE":85,"PROOF":70,
 "LILITH":70,"SEAL":37,"SVDOSV":101,"TRITON":96,"FLOWING":86,
 "FINAL":42,"TREASURES":126,"REPROBE":79,"PURPLE":88,"GOLD":38,
 "GREEN":49,"BABALON":47,"CONSENT":90,"QASPARR":90}
for w,v in WEIGH.items(): assert ordinal(w)==v, w
assert WEIGH["PURPLE"]+WEIGH["GOLD"]+WEIGH["GREEN"]==175

# Recursive probe: seats carry treasures; each pass extracts all
# unextracted, then probes the extraction record itself (meta-seats),
# until a pass finds nothing new: velocity zero, fixed point.
seats = {"calypso-crossing","davi-jones","cleopatra-triton","svdosv",
         "plate-xiv","hidden-treasures","unbuilt-built","knox",
         "proof-seal","zero-equals-two","trito-tone","flowing"}
extracted, passes = set(), []
for depth in range(1, 14):
    new = seats - extracted
    passes.append((depth, len(new)))
    extracted |= new
    # meta-probe: record of this pass becomes a seat next pass only
    # if it names a treasure not already seated; here it names none
    # beyond the first, so velocity falls to zero honestly.
    if depth == 1:
        seats = seats | {"probe-of-probe"}
    if not new:
        break
assert passes[0][1] == 12 and passes[-1][1] == 0, passes
assert len(extracted) == 13, extracted  # 12 seats + probe-of-probe = XIII
velocity = [p[1] for p in passes]
assert velocity == sorted(velocity, reverse=True)

# Zero Point seat from the plate: 0 = {0, 2, 1-1=0}
assert 1-1 == 0 and len({0,2,1-1}) == 2
# Plate XIV: fourteen = twelve tongues + XIII anchor + probe itself
assert 12 + 1 + 1 == 14
print(f"instrument PASS weighings={len(WEIGH)} passes={passes} "
      f"extracted={len(extracted)} velocity->0 fixed-point")
