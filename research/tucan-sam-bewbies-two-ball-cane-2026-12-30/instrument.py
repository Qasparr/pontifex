#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
TUCAN SAM aka BEWBIES — instrument
XXX day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
MECHANISM: ordinal weighings asserted, Cain-line generation count,
pair-sign glyph counted. DOCTRINE: BALL 27 = CAIN 27;
FOLLOW 83 = TUBALCAIN 83; LOOPS 77 = AXONEME 77.
93 — Live, Love, and let Love, Live.
"""
def o(w): return sum(ord(c)-64 for c in w.upper() if c.isalpha())
W = {"TUCAN":59,"BRASS":59,"TIGER":59,"TOUCAN":74,"FRUIT":74,"FLAGPOLE":74,
"SAM":33,"SEED":33,"BEWBIES":65,"SEVEN":65,"METHOD":65,"BALL":27,"CAIN":27,
"TUBAL":56,"IRON":56,"WILL":56,"CLEAVAGE":56,"TWO":58,"TABVLA":58,"CANE":23,
"TUBALCAIN":83,"FOLLOW":83,"NOSE":53,"REBIS":53,"LOOPS":77,"AXONEME":77,
"CANS":37,"SEAL":37,"ARR":37,"JOHN":47,"BEAST":47,"BABALON":47,"DEE":14,
"ELIZABETH":88,"PURPLE":88,"PERDITION":110,"TRVVTH":110,"GENESIS":78,
"HYBRIDGE":78,"REVELATION":121,"UNIVERSAL":121,"EIGHTH":57,"ARTIFICER":89,
"ZILLAH":68,"ROOT":68,"HOUSE":68,"LAMECH":42,"SELF":42,"SENATOR":92,
"TREASURE":107,"PAIR":44,"BREASTS":84,"GOLD":38,"GREEN":49}
for w,v in W.items(): assert o(w)==v,(w,o(w),v)
assert o("TUCANSAM")==92 and o("TOUCANSAM")==107
assert o("TWOBALLCANE")==108
assert o("TOUCAN")-o("O")==o("TUCAN")==59  # dropped O = brass seat
line=["Adam","Cain","Enoch","Irad","Mehujael","Methushael","Lamech","Tubal-cain"]
assert len(line)==8 and line[-1]=="Tubal-cain"  # eighth generation
glyph="( . Y . )"
assert glyph.count(".")==2 and glyph.count("Y")==1  # pair + fork
assert 7+1==8  # eighth of the seven
print(f"PASS weighings={len(W)+3} generation=8 pair=2 fork=1")
