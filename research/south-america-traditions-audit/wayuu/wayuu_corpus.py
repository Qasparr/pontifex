#!/usr/bin/env python3
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is the bridge."
# WAYUU_CORPUS.PY — South America Source 7. MECHANISM: 20-chair tokenizer
# (ch/sh one chair, ü sixth vowel, ' glottal chair), foreign apart, counts.
# DOCTRINE: order a ch e i j k l m n o p r s sh t u ü w y ' is ATTESTED in
# the seated witness itself (Aacheemaajatü wayuu, ALIV alphabet, 20 letters
# = 6 vowels + 14 consonants); reasoning rides with every assignment.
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
WA20=["a","ch","e","i","j","k","l","m","n","o","p","r","s","sh","t","u","ü","w","y","'"]
VOWELS=["a","e","i","o","u","ü"]
# Agrippa Latin bank (ATTESTED Latin; on Wayuunaiki DERIVED): a1 e5 i9 j9
# (i/j one seat) k10 l20 m30 n40 o50 p60 r80 s90 t100 u200; ch=c+h=3+8=11,
# sh=s+h=90+8=98 (ligature-sum, Yoruba/Maori precedent); ü=200 beside u
# (Germanic precedent in house bank: Ü 200); w and ' UNSEATED (no Latin seat).
AGRIPPA={"a":1,"ch":11,"e":5,"i":9,"j":9,"k":10,"l":20,"m":30,"n":40,"o":50,
"p":60,"r":80,"s":90,"sh":98,"t":100,"u":200,"ü":200,"y":400}
ORDINAL={c:i+1 for i,c in enumerate(WA20)}
def fold(s):
    s=unicodedata.normalize("NFC",s).lower()
    for k in "áéíóú": s=s.replace(k,{"á":"a","é":"e","í":"i","ó":"o","ú":"u"}[k])
    for k in "ꞌʼ’‘`´": s=s.replace(k,"'")
    return s
def tokenize_letters(text):
    t=fold(text); out=[]; foreign=Counter(); i=0
    while i<len(t):
        if t[i:i+2] in ("ch","sh"): out.append(t[i:i+2]); i+=2; continue
        c=t[i]
        if c in WA20: out.append(c)
        elif c.isalpha(): foreign[c]+=1
        i+=1
    return out,foreign
def words(text): return re.findall(r"[A-Za-zÜüÁáÉéÍíÓóÚú'ꞌ]+",text)
def load_witness():
    man=json.loads((CORPUS/"guc-witness/manifest.json").read_text())
    return [(m["title"],(CORPUS/"guc-witness"/m["file"]).read_text(errors="ignore")) for m in man["articles"]],man
def sha(s): return hashlib.sha256(s.encode()).hexdigest()[:12]
if __name__=="__main__":
    units,man=load_witness(); alltxt="\n".join(t for _,t in units)
    letters,foreign=tokenize_letters(alltxt); c=Counter(letters)
    print("stats",man["stats"]); print("units",len(units),"chars",len(alltxt),"sha",sha(alltxt),"words",len(words(alltxt)),"native-letters",len(letters))
    print("counts",{k:c.get(k,0) for k in WA20})
    v=sum(c[x] for x in VOWELS); print("vowels",v,round(100*v/len(letters),2),"%",{x:c[x] for x in VOWELS})
    print("foreign",foreign.most_common(15),sum(foreign.values()))
    # double vowels / geminates / word shape
    t=fold(alltxt)
    print("double-vowels",{x+x:t.count(x+x) for x in VOWELS},sum(t.count(x+x) for x in VOWELS))
    print("geminate-cons",{x+x:t.count(x+x) for x in "ptkmn"},sum(t.count(x+x) for x in "ptkmn"))
    print("glottal-chairs",c["'"],"ü",c["ü"],"ch",c["ch"],"sh",c["sh"],"w",c["w"])
    ws=[fold(w).strip("'") for w in words(alltxt)]; ws=[w for w in ws if w]
    native=[w for w in ws if all(ch in "acheijklmnoprstuüwy'" for ch in w)]
    endv=sum(1 for w in native if w[-1] in VOWELS)
    print("native-words",len(native),"end-vowel",endv,round(100*endv/max(1,len(native)),2),"%")
    for title,txt in units:
        l,_=tokenize_letters(txt); print(" unit",title,len(txt),sha(txt),"letters",len(l))
