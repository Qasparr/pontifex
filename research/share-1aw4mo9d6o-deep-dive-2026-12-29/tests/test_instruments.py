#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
INSTRUMENT TESTS — Brightmoor / E8 / Peewee
XXIX day of December, Dies Martis, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2
MECHANISM: exact integer checks — E8 root enumeration 112+128=240,
Coxeter rings 8x30, Prime Root factorization, ordinal weighings.
DOCTRINE: correspondence tier never printed as intent.
93 — Live, Love, and let Love, Live.
"""
import itertools

def weigh(w): return sum(ord(c)-64 for c in w.upper() if c.isalpha())

def test_e8_roots():
    integer=[]
    for i,j in itertools.combinations(range(8),2):
        for si,sj in itertools.product([1,-1],repeat=2):
            v=[0]*8; v[i]=si; v[j]=sj; integer.append(tuple(v))
    assert len(integer)==112
    half=[s for s in itertools.product([1,-1],repeat=8) if sum(1 for x in s if x<0)%2==0]
    assert len(half)==128
    assert len(integer)+len(half)==240
    assert 240+8==248 and 8*30==240

def test_prime_root():
    n=322111232111223
    assert n==999*322433665777==3**3*37*322433665777
    assert str(n)==str(n)[::-1] and sum(map(int,str(n)))==27

def test_weighings():
    assert weigh("BOOTY")==weigh("TWERK")==weigh("AXONEME")==weigh("GROUP")==77
    assert weigh("PEEWEE")==weigh("BICYCLE")==weigh("HERMAN")==59
    assert weigh("PEEWEEHERMAN")==118
    assert weigh("ALICENUNN")==weigh("JANHOOKS")==93
    assert weigh("DETROIT")==91 and weigh("SEAL")==37
    assert weigh("BASEMENT")==weigh("WARNER")==79

if __name__=="__main__":
    test_e8_roots(); test_prime_root(); test_weighings(); print("3/3 instrument tests PASS")
