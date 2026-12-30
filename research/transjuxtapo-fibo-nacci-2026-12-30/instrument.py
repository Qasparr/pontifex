#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
TRANSJUXTAPO FIBO NACCI — instrument
XXX day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
MECHANISM: recomputes every weighing; builds Fibonacci by sum rule;
ratios to phi; Zeckendorf greedy with uniqueness court (no two
consecutive, round-trip); transjuxtapo cut exactness; literal
etymology seat parted from position-play seat.
DOCTRINE: FIBONACCI 62 = MAGVS 62; BONACCI 47 = BABALON 47;
FICTION 76 = RECEIPT 76 = FILIUS 76 = JUXTA 76;
ZECKENDORF 107 = TREASURE 107 = ENGINEERING 107.
93 — Live, Love, and let Love, Live.
"""
import math

def ordinal(w): return sum(ord(c)-64 for c in w.upper() if c.isalpha())

WEIGHINGS = {"FIB":17,"FIBO":32,"NACCI":30,"FIBONACCI":62,"MAGVS":62,
 "FICTION":76,"RECEIPT":76,"FILIUS":76,"JUXTA":76,"NONFICTION":119,
 "TRANS":72,"TRANSJUXTAPO":179,"PO":31,"SEED":33,"PHI":33,
 "LINEAGE":53,"REBIS":53,"BONACCI":47,"BABALON":47,"LOTUS":87,
 "TRUTH":87,"ZECKENDORF":107,"TREASURE":107,"RATIO":63,"QVEEN":63,
 "CODE":27,"PROOF":70,"LILITH":70,"ANCHOR":59,"THIRTEEN":99,
 "EXPANSION":117,"HISTORY":114,"SOVEREIGN":114,"BRIDEGROOM":106,"RHAPSODY":106,"ARTICHOKE":90,"QASPARR":90,"FOLK":44,"HOPE":44,"HYBRIDGE":78,"SUFFER":75,"MARRIAGE":72,"BLUEPRINT":117,"PURPLE":88,"GOLD":38,"GREEN":49}
for w,v in WEIGHINGS.items(): assert ordinal(w)==v,(w,ordinal(w),v)
assert WEIGHINGS["PURPLE"]+WEIGHINGS["GOLD"]+WEIGHINGS["GREEN"]==175

# cut exactness: position play, letter-exact
assert "FIBO"+"NACCI"=="FIBONACCI"
assert "FIB"+"O"+"NACCI"=="FIBONACCI"   # O hinge seated
assert "TRANS"+"JUXTA"+"PO"=="TRANSJUXTAPO"
# literal etymology parts: historical cut is filius Bonacci, not fib+o+nacci
assert "FILIUS"+"BONACCI" != "FIBONACCI"

F=[0,1]
while len(F)<30: F.append(F[-1]+F[-2])
assert F[:8]==[0,1,1,2,3,5,8,13] and F[6]+F[7]==21 and F[5]+F[6]==13
phi=(1+math.sqrt(5))/2
ratios=[F[i+1]/F[i] for i in range(3,13)]
assert ratios[:4]==[1.5,5/3,1.6,1.625]
assert abs(ratios[-1]-phi)<1e-4
# Cassini identity: self-receipt chain
for n in range(1,20): assert F[n-1]*F[n+1]-F[n]**2==(-1)**n

def zeckendorf(n):
    out=[]
    for f in reversed(sorted({x for x in F if 1<=x<=n})):  # F2=1,F3=2 basis
        if f<=n: out.append(f); n-=f
    return out
assert zeckendorf(10)==[8,2] and zeckendorf(20)==[13,5,2]
assert zeckendorf(31)==[21,8,2]
for n in range(1,500):
    z=zeckendorf(n); assert sum(z)==n
    idx=[F.index(x) for x in z]
    assert all(a-b>1 for a,b in zip(idx,idx[1:])), (n,z)  # nonconsecutive
print(f"PASS weighings={len(WEIGHINGS)} fib13=5+8 phi={phi:.6f} "
      f"ratio13/8={13/8} zeckendorf 1..499 unique nonconsecutive")
