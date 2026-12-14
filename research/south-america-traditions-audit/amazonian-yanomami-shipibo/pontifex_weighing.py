#!/usr/bin/env python3
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is the bridge."
# PONTIFEX_WEIGHING.PY - 93 court, both arms.
# MECHANISM: three banks per word: native ordinal (chair position, DERIVED),
# Agrippa-on-tongue (DERIVED, digraph sum, j/w unseated), English ordinal-26
# bridge. Words are published headwords/names only; no restricted terms.
# DOCTRINE: a 93 found by shopping spellings is CONSTRUCTED at best; absence
# prints FAILS for this desk's claim, never against the traditions.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism - Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 - Free to Learn, Visible Credit, Billions Clause
from amazonian_corpus import YAN18, SHI19, agrippa, tokenize
WORDS={"yanomami":["yanomami","yanomamo","xapiri","shabono","kopenawa","davi","napë","thëpë","omama","yãkoana","unokai","waika","ninam","sanuma"],
       "shipibo":["shipibo","konibo","kene","kené","onanya","icaro","ronin","oni","jene","nete","jakon","pashin","sanken","joni","bari","yotan"]}
CHAIRS={"yanomami":YAN18,"shipibo":SHI19}
def weigh(word,arm):
    letters,_=tokenize(word,arm); chairs=CHAIRS[arm]
    ordinal=sum(chairs.index(c)+1 for c in letters)
    vals=[agrippa(c) for c in letters]
    agr=None if any(v is None for v in vals) else sum(vals)
    eng=sum(ord(c)-96 for c in word.lower() if 'a'<=c<='z')
    return letters,ordinal,agr,eng
hits=[]
for arm,words in WORDS.items():
    for w in words:
        letters,o,a,e=weigh(w,arm)
        print(f"{arm:9s} {w:12s} chairs={letters} ordinal={o} agrippa={a if a is not None else 'UNSEATED'} english26={e}")
        for bank,v in [("ordinal",o),("agrippa",a),("english26",e)]:
            if v==93: hits.append((arm,w,bank))
print("93 HITS:",hits if hits else "NONE - desk claim FAILS at this seat, measured")
# Arithmetic courts recomputed here for VESTIGATOR cross-check:
print("Amazon shares: 165/330=",165/330," families+isolates 25+25=",25+25)
print("Yanomami pop seats: 19420+16069=",19420+16069," territory ha->km2",9664975/100)
print("Shipibo census parting: 34152-25232=",34152-25232," largest/next 34152/2729=",round(34152/2729,2))
print("Panoan Fleck 18+14=",18+14," Glottolog 38 diff",38-32)
print("Mining footprint fall: (4570-269)/4570=",round((4570-269)/4570,4))
# 93 - Live, Love, and let Love, Live.
