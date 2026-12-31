#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
PRINCESS BRIDE — MAGVS probe instrument
XXX day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
MECHANISM: English ordinal weighings asserted exact; court grid
counted 4x3=12 plus XIII anchor; frame story counted two seats.
DOCTRINE: PRINCESS 103 = SIGILLVM; BRIDE 38 = GOLD;
WESTLEY 109 = THRESHOLD; INCONCEIVABLE 114 = SOVEREIGN;
TO BLAVE 77 = AXONEME.
93 — Live, Love, and let Love, Live.
"""
def o(w):
    """MECHANISM: English ordinal A=1..Z=26 letters only."""
    return sum(ord(c)-64 for c in w.upper() if c.isalpha())
CHECKS=[("PRINCESS",103),("SIGILLVM",103),("MONTOYA",103),("BRIDE",38),("GOLD",38),("MAX",38),("FIRE",38),("BUTTERCUP",126),("WESTLEY",109),("THRESHOLD",109),("WITNESS",109),("UNUSUAL",109),("INCONCEIVABLE",114),("SOVEREIGN",114),("FLORIN",74),("FLAGPOLE",74),("GUILDER",76),("INVOKE",76),("REVENGE",76),("SICILIAN",76),("WISH",59),("BLEATS",59),("FINGER",59),("SIZE",59),("LOVE",54),("VOICE",54),("INIGO",54),("FEZZIK",83),("VIZZINI",115),("MOMENTVM",115),("HUMPERDINCK",122),("PIRATE",69),("RHYME",69),("REINER",69),("STORY",97),("ROBERTS",97),("IOCANE",47),("BABALON",47),("ROUS",73),("COUNT",73),("KUMARI",73),("DESPAIR",72),("MARRIAGE",72),("SWAMP",72),("WITS",71),("HANDSHAKE",71),("TRUE",64),("VOCARE",64),("MIRACLE",61),("CASTLE",60),("BATTLE",60),("FENCING",58),("KISS",58),("FATHER",58),("GIANT",51),("SWORD",79),("PREPARE",79),("INSANITY",111),("CONVERGENCE",111),("GOLDMAN",66),("JANVS",66),("CHRISTOPHER",139),("CURIOSITY",139)]
for w,v in CHECKS: assert o(w)==v,(w,o(w),v)
assert o("PRINCESS")+o("BRIDE")==141
assert o("MIRACLE")+o("MAX")==99  # THIRTEEN seat
assert o("TO")+o("BLAVE")==77==o("AXONEME")
assert o("FIRE")+o("SWAMP")==110==o("TRVVTH")
assert o("TRUE")+o("LOVE")==118==o("MOSTLY")+o("DEAD")
assert o("AS")+o("YOU")+o("WISH")==140
assert o("DREAD")+o("PIRATE")+o("ROBERTS")==198
grid=[(r,c) for r in range(4) for c in range(3)]
assert len(grid)==12 and len(grid)+1==13
print(f"PASS {len(CHECKS)} weighings; PRINCESS BRIDE 141; TO BLAVE 77 = AXONEME; court 12 + XIII = 13")
