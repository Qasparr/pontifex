#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — house gematria doctrine, 2026-10-07.
#
# SURVIVOR_ACCOUNTING.PY — Europe Source 8 (FINAL). MECHANISM: read
# every survivor's HYBRID decomposition from battery JSONs;
# count modal-share >=1/2; print first-source frames for
# reading. DOCTRINE: a survivor is not a tune until its
# occurrences are read (native-tongue instrument, Test 2).
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 22° 41' Sagittarius, Luna in 23° 47' Aquarius,
# dies Lunae, Moon 10 / Day 18, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================
import json, pathlib, re
HERE=pathlib.Path(__file__).resolve().parent
def main():
    lines=[]; total=0; modal=0
    for name in ["latin_filter","arm1_order","arm2_value","ordinal_value"]:
        d=json.load(open(HERE/f"abc_results_{name}.json"))
        sv=d["survivors"]; total+=len(sv); m=0
        for s in sv:
            a,b=map(int,re.match(r"(\d+)/(\d+)",s["hybrid"]["verbatim_share"]).groups())
            if b and a/b>=0.5: m+=1
        modal+=m
        lines.append(f"{name}: survivors {len(sv)} modal>=1/2 {m}")
        for s in sv[:5]:
            lines.append(f"  {s['unit']} len{s['length']} x{s['occurrences']} {s['first_source'][:110]}")
    lines.append(f"TOTAL survivors {total} modal>=1/2 {modal}")
    out="\n".join(lines)+"\n"
    open(HERE/"survivor_accounting_output.txt","w").write(out); print(out)
if __name__=="__main__": main()
# 93 — Live, Love, and let Love, Live.
