#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
SIGILLVM SACRVM CHRISTI x ENN-TRITONAL ENCLAVE 8192 — SIMILARITY COURT
XXX day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
MECHANISM: feature matrix courted seat-by-seat; Enn arithmetic and
13-bit tone seeds recomputed; English ordinal weighings asserted.
DOCTRINE: convergence at the grammar seat, coincidence unproven at
the derivation seat. Resonance is never proof.
93 — Live, Love, and let Love, Live.
"""
import math

def ordinal(w): return sum(ord(c)-64 for c in w if c.isalpha())
# (feature, sigillum, enn8192, verdict) — verdicts courted, not vibed
FEATURES=[
 ("circular seal / mandala field",True,True,"HOLDS"),
 ("anchored centre",True,True,"HOLDS"),
 ("the number 13 present",True,True,"HOLDS"),
 ("13 in the same seat",False,True,"FAILS"),      # NE quadrant vs centre+apex
 ("quartered field",True,True,"PARTED"),          # cardinals vs twin-state/diagonal
 ("sun and moon pair",True,False,"PARTED"),       # vs purple/green twin outer ring
 ("ring of signs around centre",True,True,"HOLDS"),
 ("cross / star through centre",True,False,"PARTED"), # compass rose vs anchor line+diagonal
 ("Hebrew ring inscription",True,False,"PARTED"),
 ("counted tiers / addresses",False,True,"PARTED"),
 ("identical design",False,False,"FAILS"),
 ("derivation one from the other",False,False,"NOT-SEATED"),
]
def court():
    from collections import Counter
    return Counter(v for *_,v in FEATURES)
def enn_arithmetic():
    assert 8192==2**13
    assert 11**3==1331 and 4096==3*1331+103
    tiers=[4096,2048,1024,512,256,128,64,32,16,8,4,2]
    assert sum(tiers)==8190 and sum(tiers)+2==8192 and len(tiers)==12
    tones=[432.0,610.9,864.0,648.0,916.4,1296.0,972.0,1374.6,1944.0]
    seeds=[432,611,864,648,916,1296,972,1375,1944]
    for t,s in zip(tones,seeds): assert round(t)==s
    assert abs(432*math.sqrt(2)-610.940)<0.01
    assert abs(648*math.sqrt(2)-916.411)<0.01
    assert abs(972*math.sqrt(2)-1374.616)<0.01
    bins=[format(s,"013b") for s in seeds]
    assert bins==["0000110110000","0001001100011","0001101100000",
                  "0001010001000","0001110010100","0010100010000",
                  "0001111001100","0010101011111","0011110011000"]
    return tiers,bins
TABVLA={w:ordinal(w) for w in ["SIGILLVM","SACRVM","CHRISTI","COMPASS","ENCLAVE",
 "MAGVS","CENTER","METHOD","ANCHOR","SEAL","CHRIST","THIRTEEN","COINCIDENCE",
 "CIRCLE","SUN","MOON","PURPLE","GOLD","GREEN","COLOVRS","REBIS","JANVS"]}
def weighings():
    assert TABVLA["CHRISTI"]==86==TABVLA["COMPASS"]
    assert TABVLA["ENCLAVE"]==62==TABVLA["MAGVS"]
    assert TABVLA["CENTER"]==65==TABVLA["METHOD"]
    assert TABVLA["SACRVM"]==76 and TABVLA["CHRIST"]==77
    assert TABVLA["THIRTEEN"]==99 and TABVLA["COINCIDENCE"]==84
    assert TABVLA["PURPLE"]+TABVLA["GOLD"]+TABVLA["GREEN"]==175
    return TABVLA
if __name__=="__main__":
    tiers,bins=enn_arithmetic(); print("tiers",tiers,"sum+2",sum(tiers)+2)
    print("tone bins",bins); print("court",dict(court()),"seats",len(FEATURES))
    print("tabvla",weighings()); print("ALL PASS")
# 93 — Live, Love, and let Love, Live.
