#!/usr/bin/env python3
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is the bridge."
# MAORI_CORPUS.PY — Oceania Source 1. Seats: Grey 1854 Maori (PD, OCR),
# Grey 1855 English (PD), mi.wikipedia witness (CC BY-SA, macron seat).
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
import hashlib, json, re, unicodedata
from collections import Counter
from pathlib import Path
HERE=Path(__file__).resolve().parent
CORPUS=HERE/"data"/"corpus"
# Modern order of record: A E H I K M N O P R T U W Ng Wh (digraphs last)
MA15=["a","e","h","i","k","m","n","o","p","r","t","u","w","ng","wh"]
# Williams 1862 order: ng after n, wh last
WILLIAMS15=["a","e","h","i","k","m","n","ng","o","p","r","t","u","w","wh"]
VOWELS=["a","e","i","o","u"]
MACRON={"ā":"a","ē":"e","ī":"i","ō":"o","ū":"u"}
# Agrippa Latin bank (ATTESTED for Latin; on Maori DERIVED). w unseated.
AGRIPPA={"a":1,"e":5,"h":8,"i":9,"k":10,"m":30,"n":40,"o":50,"p":60,"r":80,"t":100,"u":200}
# ng = n+g ; g=7 in Agrippa, so ng=47 DERIVED ligature-sum. wh: w unseated -> wh unseated.
AGRIPPA["ng"]=47
ORDINAL={c:i+1 for i,c in enumerate(MA15)}
def fold(s):
    s=unicodedata.normalize("NFC",s).lower()
    for k,v in MACRON.items(): s=s.replace(k,v)
    return s
def tokenize_letters(text):
    """Return list of Maori letter-chairs (ng/wh one chair), foreign letters apart."""
    t=fold(text); out=[]; foreign=Counter(); i=0
    while i<len(t):
        if t[i:i+2] in ("ng","wh"): out.append(t[i:i+2]); i+=2; continue
        c=t[i]
        if c in MA15: out.append(c)
        elif c.isalpha(): foreign[c]+=1
        i+=1
    return out,foreign
def words(text):
    return re.findall(r"[A-Za-zĀāĒēĪīŌōŪū]+",text)
def load_grey():
    return (CORPUS/"grey-1854-maori-clean.txt").read_text(errors="ignore")
def load_english():
    return (CORPUS/"grey-1855-english.txt").read_text(errors="ignore")
def load_witness():
    man=json.loads((CORPUS/"mi-witness"/"manifest.json").read_text())
    units=[]
    for m in man:
        txt=(CORPUS/"mi-witness"/m["file"]).read_text(errors="ignore")
        units.append((m["title"],txt))
    return units
def sha(s): return hashlib.sha256(s.encode()).hexdigest()[:12]
if __name__=="__main__":
    for name,txt in [("grey1854",load_grey()),("grey1855en",load_english())]:
        letters,foreign=tokenize_letters(txt); c=Counter(letters)
        print(name,"chars",len(txt),"sha",sha(txt),"words",len(words(txt)),"native-letters",len(letters))
        print(" counts",{k:c.get(k,0) for k in MA15})
        print(" vowels",sum(c[v] for v in VOWELS), round(100*sum(c[v] for v in VOWELS)/max(1,len(letters)),2),"%")
        print(" macrons",sum(txt.lower().count(k) for k in MACRON), {k:txt.lower().count(k) for k in MACRON})
        print(" foreign",foreign.most_common(15), "foreign-total",sum(foreign.values()))
    units=load_witness(); alltxt="\n".join(t for _,t in units)
    letters,foreign=tokenize_letters(alltxt); c=Counter(letters)
    print("mi-witness units",len(units),"chars",len(alltxt),"words",len(words(alltxt)),"native-letters",len(letters))
    print(" counts",{k:c.get(k,0) for k in MA15})
    print(" vowels",sum(c[v] for v in VOWELS), round(100*sum(c[v] for v in VOWELS)/max(1,len(letters)),2),"%")
    print(" macrons",sum(alltxt.lower().count(k) for k in MACRON), {k:alltxt.lower().count(k) for k in MACRON})
    print(" foreign",foreign.most_common(15),"foreign-total",sum(foreign.values()))
    for title,txt in units: print(" unit",title,len(txt),sha(txt))
    # word-shape census on witness + grey: ends in vowel? consonant clusters?
    for name,txt in [("grey1854",load_grey()),("witness",alltxt)]:
        ws=[fold(w) for w in words(txt)]
        native=[w for w in ws if all(ch in "aehikmnoprtuwg" for ch in w)]
        endv=sum(1 for w in native if w[-1] in VOWELS)
        # cluster = two consonant chairs adjacent (ng/wh single)
        def chairs(w):
            out=[];i=0
            while i<len(w):
                if w[i:i+2] in ("ng","wh"): out.append(w[i:i+2]);i+=2
                else: out.append(w[i]);i+=1
            return out
        clus=0; tot=0
        for w in native:
            ch=chairs(w); tot+=1
            if any(a not in VOWELS and b not in VOWELS for a,b in zip(ch,ch[1:])): clus+=1
        print(name,"native-words",len(native),"end-vowel",endv,round(100*endv/max(1,len(native)),2),"%","cluster-words",clus)
