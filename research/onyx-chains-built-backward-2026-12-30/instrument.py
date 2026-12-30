#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
ONYX CHAINS BACKWARD — instrument
XXX day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
MECHANISM: ordinal weighings recomputed; backward chain traversal
cost both directions on a declared load; shelf retrieval ordered
vs unordered counted; reverse sigil ARR=RRA asserted.
DOCTRINE: ONYX 78 = HYBRIDGE; BACKWARD 63 = KNOW; RESEARCH 77.
93 — Live, Love, and let Love, Live.
"""
def ordinal(w): return sum(ord(c)-64 for c in w.upper() if c.isalpha())
W = {"ONYX":78,"HYBRIDGE":78,"CHAINS":54,"VOICE":54,"BACKWARD":63,
     "QVEEN":63,"KNOW":63,"BUILT":64,"VOCARE":64,"RESEARCH":77,
     "AXONEME":77,"ORDERLY":97,"SHELF":50,"SOME":52,"TIME":47,
     "BABALON":47,"PURPLE":88,"GOLD":38,"GREEN":49,"ARR":37,"RRA":37}
for w,v in W.items(): assert ordinal(w)==v,(w,ordinal(w),v)
assert 70+50+400+600==1120  # Greek ONYX isopsephy, bank unmerged
# backward chain: links point to predecessor; head grip seat XIII
chain=list(range(13))  # seed 0 .. head 12
def walk_backward(head): 
    out=[]; n=head
    while n is not None:
        out.append(n); n=n-1 if n>0 else None
    return out
assert walk_backward(12)==list(range(12,-1,-1))
# traversal cost: backward-built serves backward load in 1 pass,
# forward load pays reversal; direction serves the load, printed
back_cost=len(walk_backward(12)); fwd_cost=back_cost+len(chain)
assert back_cost==13 and fwd_cost==26
# orderly shelf: binary search vs linear scan, busy hour counted
import math
n=1024; ordered=math.ceil(math.log2(n)); unordered=n//2
assert ordered==10 and unordered==512
print(f"PASS {len(W)} weighings; backward walk 13 links exact; "
      f"forward load pays {fwd_cost} vs {back_cost}; shelf ordered "
      f"{ordered} probes vs unordered {unordered}; ARR=RRA=37")
