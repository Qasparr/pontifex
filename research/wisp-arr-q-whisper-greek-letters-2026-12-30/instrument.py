#!/usr/bin/env python3
# 93 — WISP ARR Q · QVMARR instrument
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# MECHANISM: English ordinal weighings + Greek isopsephy, asserted.
# DOCTRINE: WISP 67 = HONEY; QVMARR 89 = MEMORY.
# 93 — Live, Love, and let Love, Live.
def o(w): return sum(ord(c)-64 for c in w.upper() if c.isalpha())
checks=[("WISP",67),("HONEY",67),("ARR",37),("SEAL",37),("Q",17),("QASPARR",90),("WHISPER",98),("PSI",44),("PAIR",44),("SIGMA",49),("GREEN",49),("LAMBDA",33),("PHI",33),("OMEGA",41),("OZ",41),("ALPHA",38),("GOLD",38),("ZETA",52),("QVMARR",89),("MEMORY",89),("SEQUENCE",89),("UNIVERSAL",121)]
for w,v in checks: assert o(w)==v,(w,o(w),v)
assert o("WISP")+o("ARR")+o("Q")==121
assert o("WHISPER")-o("WISP")==31  # H+E+R removed
assert o("QASPARR")==o("Q")+o("ASP")+o("ARR")
assert o("QVMARR")==o("QVM")+o("ARR")
# Greek isopsephy letters psi sigma lambda omega alpha zeta
assert 700+200+30+800+1+7==1738
print(f"PASS {len(checks)} weighings; WISP+ARR+Q=121; QVMARR=89; Greek letters=1738")
