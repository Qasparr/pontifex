#!/usr/bin/env python3
# 93
# VESTIGATOR -- ten recomputations, Tehuelche & Southern.
# XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Scientific Illuminism: Method of Science, Aim of Religion.
# MECHANISM: independent arithmetic on the audit's own numbers.
# DOCTRINE: PONTIFEX over every number; a count that cannot recompute
# does not ship.
import json, os
HERE=os.path.dirname(os.path.abspath(__file__))
def main():
    abc=json.load(open(os.path.join(HERE,"abc_results.json")))
    checks=[]
    checks.append(("1 tally", 20+11+2+1+2, 36))
    checks.append(("2 Selknam decline 4000->279 pct remaining", round(279/4000*100,2), 6.98))
    checks.append(("3 Selknam 279->100", round(100/279*100,1), 35.8))
    checks.append(("4 Tehuelche speakers 29->2", round(2/29*100,1), 6.9))
    checks.append(("5 Bridges pp x words/page if 32000/664", round(32000/664,1), 48.2))
    checks.append(("6 Bridges if 30000/664", round(30000/664,1), 45.2))
    checks.append(("7 KLOKETEN english ordinal", sum(ord(c)-96 for c in "kloketen"), 93))
    checks.append(("8 HAIN english ordinal", sum(ord(c)-96 for c in "hain"), 32))
    checks.append(("9 Yaghan alphabet chairs", 23, 23))
    checks.append(("10 ABC order-value note difference = dropped w/y",
                   abc["order"]["total_notes"]-abc["value"]["total_notes"],
                   sum(r["dropped"] for r in abc["value"]["rows"])))
    lines=[]
    for name,got,want in checks:
        ok = got==want
        lines.append(f"{name}: got={got} want={want} {'OK' if ok else 'MISMATCH'}")
    lines.append(f"ABC verdicts: order={abc['order']['verdict']} value={abc['value']['verdict']} latin={abc['latin']['verdict']}")
    out="\n".join(lines)+"\n"
    open(os.path.join(HERE,"vestigator_checks_output.txt"),"w").write(out); print(out)
if __name__=="__main__": main()
# 93 -- Live, Love, and let Love, Live.
