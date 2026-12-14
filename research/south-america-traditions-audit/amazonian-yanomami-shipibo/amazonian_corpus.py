#!/usr/bin/env python3
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is the bridge."
# AMAZONIAN_CORPUS.PY - chairs, banks, tokenizers for both arms.
# MECHANISM: Yanomami practical chairs (18) and Shipibo-Konibo official
# 19-letter alphabet; ASJPcode symbols folded onto chairs with reasoning:
# ASJP 3=central vowel -> Yanomami e-diaeresis chair; C=tsh-affricate ->
# Shipibo ch / Yanomami sh (inventory seats sh, no tsh phoneme: printed
# parting); c=ts -> Shipibo ts / Yanomami s; S=esh -> sh; h -> Shipibo j
# (official spelling of /h/). Nasal tilde/ogonek fold to base vowel:
# nasalisation is harmony/suprasegmental here, not a separate chair.
# DOCTRINE: DERIVED banks labelled DERIVED; unseated letters counted, never
# silently dropped. Restricted material: none in corpus, by construction.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism - Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 - Free to Learn, Visible Credit, Billions Clause
import unicodedata
from pathlib import Path
HERE=Path(__file__).resolve().parent
YAN18=["a","e","ë","f","h","i","k","m","n","o","p","r","s","sh","t","th","u","w","y"]  # 19 seats incl f witness
SHI19=["a","b","ch","e","i","j","k","m","n","o","p","r","s","sh","x","t","ts","w","y"]
AGRIPPA=dict(a=1,b=2,c=3,d=4,e=5,f=6,g=7,h=8,i=9,k=10,l=20,m=30,n=40,o=50,p=60,q=70,r=80,s=90,t=100,u=200,x=300,y=400,z=500)
# j,v,w unseated in Agrippa (Latin bank); digraphs sum glyphs (ligature law);
# e-diaeresis folds to e value seat (printed); y seated 400 in Agrippa table used house-wide.
def agrippa(chair):
    if chair=="ë": return AGRIPPA["e"]
    if chair in AGRIPPA: return AGRIPPA[chair]
    if all(c in AGRIPPA for c in chair): return sum(AGRIPPA[c] for c in chair)
    return None
def fold(text):
    t=unicodedata.normalize("NFKD",text.lower())
    t=t.replace("ɨ","y").replace("ə","ë").replace("ʃ","sh").replace("tʰ","th").replace("ʰ","")
    t="".join(c for c in t if not unicodedata.combining(c))
    return t
def tokenize(text,arm):
    t=fold(text)
    if arm=="yanomami":
        t=t.replace("3","ë").replace("C","sh").replace("S","sh").replace("c","s")
        chairs=sorted(YAN18,key=len,reverse=True)
    else:
        t=t.replace("C","ch").replace("S","sh").replace("c","ts").replace("h","j").replace("v","b").replace("3","e")
        chairs=sorted(SHI19,key=len,reverse=True)
    out=[]; foreign=0; i=0
    while i<len(t):
        hit=None
        for ch in chairs:
            if t.startswith(ch,i): hit=ch; break
        if hit: out.append(hit); i+=len(hit)
        else:
            if t[i].isalpha(): foreign+=1
            i+=1
    return out,foreign
def load_units():
    units=[]
    for p in sorted((HERE/"data"/"corpus").glob("asjp-*.txt")):
        arm="yanomami" if "-yanomami-" in p.name else "shipibo"
        units.append((p.stem,arm,p.read_text(encoding="utf-8")))
    p=HERE/"data"/"corpus"/"wiktionary-yanomamo-lemmas.txt"
    if p.exists(): units.append(("wiktionary-yanomamo","yanomami",p.read_text(encoding="utf-8")))
    return units
# 93 - Live, Love, and let Love, Live.
