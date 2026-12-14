#!/usr/bin/env python3
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is the bridge."
# PONTIFEX_WEIGHING.PY — Oceania Source 1. Banks: ordinal-15 (modern order),
# Agrippa-on-Maori DERIVED (ng=47, w/wh unseated), English ordinal-26 bridge.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
from maori_corpus import MA15, AGRIPPA, ORDINAL, fold
def chairs(w):
    w=fold(w); out=[];i=0
    while i<len(w):
        if w[i:i+2] in ("ng","wh"): out.append(w[i:i+2]);i+=2
        elif w[i].isalpha(): out.append(w[i]);i+=1
        else: i+=1
    return out
def weigh(w):
    ch=chairs(w)
    ordinal=sum(ORDINAL.get(c,0) for c in ch)
    agrippa=None if any(c not in AGRIPPA for c in ch) else sum(AGRIPPA[c] for c in ch)
    eng=sum(ord(c)-96 for c in fold(w) if 'a'<=c<='z')
    return ordinal,agrippa,eng,ch
WORDS=["AROHA","MANA","TAPU","MAURI","WHAKAPAPA","MAORI","AOTEAROA","RANGI","PAPA","TANE","MAUI","KARAKIA","PEPEHA","WAIATA","HAKA","MARAE","IWI","HAPU","WHAANAU","MATARIKI","MARAMATAKA","NOA","TAONGA","TINO","RANGATIRATANGA","KAITIAKITANGA","WHAKATAUKI","TOHUNGA","ATUA","HAWAIKI","WAKA","TEKAU","TAHI","RUA","TORU","WHA","RIMA","ONO","WHITU","WARU","IWA","RAU","MANO","KORE","PO","AO","MARAMA","WHENUA","MOANA","AROHA".lower()]
if __name__=="__main__":
    for w in WORDS:
        o,a,e,ch=weigh(w); print(f"{w:16s} ordinal15={o:4d} agrippa={a} english26={e:4d} chairs={ch}")
    print("93 check: any above =93 in any bank?")
    for w in WORDS:
        o,a,e,_=weigh(w)
        if 93 in (o,a,e): print(" 93 HIT",w,o,a,e)
