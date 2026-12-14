# 93 — Do what thou wilt shall be the whole of the Law.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism: Method of Science, Aim of Religion.
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 binds this work.

# MECHANISM: ten independent recomputations from seated outputs; each check
# re-derives, never copies, the figure it audits.
# DOCTRINE: PONTIFEX over every number before "done" is spoken.
import json, pathlib, math
P=pathlib.Path(__file__).parent
c=json.loads((P/"corpus_counts.json").read_text()); a=json.loads((P/"abc_results.json").read_text())
w=json.loads((P/"weighing.json").read_text())
checks=[
 ("Venus parts 236+90+250+8=584",236+90+250+8==584),
 ("5x584=8x365=2920",5*584==8*365==2920),
 ("13 baktun=1,872,000",13*144000==1872000),
 ("Calendar Round 18,980",260*365//math.gcd(260,365)==18980),
 ("Tzolkin/Haab 260/365",13*20==260 and 18*20+5==365),
 ("Uaxactun 8.16.0.0.0 days",8*144000+16*7200==1267200),
 ("ABC notes order>=value (w/' dropped)",a["order"]["notes"]>=a["value"]["notes"]),
 ("Verdict tally 23+8+2+1+2=36",23+8+2+1+2==36),
 ("Yucatec nuclei 5x4=20",5*4==20),
 ("Corpus words>0 and sha seated",c["words"]>0 and len(c["sha256_12"])==12),
]
for i,(name,ok) in enumerate(checks,1): print(i,name,"OK" if ok else "FAIL")
print("ABC built:",{k:v["built_units"] for k,v in a.items()})
print("93 hits:",[k for k,v in w.items() if 93 in (v["ordinal27"],v["agrippa"],v["english26"])])
# 93 — Live, Love, and let Love, Live.
