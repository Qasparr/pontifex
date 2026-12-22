# 93 — Slice C plates/banks data builder. Authorship attributed exclusively to
# Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice).
# MECHANISM: recompute-or-refuse; every value derived in-script, asserted.
# DOCTRINE: correspondence tier; reasoning rides with every assignment.
import json, csv, math, itertools, os
H=os.path.expanduser("~/workspace/pontifex/research/week-arsenal-recovery-2026-12-21")
def o(w): return sum(ord(c)-64 for c in w.upper() if "A"<=c<="Z")
# --- Weighings (English ordinal bank, DERIVED) ---
W={w:o(w) for w in ["DURACELL","URACIL","URIEL","HEKALU","HAYKAL","LAKEYAH","HAYEKAL","DOKKODO","TONNETZ","BIOCOMPUTER","CODONS","BRANCHES","EQUATIONS","PAVORE","AXONEME","MUSASHI"]}
assert W["DURACELL"]==76 and W["URACIL"]==64 and W["URIEL"]==65
assert W["HEKALU"]==W["HAYKAL"]==58 and W["LAKEYAH"]==W["HAYEKAL"]==63
assert W["HEKALU"]+W["LAKEYAH"]==121==W["EQUATIONS"]==11**2
assert W["CODONS"]==W["BRANCHES"]==70 and W["DOKKODO"]==75
# --- Tonnetz lattice: axes P5 (3/2) x M3 (5/4), root 432 Hz (pen 6B Engine master) ---
# pitch class semitones: P5=+7, M3=+4 (mod 12); just freq = 432*(3/2)^a*(5/4)^b, octave-folded to [432,864)
nodes=[]
for a in range(-4,5):
 for b in range(-3,4):
  f=432*(1.5**a)*(1.25**b); pc=(7*a+4*b)%12
  ff=f
  while ff>=864: ff/=2
  while ff<432: ff*=2
  nodes.append(dict(fifths=a,major_thirds=b,pitch_class=pc,freq_just_hz=round(f,4),freq_folded_hz=round(ff,4),
    cents_folded=round(1200*math.log2(ff/432),2),
    reasoning="Tonnetz node: a perfect fifths (3/2) by b major thirds (5/4) from 432 root; folded by octaves into [432,864)"))
stations={}
for s in (311,611,911):
  sf=s
  while sf>=864: sf/=2
  while sf<432: sf*=2
  near=min(nodes,key=lambda n:abs(1200*math.log2(n["freq_folded_hz"]/sf)))
  stations[str(s)]=dict(station_hz=s,prime=all(s%i for i in range(2,int(s**.5)+1)),
    cents_vs_432=round(1200*math.log2(s/432),2),
    ratio_vs_432=round(s/432,6),
    nearest_tonnetz_node=near,
    folded_hz=sf,cents_to_nearest_folded=round(1200*math.log2(sf/near["freq_folded_hz"]),2))
assert stations["611"]["cents_vs_432"]==600.17 or abs(stations["611"]["cents_vs_432"]-600.17)<0.01
assert abs(432*math.sqrt(2)-610.9403)<0.001  # 611 = rounded tritone station
assert abs(1200*math.log2(911/611)-1200*math.log2(1.5))<11  # 911/611 ~ P5 within 11c
# --- 64 codons (standard code) plates data ---
bases="UCAG"; aa="FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG"
codons=[]
i=0
for x in bases:
 for y in bases:
  for z in bases:
   codons.append(dict(seat=i+1,codon=x+y+z,amino_acid=aa[i],bits=i,bit_string=format(i,"06b"),
     stop=aa[i]=="*",reasoning="seat-1 = 6-bit value (codon756 identity); standard genetic code order U,C,A,G")); i+=1
assert len(codons)==64 and sum(c["stop"] for c in codons)==3
# --- 66 branches = C(12,2) pairings of the twelve tongues ---
tongues=["Hebrew","Greek","Latin","Arabic","Aramaic","Sanskrit","Ge'ez","Coptic","Armenian","Chinese","Japanese","Korean"]
branches=[dict(branch=n+1,pair=f"{a}-{b}",tongue_a=a,tongue_b=b,codon_seat=(n%64)+1,
  reasoning="66=C(12,2) covenant pairing (2026-12-08 seating); codon seat cycles 1..64, branches 65-66 wrap to seats 1-2, orphan codons none, wrap printed not hidden")
  for n,(a,b) in enumerate(itertools.combinations(tongues,2))]
assert len(branches)==66
# --- Math 777 ---
m777=dict(n=777,factorization="3 x 7 x 37",digit_sum=21,digital_root=3,
  checks=dict(seven_cubed_plus_434=7**3+434, triple_seven=3*7*37, ordinal_SEVEN=o("SEVEN")),
  reasoning="777=3*7*37 exact; SEVEN weighs 65 (65 Bank seat), 777 itself is arithmetic, not a weighing claim")
assert 3*7*37==777
out=dict(weighings_ordinal=W,tonnetz=dict(root_hz=432,nodes=nodes,stations=stations),
 codons64=codons,branches66=branches,math777=m777,
 dokkodo=dict(weighing=W["DOKKODO"],precepts=21,reasoning="Dokkodo = Musashi's 21 precepts (1645, attested count); house plate data = 21 seats, text paraphrase-only pending source seating"))
json.dump(out,open(f"{H}/slice-c-plates-data.json","w"),indent=1,ensure_ascii=False)
with open(f"{H}/codons64-branches66.csv","w",newline="") as f:
 w=csv.writer(f); w.writerow(["kind","seat","name","detail","reasoning"])
 for c in codons: w.writerow(["codon",c["seat"],c["codon"],f'{c["amino_acid"]} bits={c["bit_string"]}',c["reasoning"]])
 for b in branches: w.writerow(["branch",b["branch"],b["pair"],f'codon_seat={b["codon_seat"]}',b["reasoning"]])
print("OK nodes",len(nodes),"codons",len(codons),"branches",len(branches))
print(json.dumps(stations,indent=1))
