#!/usr/bin/env python3
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is the bridge."
# DINE_CORPUS.PY — North America Source 4 (Diné/Navajo). MECHANISM: the
# 36-chair Young & Morgan alphabet (4 vowels a e i o interleaved with 32
# consonant graphemes incl. digraphs ch/dl/dz/gh/hw/kw/sh/tl/ts/zh, the
# ejectives ch'/k'/t'/tl'/ts', barred ł, x as h-variant, glottal ' as a
# chair entire); longest-match tokenizer folding tone/nasal diacritics to
# the base vowel chair (á/ą/ą́ -> a) while counting them apart as courts.
# DOCTRINE: a chair is one sound in the people's own orthography; digraphs
# are one chair, never two letters pretending. Foreign letters counted
# apart, never cleaned into the tongue.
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
HERE = Path(__file__).resolve().parent
# The 36 chairs in standard alphabetical order (Wiktionary appendix order).
CHAIRS = ["a","b","ch","ch'","d","dl","dz","e","g","gh","h","hw","i","j",
          "k","k'","kw","l","ł","m","n","o","s","sh","t","t'","tł","tł'",
          "ts","ts'","w","x","y","z","zh","'"]
VOWELS = ["a","e","i","o"]
EJECTIVES = ["ch'","k'","t'","tł'","ts'"]
# Agrippa Latin bank (ATTESTED for Latin; on Diné DERIVED). Digraphs summed
# (ligature law); ł seated beside l=20 DERIVED; ' unseated (no Latin value).
AGRIPPA_BASE = dict(a=1,b=2,c=3,d=4,e=5,f=6,g=7,h=8,i=9,j=9,k=10,l=20,m=30,
                    n=40,o=50,p=60,q=70,r=80,s=90,t=100,u=200,x=300,y=400,z=500)
def agrippa(chair):
    # w and glottal have no Agrippa seat (Wayuu precedent): hw/kw/w/' unseated
    if "'" in chair and chair != "'" and chair not in ("ch'","k'","t'","tł'","ts'"):
        return None
    if chair == "'" or "w" in chair: return None
    if chair == "ł": return 20
    return sum(20 if c=="ł" else AGRIPPA_BASE[c] for c in chair if c != "'")  # ł beside l=20 DERIVED
AGRIPPA = {c: agrippa(c) for c in CHAIRS if agrippa(c) is not None}
ORDINAL = {c: i+1 for i, c in enumerate(CHAIRS)}
def fold_char(ch):
    # MECHANISM: strip combining marks (acute=high tone, ogonek=nasal) to base.
    return "".join(c for c in unicodedata.normalize("NFD", ch)
                   if unicodedata.category(c) != "Mn")
def normalize(text):
    return text.lower().replace("ʼ", "'").replace("’", "'").replace("´", "'")
def tokenize(text):
    """Longest-match chairs; returns (chairs, foreign_counter, marks)."""
    t = normalize(text); chairs = []; foreign = Counter(); marks = Counter()
    i = 0
    while i < len(t):
        ch = t[i]
        if ch.isspace() or ch in "0123456789.,;:!?()[]{}<>\"“”«»-–—/\\|@#%*+=_~^":
            i += 1; continue
        # count tone/nasal marks on the raw char before folding
        decomp = unicodedata.normalize("NFD", ch)
        if "́" in decomp: marks["high_tone"] += 1
        if "̨" in decomp: marks["nasal"] += 1
        folded = fold_char(ch)
        matched = None
        for L in (3, 2, 1):  # tł' is 3 glyphs; ch'/dl/etc 2
            cand_raw = t[i:i+L]
            cand = "".join(fold_char(c) for c in cand_raw)
            if cand in CHAIRS:
                matched = cand; i += L; break
        if matched:
            chairs.append(matched)
        else:
            if folded.isalpha(): foreign[folded] += 1
            i += 1
    return chairs, foreign, marks
def load_witness():
    man = json.loads((HERE/"data/corpus/nv-witness/manifest.json").read_text())
    units = []
    for u in man["units"]:
        units.append((u["title"], (HERE/u["file"]).read_text(encoding="utf-8")))
    return units, man
def main():
    units, man = load_witness()
    total = Counter(); foreign = Counter(); marks = Counter(); words = 0
    long_v = Counter(); per_unit = []
    for title, text in units:
        chairs, f, m = tokenize(text)
        total.update(chairs); foreign.update(f); marks.update(m)
        words += len(re.findall(r"[^\W\d_']+", text, re.UNICODE))
        # long vowels: doubled identical vowel chairs adjacent in chair stream
        for a, b in zip(chairs, chairs[1:]):
            if a == b and a in VOWELS: long_v[a*2] += 1
        per_unit.append((title, len(text), len(chairs)))
        print(f"UNIT {title!r} chars={len(text)} chairs={len(chairs)}")
    n = sum(total.values()); v = sum(total[c] for c in VOWELS)
    print(f"UNITS {len(units)} native_chairs={n} words~{words}")
    print(f"VOWEL chairs={v} share={100*v/n:.2f}% " +
          " ".join(f"{c}={total[c]}" for c in VOWELS))
    print("CHAIR COUNTS " + " ".join(f"{c}={total[c]}" for c in CHAIRS))
    print(f"CHAIRS PRESENT {sum(1 for c in CHAIRS if total[c]>0)}/36 "
          f"absent={[c for c in CHAIRS if total[c]==0]}")
    print(f"EJECTIVES total={sum(total[c] for c in EJECTIVES)} " +
          " ".join(f"{c}={total[c]}" for c in EJECTIVES))
    print(f"ł={total['ł']} glottal'={total[chr(39)]} x={total['x']} hw={total['hw']} kw={total['kw']}")
    print(f"MARKS high_tone={marks['high_tone']} nasal={marks['nasal']} "
          f"long_vowel_pairs={sum(long_v.values())} {dict(long_v)}")
    print(f"FOREIGN total={sum(foreign.values())} {dict(foreign.most_common())}")
    print(f"MANIFEST sha256[:12]={man['sha256'][:12]} articles_at_fetch={man['articles']}")
if __name__ == "__main__":
    main()
