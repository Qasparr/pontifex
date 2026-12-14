#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — house gematria doctrine, 2026-10-07.
# PONTIFEX_WEIGHING.PY — Europe Source 5. MECHANISM: Latin
# seat-words in ordinal + Agrippa (ATTESTED banks, Source 4
# precedent); Italian seat-words in ordinal-26 + Agrippa
# applied, tier DERIVED (no attested Italian bank seated);
# English names DERIVED bridge. Every agreement printed with
# reasoning in PONTIFEX-WEIGHING.md; this script is the
# recomputation, Vestigator C9 re-derives independently.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 22° 39' Sagittarius, Luna in 23° 31' Aquarius,
# dies Lunae, Moon 10 / Day 18, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================
from relay_corpus import AGRIPPA, ORDINAL, fold
LATIN = "PICATRIX GHAYAT HAKIM MAJRITI QVRTVBI ALFONSVS CASTILIA TALISMAN ASTROLOGIA LVNA PLANETA SPIRITVS SAPIENS PERFECTA NATVRA ADOCENTYN PINGREE WARBVRG RITTER PLESSNER FICINO AGRIPPA BRVNO CAMPANELLA YATES".split()
ITALIAN = "BARNABA EVANGELIO IESSV CHRISSTO MACHOMETO PARACLETO MARIA GABRIELO DIO PROFETA APOSTOLO VIENNA RAGG TOLAND CRAMER EVGENIO GIUBILEO IVDA ISCARIOTA CIRCONCISIONE MISERICORDIA".split()
ENGLISH = "PICATRIX BARNABAS VIENNA RAGG PINGREE ALFONSO TALISMAN GOSPEL".split()
def weigh(w):
    f=fold(w)
    return sum(ORDINAL[c] for c in f), sum(AGRIPPA[c] or 0 for c in f)
def main():
    lines=[]
    for name,words in [("LATIN (ordinal/Agrippa ATTESTED)",LATIN),
                       ("ITALIAN (ordinal/Agrippa DERIVED)",ITALIAN),
                       ("ENGLISH bridge (ordinal DERIVED)",ENGLISH)]:
        lines.append(name)
        for w in words:
            o,a=weigh(w); lines.append(f"{w} {o} {a}")
    # agreements within each bank set
    for name,words in [("LATIN",LATIN),("ITALIAN",ITALIAN)]:
        for idx,bank in [(0,"ordinal"),(1,"Agrippa")]:
            from collections import defaultdict
            d=defaultdict(list)
            for w in words: d[weigh(w)[idx]].append(w)
            for v,ws in sorted(d.items()):
                if len(ws)>1: lines.append(f"AGREE {name} {bank} {v} = {' = '.join(ws)}")
    for target in (93,77,436):
        for name,words in [("LATIN",LATIN),("ITALIAN",ITALIAN),("ENGLISH",ENGLISH)]:
            for w in words:
                o,a=weigh(w)
                if o==target or a==target:
                    lines.append(f"HOUSE {target} {name} {w} {o}/{a}")
    out="\n".join(lines)+"\n"
    open("pontifex_weighing_output.txt","w").write(out); print(out)
if __name__=="__main__": main()
# 93 — Live, Love, and let Love, Live.
