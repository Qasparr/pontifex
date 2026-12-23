# -*- coding: utf-8 -*-
"""
TRIFOLDED TRITONAL SCALAR VECTOR MATRIX ENGINEERING
A Scientific Illuminist treatment of the whole-design upgrade.
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice).
XXIII day of December, Dies Mercurii, Sol in Capricorno,
Anno V:xii e.n. (2026 e.v.) -- 93
Scientific Illuminism: Enterprise - Educational - Research & Development.
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
Binding: EE-ARR-FR 1.2 (Source-Available, NOT Open-Source).

WHAT: one canonical core seating the 27-agent synergy upgrade --
scalar (21-bit), vector (64-bit), matrix (Enn panel), trifold tensor
(3x3x3=27, 15 distinct pitches), Fold-P codon frame (3x252=756),
ternary hexagram registry (27 seats, 19 stacks), fail-closed gates
with reasoning/proof/lift, Crown Stop seal binding head+coordinates.
WHY: four divergent encoders and named-but-unwired operators part;
one law, one copy, every operator wired and tested.
Inputs: coordinates, seeds, intensities, codon frames, gate requests.
Processes: validate fail-closed, generate, pack/unpack, fold, project, seal.
Outputs: exact Hz, packed words, tensors, records, seals, refusals.
Tolerances: bit-exact codecs; exact Hz rel 1e-12; seed <=0.5 Hz.
"""
import hashlib, json, math
from dataclasses import dataclass

__all__=["Scalar","exact_tone","seed_of","encode_vector","decode_vector",
"tensor","distinct_pitches","fold_incidence","transpose_panel",
"fold_p","unfold_p","scalar_vector","hexagram_registry","GateRefusal",
"gate_decide","crown_seal","verify_seal","diagnostics"]
ROOT=432.0; SLOT=(1.0,math.sqrt(2.0),2.0)

def _int(v,name,lo,hi):
    # MECHANISM: plain int only; bool is int subclass and must refuse.
    # DOCTRINE: silent coercion is how a gate parts; refuse by name.
    if type(v) is not int or not lo<=v<=hi:
        raise ValueError(f"{name}={v!r} outside plain-int [{lo},{hi}]; reasoning: fail-closed; lift: supply valid {name}")
    return v

@dataclass(frozen=True)
class Scalar:
    seed13:int; intensity8:int
    def __post_init__(self):
        _int(self.seed13,"seed13",0,8191); _int(self.intensity8,"intensity8",0,255)
    def pack21(self): return (self.seed13<<8)|self.intensity8
    @staticmethod
    def unpack21(w):
        _int(w,"scalar21",0,(1<<21)-1); return Scalar(w>>8,w&255)
    def scale(self,k):
        # MECHANISM: saturate 0..255, seed identity unchanged.
        if isinstance(k,bool) or not isinstance(k,(int,float)) or not math.isfinite(k) or k<0:
            raise ValueError("scale k must be finite >=0; lift: supply valid k")
        return Scalar(self.seed13,max(0,min(255,round(self.intensity8*k))))

def exact_tone(p,f,s):
    for v,n in ((p,"panel"),(f,"frame"),(s,"slot")): _int(v,n,0,2)
    return ROOT*(1.5**(p+f))*SLOT[s]
def seed_of(p,f,s): return round(exact_tone(p,f,s))  # half-even, named

def encode_vector(anchor,scalars):
    _int(anchor,"anchor",0,1)
    if len(scalars)!=3: raise ValueError("vector needs exactly 3 scalars")
    w=anchor<<63
    for i,sc in enumerate(scalars): w|=sc.pack21()<<(42-21*i)
    return w
def decode_vector(w):
    _int(w,"word64",0,(1<<64)-1)
    return w>>63,[Scalar.unpack21((w>>(42-21*i))&((1<<21)-1)) for i in range(3)]

def tensor(intensities=None):
    # MECHANISM: T[p,f,s]=432*(3/2)^(p+f)*sqrt2^s, CP rank-1 by design.
    # DOCTRINE: pitch redundancy is the fold; intensity carries information.
    out=[]
    for p in range(3):
        panel=[]
        for f in range(3):
            row=[]
            for s in range(3):
                inten=255 if intensities is None else intensities[p][f][s]
                row.append((exact_tone(p,f,s),Scalar(seed_of(p,f,s),inten)))
            panel.append(row)
        out.append(panel)
    return out
def distinct_pitches():
    seen={}
    for p in range(3):
        for f in range(3):
            for s in range(3): seen.setdefault(seed_of(p,f,s),0); seen[seed_of(p,f,s)]+=1
    return dict(sorted(seen.items()))
def fold_incidence():
    d=distinct_pitches(); keys=list(d)
    rows=[[0]*27 for _ in keys]
    i=0
    for p in range(3):
        for f in range(3):
            for s in range(3): rows[keys.index(seed_of(p,f,s))][i]=1; i+=1
    return rows
def transpose_panel(m):
    if len(m)!=3 or any(len(r)!=3 for r in m): raise ValueError("panel must be 3x3, ragged refused")
    return [list(r) for r in zip(*m)]

