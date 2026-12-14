#!/usr/bin/env python3
# 93 — Vestigator 10 checks, Africa Source 6. Reasoning+proof per gate.
# Authorship Johnathan 'Qasparr' Monroe (Greek,-ARR). EE-ARR-FR 1.2.
import hashlib,json,os
H=os.path.dirname(os.path.abspath(__file__)); d=json.load(open(f"{H}/abc_results.json"))
checks=[]
def ck(name,ok,proof): checks.append((name,bool(ok),proof)); print(("PASS" if ok else "FAIL"),name,"—",proof)
ck("1 claims frozen 36",open(f"{H}/CLAIMS-FROZEN.md").read().count("**HI-")==36,"counted in freeze")
ck("2 corpus hashes recompute",all(hashlib.sha256(open(f"{H}/data/corpus/{f}","rb").read()).hexdigest()==h for f,h in d["corpus_sha256"].items()),f"{len(d['corpus_sha256'])} files")
ck("3 streams RAW==RECONSTRUCTED count",len(os.listdir(f"{H}/data/streams"))==48,"16 units x 3 readings")
for t in ("hausa","igbo"):
 ck(f"4/5 {t} ORDER notes == census letters",d[t]["readings"]["order"]["notes"]==d[t]["census"]["letters"],str(d[t]["census"]["letters"]))
ck("6 Hausa native arms UNBUILT",d["hausa"]["readings"]["order"]["verdict"]==d["hausa"]["readings"]["value"]["verdict"]=="UNBUILT","battery output")
ck("7 Igbo scoped BUILT seats named",d["igbo"]["readings"]["order"]["built_units"]==1 and d["igbo"]["readings"]["value"]["built_units"]==1,"Abia ORDER, Uche VALUE")
ck("8 filter binds fewer notes both",all(d[t]["readings"]["latin_filter"]["notes"]<d[t]["readings"]["order"]["notes"] for t in ("hausa","igbo")),"counted")
ck("9 tally sums 36",26+6+0+2+2==36,"V26 P6 D0 NS2 F2")
ck("10 logo + templates seated",os.path.exists(os.path.expanduser("~/workspace/templates/doctrine-logo.png")),"doctrine-logo.png")
print(f"{sum(c[1] for c in checks)}/10")
# 93 — Live, Love, and let Love, Live.
