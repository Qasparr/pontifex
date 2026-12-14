#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — house gematria doctrine, 2026-10-07.
# VESTIGATOR_CHECKS.PY — Europe Source 5. MECHANISM: recompute
# census, hashes, streams, battery legs, weighings, gate seats
# from seated files; print PASS/FAIL per check, never praise.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 22° 39' Sagittarius, Luna in 23° 31' Aquarius,
# dies Lunae, Moon 10 / Day 18, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================
import hashlib, json, pathlib
from collections import Counter
from relay_corpus import italian_paragraphs, words_of, fold, AGRIPPA, ORDINAL
HERE=pathlib.Path(__file__).resolve().parent
def main():
    out=[]; ok=0
    def check(name,cond,detail):
        nonlocal ok; ok+=bool(cond)
        out.append(f"{name} {'PASS' if cond else 'FAIL'} — {detail}")
    it,paras,s,e=italian_paragraphs()
    words=[w for p in it for w in words_of(p)]
    letters=sum(len(fold(w)) for w in words)
    check("C1 census", (len(it),len(words),letters)==(1526,81876,371986),
          f"{len(it)} paras {len(words)} words {letters} letters")
    txt=(HERE/"data/corpus/ragg1907.txt").read_text(errors="ignore")
    check("C2 chapters", txt.count("CCXXII")==1 and "Fine  dello  euangelio" in txt,
          "CCXXII once, Fine dello euangelio seated")
    folded=[fold(w) for w in words]
    mach=sum(1 for w in folded if w.startswith("MACHOMETO"))
    check("C3 named seats", mach==13, f"machometo- {mach}")
    lc=Counter("".join(folded))
    check("C4 letters", lc["E"]==46896 and lc["W"]==252,
          f"E {lc['E']} W {lc['W']} (VALUE drop seat)")
    hs=[hashlib.sha256((HERE/"data/corpus"/f).read_bytes()).hexdigest()
        for f in ("ragg1907.txt","ragg1907_djvu.txt")]
    check("C5 hashes", hs[0].startswith("c5a4a764") and hs[1].startswith("022618f5"),
          " ".join(hs))
    streams=list((HERE/"data/streams").glob("*.txt"))
    check("C6 streams", len(streams)==48, f"{len(streams)} stream files (12x4)")
    # RAW == RECONSTRUCTED for ORDER block 1 length vs json
    d=json.load(open(HERE/"abc_results_arm1_order.json"))
    check("C7 battery legs", not d["built_units"] and not d["key_units"]
          and not d["notfreq_units"] and len(d["survivors"])==74,
          "ORDER UNBUILT 0/0/0 survivors 74")
    mx=max(u["distribution"]["tvd"] for u in d["units"])
    check("C8 max TVD", abs(mx-0.0151)<1e-9, f"ORDER max TVD {mx}")
    def weigh(w): return sum(ORDINAL[c] for c in w), sum(AGRIPPA[c] or 0 for c in w)
    check("C9 pontifex", weigh("MACHOMETO")[0]==93 and weigh("EVGENIO")[0]==77
          and weigh("PICATRIX")[0]==100 and weigh("CASTILIA")[0]==weigh("PINGREE")[0]==74,
          "MACHOMETO 93 EVGENIO 77 PICATRIX 100 CASTILIA=PINGREE 74")
    check("C10 gate seat", not list((HERE/"data/corpus").glob("*pingree*")),
          "no Pingree corpus file seated (LR-18 gate structural)")
    out.append(f"VESTIGATOR {ok}/10 PASS")
    s="\n".join(out)+"\n"; open(HERE/"vestigator_checks_output.txt","w").write(s); print(s)
if __name__=="__main__": main()
# 93 — Live, Love, and let Love, Live.