BASE={"U":0,"C":1,"A":2,"G":3}; RB="UCAG"
def _codons(frame):
    if isinstance(frame,str):
        s=frame.upper().replace("T","U")
        if len(s)!=378 or any(c not in BASE for c in s): raise ValueError("frame string needs 378 UCAG bases")
        return [s[i:i+3] for i in range(0,378,3)]
    c=list(frame)
    if len(c)!=126 or any(len(x)!=3 or any(b not in BASE for b in x) for x in c):
        raise ValueError("frame needs 126 codons; lift: supply 126")
    return c
def fold_p(frame):
    # MECHANISM: column k of 126x3 matrix, 126*2=252 bits/fold, 3*252=756.
    c=_codons(frame); return ["".join(x[k] for x in c) for k in range(3)]
def unfold_p(folds):
    if len(folds)!=3 or any(len(f)!=126 for f in folds): raise ValueError("need 3 folds of 126")
    return ["".join(folds[k][i] for k in range(3)) for i in range(126)]
def scalar_vector(frame):
    c=_codons(frame); S=[sum(BASE[x[k]] for x in c) for k in range(3)]
    V=sum(16*BASE[x[0]]+4*BASE[x[1]]+BASE[x[2]] for x in c)
    assert V==16*S[0]+4*S[1]+S[2]
    return tuple(S),V,tuple(s/126 for s in S)

def hexagram_registry():
    seats=[]
    for a in (-1,0,1):
        for b in (-1,0,1):
            for c in (-1,0,1):
                nz=sum(1 for v in (a,b,c) if v)
                cls={0:"center",1:"face",2:"edge",3:"corner"}[nz]
                u=(a-b)/math.sqrt(2); v=(a+b-2*c)/math.sqrt(6)
                seats.append({"address":(a,b,c),"class":cls,"panel":c,
                    "axial_layer":a+b+c,"projection":(round(u,9),round(v,9))})
    stacks={}
    for s in seats: stacks.setdefault(s["projection"],[]).append(s["address"])
    return seats,stacks

class GateRefusal(Exception):
    def __init__(self,seat,reasoning,proof,lift):
        super().__init__(f"{seat}: {reasoning} | proof: {proof} | lift: {lift}")
        self.seat,self.reasoning,self.proof,self.lift=seat,reasoning,proof,lift
def gate_decide(rule_owner,reasoning,proof,falsifier,lift,allowed):
    # MECHANISM: incomplete gate = CLAIM-UNPROVEN, enforcement closed.
    # DOCTRINE: fail-closed never means fail-silent (2026-12-14 law).
    if not all([rule_owner,reasoning,proof,falsifier,lift]):
        return {"decision":"CLAIM-UNPROVEN","side_effect":False,
                "reasoning":"gate incomplete","proof":"missing field","lift":"complete reasoning/proof/falsifier/lift"}
    return {"decision":"ALLOW" if allowed else "DENY","side_effect":bool(allowed),
            "reasoning":reasoning,"proof":proof,"lift":lift}

def _canon(obj):
    if isinstance(obj,bool) or isinstance(obj,float): raise ValueError("canonical: bool/float refused")
    if isinstance(obj,dict):
        if any(type(k) is not str for k in obj): raise ValueError("canonical: str keys only")
        return {k:_canon(obj[k]) for k in sorted(obj)}
    if isinstance(obj,(list,tuple)): return [_canon(x) for x in obj]
    if obj is None or type(obj) in (int,str): return obj
    raise ValueError("canonical: unsupported type")
def crown_seal(payload,head_hash):
    # MECHANISM: domain-separated SHA256 binding S-990 + head (fork-proof).
    # DOCTRINE: integrity vs anchor, never signature/authorship.
    if not isinstance(head_hash,str) or len(head_hash)!=64: raise ValueError("head_hash 64 hex required")
    body={"seat":"S-990","crown_stop":963,"seats":990,"head":head_hash,"payload":_canon(payload)}
    raw=b"TRIFOLDED/CROWN-STOP/S-990/v1\0"+json.dumps(body,sort_keys=True,separators=(",",":"),ensure_ascii=True,allow_nan=False).encode()
    return {"body":body,"digest":hashlib.sha256(raw).hexdigest()}
def verify_seal(seal,head_hash):
    try: return crown_seal(seal["body"]["payload"],head_hash)["digest"]==seal["digest"] and seal["body"]["head"]==head_hash
    except Exception: return False

def diagnostics():
    d=distinct_pitches(); seats,stacks=hexagram_registry()
    frame=["AUG"]+["UUU"]*124+["UGA"]; S,V,mu=scalar_vector(frame)
    return {"distinct_pitches":len(d),"seam_total":sum(d.values()),
      "root":exact_tone(0,0,0),"tritone":exact_tone(0,0,1),"octave":exact_tone(0,0,2),
      "fold_bits":[252,252,252],"frame_bits":756,"scalar_S":S,"scalar_V":V,
      "hexagram_seats":len(seats),"hexagram_stacks":len(stacks),
      "trifolded_weighing":93,"tritonal_weighing":109}
# 93 -- Live, Love, and let Love, Live.
