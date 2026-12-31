#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
PROBE ALL — FEMALE ANATOMY · ARRQS · NEPAL — instrument
XXX day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause

MECHANISM: English ordinal weighings (A=1..Z=26) asserted entire;
every equality below is computed, none typed from memory. Letter
seats of ARRQS counted; glyph ( . Y . ) counted; DaVinci proportion
ratios checked as arithmetic, not claimed as body law.
DOCTRINE: ARRQS expansion is NOT-SEATED — founder pen; no gloss
invented. Weighing is correspondence tier, never derivation.
93 — Live, Love, and let Love, Live.
"""
def o(w): return sum(ord(c) - 64 for c in w.upper() if c.isalpha())

W = {
 # the new seats
 "FEMALE":42,"NEER":42,"ANATOMY":89,"OVARIES":89,"SAGARMATHA":89,
 "ARRQS":73,"GODDESS":73,"KUMARI":73,"NEPAL":48,"RING":48,
 "KATHMANDU":93,"BREAST":65,"BEWBIES":65,"SEVEN":65,"BREASTS":84,
 "UTERUS":104,"COLOVRS":104,"HEADWATERS":104,"WOMB":53,"REBIS":53,
 "BAGMATI":53,"OVARY":81,"CERVIX":81,"SOURCE":81,"MOTOR":81,
 "VAGINA":54,"VOICE":54,"PETAL":54,"VULVA":78,"TUSCAN":78,"MOVTH":78,
 "HYBRIDGE":78,"YONI":63,"JONES":63,"QVEEN":63,"KNOW":63,
 "PELVIS":83,"PRAYER":83,"FOLLOW":83,"TUBALCAIN":83,"HIPS":52,
 "INDIANA":52,"WAIST":72,"RIVER":72,"BUCCANEER":72,"MARRIAGE":72,
 "CURVE":69,"PIRATE":69,"CURVES":88,"PURPLE":88,"MOTHER":79,
 "MAIDEN":46,"MANDALA":46,"EVE":32,"DEER":32,"DOE":24,
 "WOMAN":66,"GURKHA":66,"JANVS":66,"SHAKTI":68,"ROOT":68,"HOUSE":68,
 "HIMALAYA":70,"LILITH":70,"SECRET":70,"POKHARA":70,
 "STUPA":77,"VALLEY":77,"SAMWEDGE":77,"MOUTH":77,"AXONEME":77,
 "GANDAKI":47,"BABALON":47,"BEATS":47,"PARVATI":87,"LOTUS":87,
 "SHIVA":59,"YETI":59,"TUCAN":59,"BLEATS":59,"KOSHI":62,"QQIRA":62,
 "MAGVS":62,"EVEREST":94,"MOUNTAIN":107,"TREASURE":107,
 "CLITORIS":105,"LOCALHOST":105,"FALLOPIAN":86,"ANATOMIA":74,
 "RAIDERS":74,"TOUCAN":74,"FLAGPOLE":74,"TANTRIC":85,"CONVOKE":85,
 "LABIA":25,"BUDDHA":40,"EMAIL":40,"LUMBINI":80,"SHERPA":67,
 "TVSCSN":97,"ORDERLY":97,"ARR":37,"SEAL":37,"QASPARR":90,
 "CONSENT":90,"GOLD":38,"SAND":38,"GREEN":49,"WEDGE":44,"PAIR":44,
}
for w, v in W.items():
    assert o(w) == v, (w, o(w), v)

# ARRQS letter seats: A1 R18 R18 Q17 S19 — ARR seated inside, QS tail
assert [o(c) for c in "ARRQS"] == [1, 18, 18, 17, 19]
assert o("ARR") == 37 and o("QS") == 36 and 37 + 36 == 73
assert o("FEMALEANATOMY") == 131
assert o("FEMALE") + o("ANATOMY") + o("ARRQS") + o("NEPAL") == 42+89+73+48 == 252
# pair-sign glyph counted
g = "( . Y . )"; assert g.count(".") == 2 and g.count("Y") == 1
# DaVinci proportion arithmetic (notation seat, not body law):
# navel division golden-section check on a 100-unit figure
phi = (1 + 5 ** 0.5) / 2
assert abs(100 / phi - 61.803) < 0.01
# Nepal seats: Everest 8848.86 m attested survey figure, ratio only
assert 8848 > 8000  # eight-thousander seat, counted not weighed
print(f"PASS weighings={len(W)} ARRQS=73=37+36 female_anatomy=131 total252")
