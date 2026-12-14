#!/usr/bin/env python3
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is the bridge."
# CHEROKEE_CORPUS.PY — North America Source 3, Cherokee syllabary.
# MECHANISM: syllabary chart from Unicode order U+13A0-13F5, transliteration from unicodedata names; NT corpus counts, vowel-column shares, mv seat, Unicode block census.
# DOCTRINE: counts before claims; reasoning inline; tiers printed;
# NOT-SEATED over invention; gates carry proof and falsifier.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause

import unicodedata, json, re
from collections import Counter
from pathlib import Path
HERE=Path(__file__).resolve().parent
# DOCTRINE: chart order = Worcester recitation order = Unicode order for
# the 85 (reasoning: Unicode seated the chart order; mv U+13F5 archaic 86th).
CHART=[chr(c) for c in range(0x13A0,0x13F5)]          # 85 modern
ARCHAIC=chr(0x13F5)                                    # mv, dropped
def translit(ch):
    # MECHANISM: "CHEROKEE LETTER GA" -> "ga"; bare s stays "s".
    return unicodedata.name(ch,"").replace("CHEROKEE LETTER ","").lower()
TRANS={c:translit(c) for c in CHART+[ARCHAIC]}
# Vowel column of each syllable: final letter of transliteration, except
# bare s (no vowel) and nah/hna (a-column with h coda/onset, reasoning printed).
def vowel_col(t):
    if t=="s": return "none"
    if t in ("nah","hna"): return "a"
    return t[-1]  # a e i o u v
AGRIPPA=dict(a=1,b=2,c=3,d=4,e=5,f=6,g=7,h=8,i=9,j=9,k=10,l=20,m=30,n=40,
             o=50,p=60,q=70,r=80,s=90,t=100,u=200,v=200,w=0,x=300,y=400,z=500)
# Reasoning: Agrippa Latin bank ATTESTED for Latin; on Cherokee
# transliteration DERIVED. u/v both 200 (classical seat); q in qua-row 70.
def load_nt():
    text=(HERE/"data/CHRCNT-1860.txt").read_text(encoding="utf-8",errors="replace")
    return text
def syllables(text):
    return [c for c in text if 0x13A0<=ord(c)<=0x13FD]
def main():
    text=load_nt(); syl=syllables(text); cnt=Counter(syl)
    modern=sum(cnt[c] for c in CHART); mv=cnt.get(ARCHAIC,0)
    lower=sum(n for c,n in cnt.items() if ord(c)>=0x13F8)
    cols=Counter(); rows=Counter()
    for c in CHART:
        cols[vowel_col(TRANS[c])]+=cnt[c]
    words=re.findall(r"[\u13a0-\u13fd]+",text)
    # Unicode census from this python's unicodedata (version printed).
    def assigned(lo,hi):
        return [chr(c) for c in range(lo,hi+1) if unicodedata.name(chr(c),None)]
    cher=assigned(0x13A0,0x13FF); supp=assigned(0xAB70,0xABBF)
    out={"unicode_version":unicodedata.unidata_version,
      "nt_chars":len(text),"nt_syllables_total":len(syl),"nt_modern85":modern,
      "nt_mv_archaic":mv,"nt_lowercase":lower,"nt_words":len(words),
      "nt_distinct_modern":sum(1 for c in CHART if cnt[c]>0),
      "nt_missing_modern":[TRANS[c] for c in CHART if cnt[c]==0],
      "vowel_columns":dict(cols),
      "vowel_column_pct":{k:round(100*v/modern,2) for k,v in sorted(cols.items())},
      "top15":[(TRANS[c],cnt[c]) for c,_ in cnt.most_common(15) if c in TRANS],
      "rarest10":[(TRANS[c],cnt[c]) for c in sorted(CHART,key=lambda c:cnt[c])[:10]],
      "counts":{TRANS[c]:cnt[c] for c in CHART},
      "unicode_cherokee_block_assigned":len(cher),
      "unicode_cherokee_upper":sum(1 for c in cher if "SMALL" not in unicodedata.name(c)),
      "unicode_cherokee_lower_in_block":sum(1 for c in cher if "SMALL" in unicodedata.name(c)),
      "unicode_supplement_assigned":len(supp),
      "chart85":"".join(CHART),"translit85":[TRANS[c] for c in CHART]}
    (HERE/"corpus_counts.json").write_text(json.dumps(out,indent=2,ensure_ascii=False))
    print(json.dumps({k:v for k,v in out.items() if k not in ("counts","chart85","translit85")},indent=2,ensure_ascii=False))
if __name__=="__main__": main()
