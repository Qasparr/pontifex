#!/usr/bin/env python3
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is the bridge."
# LAKOTA_CORPUS.PY — North America Source 5. MECHANISM: 41-chair tokenizer
# (Standard Lakota Orthography; nasal aŋ/iŋ/uŋ one chair each, aspirate/
# ejective digraphs one chair each), foreign apart, counts; PD courts
# counted beside (Riggs 1852/1890, Mallery 1893 winter counts).
# DOCTRINE: 5 oral + 3 nasal vowels ATTESTED apparatus; consonant count
# parts at the counting seat (Rood & Taylor 26-or-28); reasoning inline.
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
HERE = Path(__file__).resolve().parent; CORPUS = HERE / "data/corpus"
# ORDER seat (DERIVED dictionary order, Standard Orthography): vowels with
# their nasal chairs beside them, caron chairs beside their base letters,
# aspirate (h/ȟ) and ejective (') chairs after the plain chair — reasoning:
# the dictionary sorts by sound-family, so the table does too.
CHAIRS = ["a","aŋ","b","č","čh","č'","e","g","ǧ","h","ȟ","ȟ'","i","iŋ",
          "k","kh","kȟ","k'","l","m","n","o","p","ph","pȟ","p'","s","s'",
          "š","š'","t","th","tȟ","t'","u","uŋ","w","y","z","ž","'"]
VOWELS = ["a","e","i","o","u"]; NASAL = ["aŋ","iŋ","uŋ"]
EJECTIVES = ["p'","t'","č'","k'","s'","š'","ȟ'"]
ASPIRATES = ["ph","th","čh","kh","pȟ","tȟ","kȟ"]
# Agrippa Latin bank (ATTESTED Latin; on Lakota DERIVED): a1 b2 e5 g7 h8
# i9 k10 l20 m30 n40 o50 p60 s90 t100 u200 y400 z500; caron chairs seat
# at base value (č=c3, ǧ=g7, ȟ=h8, š=s90, ž=z500 — diacritic, not new
# letter, DERIVED); aspirate digraphs ligature-sum (čh=3+8=11, kh=18,
# ph=68, th=108, kȟ/pȟ/tȟ same sums); ejectives, nasal chairs, w and '
# UNSEATED (no Latin seat for glottalization/nasalization) dropped+counted.
AGRIPPA = {"a":1,"b":2,"č":3,"čh":11,"e":5,"g":7,"ǧ":7,"h":8,"ȟ":8,"i":9,
           "k":10,"kh":18,"kȟ":18,"l":20,"m":30,"n":40,"o":50,"p":60,
           "ph":68,"pȟ":68,"s":90,"š":90,"t":100,"th":108,"tȟ":108,
           "u":200,"y":400,"z":500,"ž":500}
ORDINAL = {c: i+1 for i, c in enumerate(CHAIRS)}
ACCENT = {"á":"a","é":"e","í":"i","ó":"o","ú":"u","à":"a","è":"e","ì":"i","ò":"o","ù":"u"}
def fold(s):
    s = unicodedata.normalize("NFC", s).lower()
    for k, v in ACCENT.items(): s = s.replace(k, v)
    for k in "ꞌʼ’‘`´": s = s.replace(k, "'")
    return s
def tokenize_letters(text):
    t = fold(text); out = []; foreign = Counter(); i = 0
    multi = sorted([c for c in CHAIRS if len(c) > 1], key=len, reverse=True)
    while i < len(t):
        hit = next((m for m in multi if t.startswith(m, i)), None)
        if hit: out.append(hit); i += len(hit); continue
        c = t[i]
        if c in CHAIRS: out.append(c)
        elif c == "ŋ": out.append("ŋ")  # stray velar nasal, counted apart
        elif c.isalpha(): foreign[c] += 1
        i += 1
    return out, foreign
def words(text): return re.findall(r"[^\W\d_]+(?:'[^\W\d_]+)*", text, re.UNICODE)
def load_witness():
    man = json.loads((CORPUS / "lkt-witness/manifest.json").read_text())
    return [(m["title"], (CORPUS / "lkt-witness" / m["file"]).read_text(errors="ignore"))
            for m in man["articles"]], man
def sha(s): return hashlib.sha256(s.encode()).hexdigest()[:12]
if __name__ == "__main__":
    units, man = load_witness(); alltxt = "\n".join(t for _, t in units)
    letters, foreign = tokenize_letters(alltxt); c = Counter(letters)
    native = [x for x in letters if x in CHAIRS]
    print("witness pages_total", man["pages_total"], "units", len(units),
          "chars", len(alltxt), "sha", sha(alltxt), "words", len(words(alltxt)),
          "native-letters", len(native), "stray-ŋ", c.get("ŋ", 0))
    print("counts", {k: c.get(k, 0) for k in CHAIRS})
    v = sum(c[x] for x in VOWELS); nv = sum(c[x] for x in NASAL)
    print("oral-vowels", v, round(100*v/len(native), 2), "%",
          {x: c[x] for x in VOWELS})
    print("nasal-vowels", nv, round(100*nv/len(native), 2), "%",
          {x: c[x] for x in NASAL})
    print("ejectives", {x: c[x] for x in EJECTIVES}, sum(c[x] for x in EJECTIVES))
    print("aspirates", {x: c[x] for x in ASPIRATES}, sum(c[x] for x in ASPIRATES))
    print("chairs>0", sum(1 for k in CHAIRS if c[k] > 0), "of", len(CHAIRS),
          "empty", [k for k in CHAIRS if c[k] == 0])
    print("foreign", foreign.most_common(15), sum(foreign.values()))
    print("gender-particles yelo/ksto/ye/yo/he/hwo counts in witness:",
          {w: len(re.findall(r"(?i)\b" + w + r"\b", fold(alltxt)))
           for w in ["yelo","kšto","ye","yo","he","hwo","huŋwo"]})
    for title, txt in units:
        l, _ = tokenize_letters(txt)
        print(" unit", title, len(txt), sha(txt), "letters", len([x for x in l if x in CHAIRS]))
    # PD courts, counted in the fetched texts themselves
    for f in ["riggs1852.txt", "riggs1890.txt", "mallery1893.txt"]:
        t = (CORPUS / f).read_text(errors="ignore")
        tn = re.sub(r"\s+", " ", t)
        print(f, "chars", len(t), "sha", sha(t),
              "winter-count-mentions", tn.lower().count("winter count"),
              "Lone-Dog", tn.count("Lone-Dog"), "Battiste", tn.count("Battiste"))
    r52 = re.sub(r"\s+", " ", (CORPUS / "riggs1852.txt").read_text(errors="ignore"))
    m = re.search(r"more than sixteen thousand words", r52)
    print("Riggs1852 preface court:", r52[m.start()-120:m.end()+40] if m else "NOT FOUND")
    mal = re.sub(r"\s+", " ", (CORPUS / "mallery1893.txt").read_text(errors="ignore"))
    m = re.search(r"seventy-one years commencing with the winter of A\. D\. 1800", mal)
    print("Mallery Lone-Dog court:", mal[m.start()-80:m.end()+60] if m else "NOT FOUND")
    for cyc in ["901-1000", "1141-1280", "1421-1700"]:
        print("Battiste cycle", cyc, mal.count(cyc))
