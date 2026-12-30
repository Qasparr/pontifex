#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
Bach-Style Prelude D Minor — instrument: weighings + PIMA scheduler
XXX day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
MECHANISM: ordinal weighings recomputed; PIMA scheduler refuses
repeated right-hand finger at speed and unknown fingers, each
refusal reasoning/proof/lift. Bariolage colour alternation counted.
DOCTRINE: BARIOLAGE 70 = LILITH 70; GUITAR 76 = INVOKE 76.
93 — Live, Love, and let Love, Live.
"""
def ordinal(w): return sum(ord(c)-64 for c in w.upper() if c.isalpha())
W={"BACH":14,"PRELUDE":81,"STYLE":81,"MINOR":69,"GANGSTA":69,
"GUITAR":76,"INVOKE":76,"FINGERING":89,"BARIOLAGE":70,"LILITH":70,
"SECRET":70,"COUNTERPOINT":170,"TABLATURE":100,"VIOLINS":100,
"PIMA":39,"DUCK":39,"RIGHT":62,"MAGVS":62,"TREASURE":107,
"MAESTRO":91,"PURPLE":88,"GOLD":38,"GREEN":49,"BABALON":47}
for w,v in W.items(): assert ordinal(w)==v,(w,ordinal(w),v)
assert W["PURPLE"]+W["GOLD"]+W["GREEN"]==175
PIMA=set("pima")
def schedule(seq,speed=True):
    # MECHANISM: alternation law; refusal carries lift.
    for a,b in zip(seq,seq[1:]):
        if a not in PIMA or b not in PIMA:
            return ("REFUSED",f"unknown finger {a}/{b}; proof: PIMA seat p i m a; lift: seat finger in PIMA")
        if speed and a==b:
            return ("REFUSED",f"repeated {a} at speed; proof: alternation law; lift: alternate i-m or slow tempo seat")
    return ("HOLDS",f"{len(seq)} strokes, alternation seated")
assert schedule("pimami")[0]=="HOLDS"
assert schedule("pimm")[0]=="REFUSED"
assert schedule("pix")[0]=="REFUSED"
# Bariolage: same pitch, alternating string colour open/stopped
colours=["open","stopped"]*4
assert len(colours)==8 and colours[0]!=colours[1]
print(f"PASS weighings {len(W)} PIMA scheduler bariolage 8")
