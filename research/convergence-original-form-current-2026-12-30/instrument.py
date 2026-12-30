#!/usr/bin/env python3
# 93 — CONVERGENCE instrument. Authorship Johnathan 'Qasparr' Monroe -ARR.
# MECHANISM: ordinal weighings + Current arithmetic courted exact.
# DOCTRINE: CONVERGENCE 111 = SYLLABUS; CURRENT 99 = THIRTEEN.
import math
def o(w): return sum(ord(c)-64 for c in w.upper() if c.isalpha())
W={"CONVERGENCE":111,"SYLLABUS":111,"ORIGINAL":85,"CONVOKE":85,"DIVISION":101,"TONGUES":101,"CURRENT":99,"THIRTEEN":99,"ANDROGYNE":103,"SIGILLVM":103,"ZEUS":71,"APOLLO":71,"HANDSHAKE":71,"GENESIS":78,"HYBRIDGE":78,"WHOLE":63,"QVEEN":63,"KNOW":63,"ESSENCE":70,"LILITH":70,"SECRET":70,"WHEEL":53,"REBIS":53,"NAVEL":54,"VOICE":54,"ATUM":55,"ADAM":19,"ROTATION":112,"REUNIFICATION":144,"ATTESTATION":144,"MASTERS":95,"SCHOLARS":95,"VESSEL":82,"TONGUE":82,"FORM":52,"PLATO":64,"VOCARE":64}
for w,v in W.items(): assert o(w)==v,(w,o(w),v)
# Current arithmetic from plate OCR, courted
assert 8+12==20 and 12-8==4
assert math.gcd(8,12)==4 and 8//4==2 and 12//4==3  # 8:12=2:3
assert math.lcm(8,12)==24
assert abs(1/4-0.25)<1e-12  # beat period of 4 Hz difference
assert 1+2==3 and 3+4==7 and 4*2==8 and 4*3==12
# two faces four limbs: counts
assert 2+4+4+4+1==15
print(f"PASS {len(W)} weighings; Current arithmetic exact; beat 4Hz period 0.25s")
