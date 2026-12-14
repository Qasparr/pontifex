#!/usr/bin/env python3
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is the bridge."
# NAHUATL_CORPUS.PY — North America Source 2. MECHANISM: 19-chair phonemic
# tokenizer over colonial orthography (ch/tl/tz one chair; hu/uh=w;
# cu=kw; c/qu=k, c before e/i and z/ç=s; h=saltillo chair), foreign apart,
# counts; Molina 1571 OCR counted apart as mixed Spanish/Nahuatl witness.
# DOCTRINE: 4 vowels a e i o + 15 consonants = 19 phonemes (apparatus);
# order below DERIVED for the instrument, reasoning in TABVLA; length and
# saltillo largely unmarked in colonial spelling, printed as boundary.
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
HERE=Path(__file__).resolve().parent; CORPUS=HERE/"data/corpus"
# ORDER (DERIVED instrument order, vowels/consonants interleaved by
# Molina's aviso sequence a c e h i l m n o p q t v x expanded to phonemes):
NA19=["a","ch","e","h","i","k","kw","l","m","n","o","p","s","t","tl","tz","w","x","y"]
VOWELS=["a","e","i","o"]
# Agrippa Latin bank (ATTESTED Latin; on Nahuatl DERIVED): a1 e5 h8 i9
# k10 l20 m30 n40 o50 p60 s90 t100 x300 y400; ch=c+h=3+8=11,
# tl=t+l=100+20=120, tz=t+z=100+500=600 (ligature-sum, house precedent);
# kw and w UNSEATED (no Latin w seat; kw carries w, printed empty).
AGRIPPA={"a":1,"ch":11,"e":5,"h":8,"i":9,"k":10,"l":20,"m":30,"n":40,"o":50,
"p":60,"s":90,"t":100,"tl":120,"tz":600,"x":300,"y":400}
ORDINAL={c:i+1 for i,c in enumerate(NA19)}
def fold(s):
    s=unicodedata.normalize("NFC",s).lower()
    # macrons (length) folded to plain vowel, counted apart in main()
    for k,v in {"ā":"a","ē":"e","ī":"i","ō":"o","á":"a","é":"e","í":"i","ó":"o","ú":"u"}.items():
        s=s.replace(k,v)
    return s
def tokenize_letters(text):
    t=fold(text); out=[]; foreign=Counter(); i=0
    while i<len(t):
        two=t[i:i+2]
        if two in ("ch","tl","tz"): out.append(two); i+=2; continue
        if two=="hu": out.append("w"); i+=2; continue
        if two=="cu": out.append("kw"); i+=2; continue
        if two=="qu":
            # qu before e/i = k; qu before a = kw (colonial law, apparatus)
            out.append("kw" if i+2<len(t) and t[i+2]=="a" else "k"); i+=2; continue
        if two=="uh" and (i+2>=len(t) or not t[i+2].isalpha()):
            out.append("w"); i+=2; continue
        c=t[i]
        if c=="c":
            out.append("s" if i+1<len(t) and t[i+1] in "ei" else "k")
        elif c in "zç": out.append("s")
        elif c in NA19: out.append(c)
        elif c.isalpha(): foreign[c]+=1
        i+=1
    return out,foreign
def words(text): return re.findall(r"[A-Za-zÀ-ÿĀāĒēĪīŌō']+",text)
def load_witness():
    man=json.loads((CORPUS/"nah-witness/manifest.json").read_text())
    return [(m["title"],(CORPUS/"nah-witness"/m["file"]).read_text(errors="ignore")) for m in man["articles"]],man
def sha(s): return hashlib.sha256(s.encode()).hexdigest()[:12]
if __name__=="__main__":
    units,man=load_witness(); alltxt="\n".join(t for _,t in units)
    letters,foreign=tokenize_letters(alltxt); c=Counter(letters)
    print("stats",man["stats"]); print("units",len(units),"chars",len(alltxt),"sha",sha(alltxt),"words",len(words(alltxt)),"native-letters",len(letters))
    print("counts",{k:c.get(k,0) for k in NA19})
    v=sum(c[x] for x in VOWELS); print("vowels",v,round(100*v/len(letters),2),"%",{x:c[x] for x in VOWELS})
    print("foreign",foreign.most_common(15),sum(foreign.values()))
    low=alltxt.lower()
    print("macron-long-vowels",{x:low.count(x) for x in "āēīō"},sum(low.count(x) for x in "āēīō"))
    print("saltillo-h-chairs",c["h"],"tl",c["tl"],"tz",c["tz"],"ch",c["ch"],"kw",c["kw"],"w",c["w"],"x",c["x"])
    ws=[fold(w) for w in words(alltxt)]
    tl_end=sum(1 for w in ws if w.endswith("tl")); tli_end=sum(1 for w in ws if w.endswith("tli"))
    li_end=sum(1 for w in ws if w.endswith("li"))
    print("words-ending-tl",tl_end,"tli",tli_end,"li",li_end,"of",len(ws))
    longw=sorted(ws,key=len,reverse=True)[:10]; print("longest-words",[(w,len(w)) for w in longw])
    print("mean-word-len",round(sum(len(w) for w in ws)/len(ws),2))
    for title,txt in units:
        l,f=tokenize_letters(txt); print(" unit",title,len(txt),sha(txt),"letters",len(l),"foreign",sum(f.values()))
    # Molina OCR court: mixed witness, counted apart, never merged.
    mol=(CORPUS/"molina-1571/molina_djvu.txt").read_text(errors="ignore")
    ml,mf=tokenize_letters(mol)
    print("MOLINA chars",len(mol),"words",len(mol.split()),"lines",mol.count(chr(10)),"sha",sha(mol))
    print("MOLINA native-chairs",len(ml),{k:Counter(ml).get(k,0) for k in NA19})
    print("MOLINA foreign-top",mf.most_common(10),sum(mf.values()))
    # Calendar arithmetic court (recomputed, not repeated)
    import math
    print("CALENDAR 13x20",13*20,"18x20+5",18*20+5,"lcm260-365",math.lcm(260,365),
          "52yr",52*365,"73x260",73*260,"molina-entries-est",16500+22600,
          "molina-sheets",118+162,"florentine-folios-x2",1223*2)
    print("CENSUS monolingual-share",round(100*111797/1651958,2))
