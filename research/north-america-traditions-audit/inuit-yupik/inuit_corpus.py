#!/usr/bin/env python3
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is the bridge."
# INUIT_CORPUS.PY — North America Source 7 (Inuit-Yupik & Unangan).
# MECHANISM: syllabics chart (104 core) transliteration; vowel/length/word-length counts on UDHR ike+kal; Unicode UCAS assigned count.
# DOCTRINE: counts recomputed from seated open text; NOT-SEATED over
# invention; every assignment carries its reasoning inline.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause

import re, statistics, unicodedata
from collections import Counter
from pathlib import Path
HERE=Path(__file__).resolve().parent
# Chart rows: reasoning — shape=consonant family, orientation=vowel i/u/a,
# dotted twin=long vowel, small final=no vowel (Canadian Encyclopedia seat).
ROWS=[("", "ᐃᐄᐅᐆᐊᐋ",""),("p","ᐱᐲᐳᐴᐸᐹ","ᑉ"),("t","ᑎᑏᑐᑑᑕᑖ","ᑦ"),
("k","ᑭᑮᑯᑰᑲᑳ","ᒃ"),("g","ᒋᒌᒍᒎᒐᒑ","ᒡ"),("m","ᒥᒦᒧᒨᒪᒫ","ᒻ"),
("n","ᓂᓃᓄᓅᓇᓈ","ᓐ"),("s","ᓯᓰᓱᓲᓴᓵ","ᔅ"),("l","ᓕᓖᓗᓘᓚᓛ","ᓪ"),
("j","ᔨᔩᔪᔫᔭᔮ","ᔾ"),("v","ᕕᕖᕗᕘᕙᕚ","ᕝ"),("r","ᕆᕇᕈᕉᕋᕌ","ᕐ"),
("q","ᕿᖀᖁᖂᖃᖄ","ᖅ"),("ng","ᖏᖐᖑᖒᖓᖔ","ᖕ"),("ł","ᖠᖡᖢᖣᖤᖥ","ᖦ")]
VOW=["i","ii","u","uu","a","aa"]
TRANSLIT={}
for cons,glyphs,final in ROWS:
    for g,v in zip(glyphs,VOW): TRANSLIT[g]=cons+v
    if final: TRANSLIT[final]=cons
CHART=[g for _,glyphs,f in ROWS for g in glyphs]+[f for _,_,f in ROWS if f]
# TABVLA chairs: chart order vowels-first then consonant families (ng/ł as
# digraph/folded seats in Roman stream, reasoning in TABVLA.md).
CHAIRS=["i","u","a","p","t","k","g","m","n","s","l","j","v","r","q"]
AGRIPPA=dict(a=1,b=2,c=3,d=4,e=5,f=6,g=7,h=8,i=9,k=10,l=20,m=30,n=40,o=50,p=60,q=70,r=80,s=90,t=100,u=200,v=200,j=9)
def load(code):
    t=(HERE/f"data/corpus/udhr_{code}.txt").read_text(encoding="utf-8")
    return t.split("-----",1)[1]
def roman_ike():
    return "".join(TRANSLIT.get(c,c) for c in load("ike"))
def units():
    out=[]
    for label,text in [("ike",roman_ike()),("kal",load("kal").lower())]:
        words=re.findall(r"[a-zł]+",text)
        for i in range(8):
            out.append((f"{label}-{i+1}"," ".join(words[i*len(words)//8:(i+1)*len(words)//8])))
    return out
def main():
    ike=load("ike"); rom=roman_ike(); kal=load("kal").lower()
    print("chart core glyphs",len(CHART),"unique",len(set(CHART)))
    print("UCAS block assigned (U+1400-167F)",sum(1 for c in range(0x1400,0x1680) if unicodedata.name(chr(c),"")))
    used=Counter(c for c in ike if c in TRANSLIT)
    print("ike syllabics tokens",sum(used.values()),"distinct used",len(used),"chart unused",sorted(set(CHART)-set(used)))
    print("ike non-chart syllabics",Counter(c for c in ike if 0x1400<=ord(c)<0x1680 and c not in TRANSLIT))
    for label,text in [("ike-syllabic",ike),("ike-roman",rom),("kal-roman",kal)]:
        words=re.findall(r"[^\W\d_]+",text,re.UNICODE)
        lens=[len(w) for w in words]
        print(label,"words",len(words),"meanlen",round(statistics.mean(lens),2),"median",statistics.median(lens),
              "p90",sorted(lens)[int(.9*len(lens))],"max",max(words,key=len),max(lens),
              "words>=15",sum(1 for x in lens if x>=15),"words>=20",sum(1 for x in lens if x>=20))
    for label,text in [("ike-roman",rom),("kal",kal)]:
        letters=Counter(c for c in text if c.isalpha())
        tot=sum(letters.values())
        print(label,"letters",tot,[(c,letters[c],round(100*letters[c]/tot,1)) for c,_ in letters.most_common()])
        print(label,"vowel letters aiu",sum(letters[c] for c in "aiu"),round(100*sum(letters[c] for c in "aiu")/tot,1),
              "e/o allophone letters",letters["e"],letters["o"],
              "double vowels",{d:len(re.findall(d,text)) for d in ["aa","ii","uu"]},
              "geminates",{d:len(re.findall(d,text)) for d in ["pp","tt","kk","qq","mm","nn","ss","ll"]})
    # snow-term published lists counted as lists (roots vs terms kept apart)
    boas=["aput","qana","piqsirpoq","qimuqsuq"]
    proto=["qaniɣ","aniɣu","apun"]
    print("Boas 1911 list counted",len(boas),boas)
    print("Proto-Eskimo snow roots counted",len(proto),proto)
    print("published term counts (apparatus, not roots): Nunavik>=53 CSYupik=40 Wales-ice=70 Woodbury forms~33/meanings15")
if __name__=="__main__": main()
