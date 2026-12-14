#!/usr/bin/env python3
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is the bridge."
# PONTIFEX_WEIGHING.PY — South America Source 7. Banks: ordinal-20 (ALIV
# order), Agrippa-on-Wayuunaiki DERIVED (ch11 sh98 ü200 y400; w/' unseated),
# English ordinal-26 bridge (ü folded u, ' dropped — bridge law printed).
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
from wayuu_corpus import WA20, AGRIPPA, ORDINAL, fold
def chairs(w):
    w=fold(w); out=[]; i=0
    while i<len(w):
        if w[i:i+2] in ("ch","sh"): out.append(w[i:i+2]); i+=2
        elif w[i].isalpha() or w[i]=="'": out.append(w[i]); i+=1
        else: i+=1
    return out
def weigh(w):
    ch=chairs(w)
    ordinal=sum(ORDINAL.get(c,0) for c in ch) if all(c in ORDINAL for c in ch) else None
    agrippa=None if any(c not in AGRIPPA for c in ch) else sum(AGRIPPA[c] for c in ch)
    eng=sum(ord(c)-96 for c in fold(w).replace("ü","u") if 'a'<=c<='z')
    return ordinal,agrippa,eng,ch
WORDS=["WAYUU","WAYUUNAIKI","EIRRUKU","APÜSHI","PÜTCHIPÜ'ÜI","PALABRERO","MA'LEIWA","MALEIWA","MAREIWA","JUYA","PULOWI","WANÜLU","YOLUJA","JEPIRA","LAPÜ","OUTSÜ","WAJIIRA","GUAJIRA","ALIJUNA","CHINCHORRO","JAMA'A","SÜI","KA'I","KASHI","MMA","WUINKA","PALA'A","EPIEYUU","URIANA","JUSAYU","PUSHANA","TAYA","PIA","NIA","SHIA","JIA","WAYA","NAYA","WANE","PIAMA","APÜNÜIN","PIENCHI","JARAI","PO'LOO","A'ANAA","ACHIAWAA","YOTSU","WANEESIA"]
if __name__=="__main__":
    for w in WORDS:
        o,a,e,ch=weigh(w); print(f"{w:16s} ordinal20={o} agrippa={a} english26={e} chairs={ch}")
    print("93 check:")
    for w in WORDS:
        o,a,e,_=weigh(w)
        if 93 in (o,a,e): print(" 93 HIT",w,o,a,e)
