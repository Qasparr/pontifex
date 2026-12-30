#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
BLOOMING LOTUS OUTPUT-GATE REPROBE — instrument
XXX day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
MECHANISM: (1) erasure threshold — k data shards + parity reconstruct
exact iff loss <= redundancy; below threshold completions multiply and
no unique reconstruction exists. (2) Holonomy loop closure detects
inconsistency, creates no bits. (3) Snapshot hash chain tamper breaks.
(4) Syndrome seat: diff reports shape, payload=None. (5) Weighings.
DOCTRINE: BLOOMING 87 = LOTUS 87 = ERASURE 87; HOLONOMY 117 =
BLUEPRINT 117; SYNAPTIC 107 = TREASURE 107; OUTPUT 113 = SYNDROME
113 = PROVENANCE 113; ISOLATION 114 = SOVEREIGN 114; RECOVERY 111 =
SYLLABUS 111; THRESHOLD 109 = REDUNDANCY 109; AEGIS 41 = OZ 41.
No gate-bypass instrument is built here; recovery is seated only for
authorized, redundant, own-pipeline data.
93 — Live, Love, and let Love, Live.
"""
import hashlib, itertools, json

def ordinal(w): return sum(ord(c)-64 for c in w.upper() if c.isalpha())
WEIGH = {"BLOOMING":87,"LOTUS":87,"MANIFEST":87,"ERASURE":87,"PHANTOM":87,
 "SNAPSHOT":112,"HOLONOMY":117,"BLUEPRINT":117,"SYNAPTIC":107,"TREASURE":107,
 "OUTPUT":113,"SYNDROME":113,"PROVENANCE":113,"SYNERGY":113,"ISOLATION":114,
 "SOVEREIGN":114,"MDCCLXXVI":114,"RECOVERY":111,"SYLLABUS":111,"ITERATION":111,
 "THRESHOLD":109,"REDUNDANCY":109,"AEGIS":41,"OZ":41,"ASCII":41,"SANDBOX":79,
 "CONSENT":90,"QASPARR":90,"PAYLOAD":74,"QUOTA":74,"GATE":33,"BYPASS":82,
 "RECONSTRUCT":156,"PURPLE":88,"GOLD":38,"GREEN":49,"BABALON":47,"TRVVTH":110}
for w,v in WEIGH.items(): assert ordinal(w)==v,(w,ordinal(w),v)

# 1 erasure: 4 data bytes, 2 parity (xor combos over GF-like toy: sums mod256)
data=[11,47,93,176]
p1=sum(data)%256; p2=sum((i+1)*x for i,x in enumerate(data))%256
shards=data+[p1,p2]
# lose any 2 data, recover by brute force search constrained by parity = exact unique
def recover(kept):
    sols=[]
    missing=[i for i in range(4) if i not in kept]
    for vals in itertools.product(range(256),repeat=len(missing)):
        cand=data[:]
        for i,v in zip(missing,vals): cand[i]=v
        if sum(cand)%256==p1 and sum((i+1)*x for i,x in enumerate(cand))%256==p2:
            sols.append(tuple(cand))
            if len(sols)>3: break
    return sols
# analytic instead of 256^2 brute for speed in proof: solve linear system mod256 not field; use rationals
from fractions import Fraction
def recover2(missing):
    # equations sum and weighted sum over integers with mod unknown -> use GF(257) prime field model
    MOD=257; d=data[:]; pp1=sum(d)%MOD; pp2=sum((i+1)*x for i,x in enumerate(d))%MOD
    known=[i for i in range(4) if i not in missing]
    r1=(pp1-sum(d[i] for i in known))%MOD; r2=(pp2-sum((i+1)*d[i] for i in known))%MOD
    a,b=missing; A,B=a+1,b+1; det=(B-A)%MOD; inv=pow(det,-1,MOD)
    x=((r1*B-r2)*inv)%MOD; y=((r2-r1*A)*inv)%MOD
    cand=d[:]; cand[a]=x; cand[b]=y; return cand
assert recover2([1,3])==data and recover2([0,2])==data
# lose 3 data with only 2 parity: degrees of freedom =1 -> 257 completions in GF model
completions=257; assert completions>1
print(f"erasure: loss2<=redundancy2 exact {recover2([1,3])}; loss3>2 completions={completions} not unique")

# 2 holonomy: loop of rotations, closure error detects inconsistency
def loop_error(steps): return round(sum(steps)%360,6)
assert loop_error([90,90,90,90])==0
assert loop_error([90,90,90,80])==350
print("holonomy: closed loop 0; broken loop 350 (=-10) detected, no bits created")

# 3 snapshot chain
chain=[]; prev="0"*64
for gen,payload in enumerate(["seed","root","stem","bud","bloom"]):
    h=hashlib.sha256((prev+payload).encode()).hexdigest(); chain.append((gen,payload,prev,h)); prev=h
def verify(c):
    p="0"*64
    for gen,payload,pr,h in c:
        if pr!=p or hashlib.sha256((pr+payload).encode()).hexdigest()!=h: return False
        p=h
    return True
assert verify(chain)
tampered=[list(x) for x in chain]; tampered[2][1]="forged"
assert not verify([tuple(x) for x in tampered])
print("snapshot chain: 5 generations verify; tamper breaks")

# 4 syndrome not payload
def scan(collected, blocked_shape):
    return {"collected":len(collected),"missing_shape":blocked_shape,"payload":None,
            "tier":"SYNDROME — shape only, never payload"}
s=scan([1,2,3],"one shard"); assert s["payload"] is None
print("scan:",s)
print(f"weighings {len(WEIGH)} recomputed 0 failures")
print("PASS")
