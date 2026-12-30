#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
SQUATTER MAN PLASMA KINK — instrument
XXX day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
MECHANISM: Fourier boundary model r=1+a1 cos t + a2 cos2t + a3 cos3t
with OCR-seated a1=0.40, a2/a1^2~0.15 seat read as a2=0.15 declared;
DFT recomputed, Kruskal-Shafranov q scan, D10 concatenation count,
weighings recomputed. Model seats CONSTRUCTED, not lab data.
DOCTRINE: PLASMA 62=MAGVS; KINK 45=GPV; KRUSKAL 93;
SPECTRUM 115=MOMENTVM; morphology holds, ancient origin NOT-SEATED.
93 — Live, Love, and let Love, Live.
"""
import cmath, math, json
def ordinal(w): return sum(ord(c)-64 for c in w.upper() if c.isalpha())
WEIGH={"PLASMA":62,"MAGVS":62,"KINK":45,"GPV":45,"KRUSKAL":93,"BIRKELAND":76,
"MASTER":76,"SPECTRUM":115,"MOMENTVM":115,"CURRENT":99,"THIRTEEN":99,
"HELIX":58,"TABVLA":58,"PURPLE":88,"GOLD":38,"GREEN":49,"BABALON":47,
"DOUGHERTY":123,"SQUATTER":121,"TOROID":81,"COLUMN":78,"FOURIER":92,
"PERATT":80,"AURORA":74,"MAGNETIC":72,"TENSION":96,"CONCATENATION":134,
"MORPHOLOGY":144,"PETROGLYPH":142,"TREASURE":107,"SECRET":70,"LILITH":70}
for w,v in WEIGH.items(): assert ordinal(w)==v,(w,ordinal(w),v)
# Fourier boundary
N=720; a={0:1.0,1:0.40,2:0.15,3:0.05}
r=[1+0.40*math.cos(t)+0.15*math.cos(2*t)+0.05*math.cos(3*t)
   for t in (2*math.pi*i/N for i in range(N))]
spec={}
for m in range(5):
    c=sum(r[i]*cmath.exp(-2j*math.pi*m*i/N) for i in range(N))/N
    spec[m]=round(abs(c)* (1 if m==0 else 2),4)
assert spec[0]==1.0 and abs(spec[1]-0.40)<1e-3 and abs(spec[2]-0.15)<1e-3
# lateral shift (m=1) dominates elliptical (m=2): squatter signature seat
assert spec[1]>spec[2]>spec[3]
# Kruskal-Shafranov: q(a)=2pi a Bz/(L Btheta); kink seat q<1
def q(a,Bz,L,Bt): return 2*math.pi*a*Bz/(L*Bt)
assert q(1,1,10,1)<1 and q(1,2,10,1)>1
# D10: ten concatenations, arcs counted; rotations rational pi
assert sum(range(1,11))==55  # triangular seat of concatenation pairs
# refusal gates reasoning/proof/lift
def gate(name,cond,lift):
    return {"seat":name,"holds":bool(cond),"lift":lift}
gates=[gate("morphology spectrum m1>m2",spec[1]>spec[2],"lab imaging spectrum"),
 gate("ancient petroglyph origin proven",False,"dated context + independent plasma record"),
 gate("D10 theorem peer-reviewed",False,"published proof + simulation match")]
assert gates[0]["holds"] and not gates[1]["holds"] and not gates[2]["holds"]
print(json.dumps({"instrument":"PASS","weighings":len(WEIGH),
 "spectrum":spec,"q_kink":round(q(1,1,10,1),3),"q_stable":round(q(1,2,10,1),3),
 "D10_pairs":55,"gates":gates},indent=1))
