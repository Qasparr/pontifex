#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
WOMB MOONLIGHT — instrument
XXX day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
MECHANISM: ordinal weighings asserted; transmission fractions from
the reported model (red 1/50000, green 1/3e8, blue 1/2e12) ratios
computed; clothing factor 1000 applied to 0.138 lux; lux ladder
checked. Model values are reported seats, not desk measurements.
DOCTRINE: WOMB 53 = REBIS; MOONLIGHT 113 = SYNERGY; the filter
seats the syndrome, never the payload.
93 — Live, Love, and let Love, Live.
"""
def ordinal(w): return sum(ord(c)-64 for c in w.upper() if c.isalpha())
WEIGH = {"WOMB":53,"REBIS":53,"MOONLIGHT":113,"SYNERGY":113,
 "LIGHT":56,"WILL":56,"FETUS":71,"HANDSHAKE":71,"UTERUS":104,
 "COLOVRS":104,"FILTER":70,"LILITH":70,"CLOTHING":88,"PURPLE":88,
 "PHOTON":88,"CIRCADIAN":62,"MAGVS":62,"CHILD":36,"LAW":36,
 "DARKNESS":91,"MAESTRO":91,"SUNLIGHT":110,"TRVVTH":110,
 "TISSUE":93,"RED":27,"MOON":57,"LUX":57,"MOTHER":79}
for w,v in WEIGH.items(): assert ordinal(w)==v,(w,ordinal(w),v)
red,green,blue = 1/50000, 1/300_000_000, 1/2_000_000_000_000
assert red/green == 6000
assert abs(red/blue - 40_000_000) < 1
bare = 0.138; clothed = bare/1000
assert abs(clothed-0.000138) < 1e-12
# shirt reduction 99.87% reported vs thousandfold: 1-1/1000=99.9%
assert abs((1-1/1000)*100-99.9)<1e-9
print(f"PASS {len(WEIGH)} weighings; red/green {red/green:.0f}x; "
      f"red/blue {red/blue:.0f}x; bare {bare} lux; clothed {clothed} lux")
