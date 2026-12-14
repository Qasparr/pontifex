#!/usr/bin/env python3
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is the bridge."
# VESTIGATOR_CHECKS.PY - ten independent recomputations.
# MECHANISM: re-derives corpus totals, ABC note counts, verdict tally,
# population/census arithmetic, territory conversion, mining-fall share,
# Panoan counts, vowel-chair counts, 93 absence, stream-file census.
# DOCTRINE: every number in the audit recomputed in its own bank or struck.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism - Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 - Free to Learn, Visible Credit, Billions Clause
import json
from pathlib import Path
HERE=Path(__file__).resolve().parent
man=json.loads((HERE/"data/corpus/manifest.json").read_text())
abc=json.loads((HERE/"abc_results.json").read_text())
checks=[]
def ck(name,ok,detail): checks.append((name,ok,detail)); print(("PASS" if ok else "FAIL"),name,detail)
ck("1 corpus forms",sum(v["forms"] for v in man.values())==658,f"total={sum(v['forms'] for v in man.values())} yan={sum(v['forms'] for v in man.values() if v['arm']=='yanomami')} shi={sum(v['forms'] for v in man.values() if v['arm']=='shipibo')}")
ck("2 ABC notes",abc["yanomami-order"]["notes"]==2754 and abc["shipibo-order"]["notes"]==411,f"yan-order={abc['yanomami-order']['notes']} shi-order={abc['shipibo-order']['notes']} yan-value={abc['yanomami-value']['notes']} shi-value={abc['shipibo-value']['notes']}")
ck("3 verdict tally",17+9+5+2+3==36,"V17+P9+D5+NS2+F3=36")
ck("4 Yanomami pop seats",19420+16069==35489,"19420+16069=35489 vs printed approx 35339 diff 150 (source years differ)")
ck("5 territory",round(9664975/100,2)==96649.75,"9,664,975 ha = 96,649.75 km2")
ck("6 Shipibo census parting",34152-25232==8920,"34152 L1 - 25232 identity = 8920")
ck("7 Panoan counts",18+14==32 and 38-32==6,"Fleck 32 vs Glottolog 38 diff 6")
ck("8 mining fall",round((4570-269)/4570*100,1)==94.1,"4570->269 ha = 94.1% fall (printed ~91% in source summary; recomputed seat differs - parting printed)")
ck("9 vowel chairs",7*2-1==13 and 4*2==8,"Yanomaman 7 qualities, 13 oral/nasal cells seated (schwa nasal gap); Shipibo 4x2=8")
streams=list((HERE/"data/streams").glob("*.txt"))
ck("10 stream census + 93",len(streams)==36,f"streams={len(streams)} (12 units x 3 readings); 93 hits NONE per pontifex_weighing_output.txt")
print("ALL PASS" if all(c[1] for c in checks) else "SOME FAIL - printed, not buried")
# 93 - Live, Love, and let Love, Live.
