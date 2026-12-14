#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge."
# AYMARA_CORPUS.PY — South America Source 2. MECHANISM: tokenizer
# seats the Unified Alphabet's 29 chairs (3 vowels + 26 consonants;
# long ä ï ü fold to base, counted apart); trigraph chh/ch' before
# digraphs ch/ph/th/kh/qh/ll and ejectives p'/t'/k'/q' before
# singles, so no chair is split by its own spelling. DOCTRINE:
# Bertonio 1612 Spanish dress (e o b d f g v z...) counted foreign
# apart; witness e/o likewise — the 3-vowel court is measured,
# never assumed. ORDER = unified alphabetical order of record.
# VALUE = Agrippa Latin bank on Aymara DERIVED: digraphs summed
# (ch=c+h, ph=p+h, ll=l+l), ejective mark carries no value so
# p'=p etc., j=i seat (9), u=v seat (200), x=300, y=400;
# w and ñ UNSEATED (no Agrippa chair), dropped+counted in VALUE.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================
import hashlib, json, re, unicodedata
from collections import Counter
from pathlib import Path
HERE = Path(__file__).resolve().parent
CORPUS = HERE / "data" / "corpus"
# Unified alphabetical order of record (29 chairs).
AY29 = ["a","ch","chh","ch'","i","j","k","kh","k'","l","ll","m","n","ñ",
        "p","ph","p'","q","qh","q'","r","s","t","th","t'","u","w","x","y"]
VOWELS = ["a","i","u"]
LONG = {"ä":"a","ï":"i","ü":"u"}
AGRIPPA_BASE = dict(a=1,b=2,c=3,d=4,e=5,f=6,g=7,h=8,i=9,j=9,k=10,l=20,
                    m=30,n=40,o=50,p=60,q=70,r=80,s=90,t=100,u=200,x=300,y=400)
def _val(chair):
    # MECHANISM: sum letter values, apostrophe silent; w/ñ unseated.
    if chair in ("w","ñ"): return None
    return sum(AGRIPPA_BASE[c] for c in chair if c != "'")
AGRIPPA = {c:_val(c) for c in AY29 if _val(c) is not None}
ORDINAL = {c:i+1 for i,c in enumerate(AY29)}
TRI = ["chh","ch'"]; DI = ["ch","ph","th","kh","qh","ll","p'","t'","k'","q'"]
def fold(s):
    s = unicodedata.normalize("NFC", s).lower().replace("’","'").replace("‘","'")
    for k,v in LONG.items(): s = s.replace(k,v)
    return s
def tokenize_letters(text):
    """Return Aymara letter-chairs; foreign letters counted apart."""
    t = fold(text); out=[]; foreign=Counter(); i=0
    while i < len(t):
        if t[i:i+3] in TRI: out.append(t[i:i+3]); i+=3; continue
        if t[i:i+2] in DI: out.append(t[i:i+2]); i+=2; continue
        c = t[i]
        if c in AY29: out.append(c)
        elif c.isalpha(): foreign[c]+=1
        i+=1
    return out, foreign
def words(text):
    return re.findall(r"[A-Za-zÄäÏïÜüÑñ']+", text)
def load_vocab(): return (CORPUS/"bertonio-1612-vocabulario.txt").read_text(errors="ignore")
def load_arte(): return (CORPUS/"bertonio-1612-arte.txt").read_text(errors="ignore")
def load_witness():
    man = json.loads((CORPUS/"ay-witness"/"manifest.json").read_text())
    return [(m["title"], (CORPUS/"ay-witness"/m["file"]).read_text(errors="ignore")) for m in man]
def sha(s): return hashlib.sha256(s.encode()).hexdigest()[:12]
if __name__ == "__main__":
    for name, txt in [("bertonio-vocab1612",load_vocab()),("bertonio-arte1612",load_arte())]:
        letters,foreign = tokenize_letters(txt); c=Counter(letters)
        print(name,"chars",len(txt),"sha",sha(txt),"words",len(words(txt)),"native-chairs",len(letters))
        print(" counts",{k:c.get(k,0) for k in AY29})
        print(" vowels",sum(c[v] for v in VOWELS),round(100*sum(c[v] for v in VOWELS)/max(1,len(letters)),2),"%")
        print(" long-vowels",sum(txt.lower().count(k) for k in LONG),{k:txt.lower().count(k) for k in LONG})
        print(" foreign",foreign.most_common(15),"foreign-total",sum(foreign.values()))
        print(" e-o foreign",foreign.get("e",0),foreign.get("o",0))
    units=load_witness(); alltxt="\n".join(t for _,t in units)
    letters,foreign=tokenize_letters(alltxt); c=Counter(letters)
    print("ay-witness units",len(units),"chars",len(alltxt),"words",len(words(alltxt)),"native-chairs",len(letters))
    print(" counts",{k:c.get(k,0) for k in AY29})
    print(" vowels",sum(c[v] for v in VOWELS),round(100*sum(c[v] for v in VOWELS)/max(1,len(letters)),2),"%")
    print(" long-vowels",sum(alltxt.lower().count(k) for k in LONG),{k:alltxt.lower().count(k) for k in LONG})
    print(" foreign",foreign.most_common(15),"foreign-total",sum(foreign.values()))
    for title,txt in units: print(" unit",title,len(txt),sha(txt))
    # Word-shape census: vowel-final? consonant-final (vowel deletion court)?
    for name,txt in [("bertonio-vocab",load_vocab()),("witness",alltxt)]:
        ws=[fold(w).strip("'") for w in words(txt)]
        native=[]
        for w in ws:
            ch,_=tokenize_letters(w)
            # native iff chairs rejoin to the word entire
            if "".join(ch)==w and w: native.append((w,ch))
        endv=sum(1 for w,ch in native if ch[-1] in VOWELS)
        clus=sum(1 for w,ch in native if any(a not in VOWELS and b not in VOWELS for a,b in zip(ch,ch[1:])))
        print(name,"native-words",len(native),"end-vowel",endv,round(100*endv/max(1,len(native)),2),"%","cluster-words",clus)
    # Evidential / suffix string courts in witness (surface counts only)
    low=fold(alltxt)
    for suf in ["wa","pacha","tayna","chi","saña","sawa","siwa"]:
        print("witness suffix-string",suf,low.count(suf))
# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
