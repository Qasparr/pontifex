#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Named but no reasoning and no proofs just claims.
# I am not playing that game anymore, period." -- founder,
# 2026-12-14. COURTS.PY -- Oceania Source 3/8 measured courts:
# every count the audit leans on, recomputed from the seated
# PD texts entire. MECHANISM: keyword censuses per witness;
# Samoan native-token census from the 1887 Tusi Paia (tokens
# built only of the 14 proper letters + break, length >= 2,
# foreign-letter tokens counted apart); Tongan native-token
# census from Gifford 1924 paragraphs whose function-word
# density (>=25% of tokens in the Tongan function set, >=20
# tokens) marks them Tongan text rather than English gloss.
# DOCTRINE: OCR noise is printed, never cleaned away silently;
# the filter is itself a claim and its losses are counted.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism -- Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
# =====================================================================
import collections, hashlib, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
CORPUS = os.path.join(HERE, "data", "corpus")

def read(name):
    return open(os.path.join(CORPUS, name), encoding="utf-8",
                errors="ignore").read()

WITNESSES = ["pratt-1893-samoan-grammar-dictionary.txt",
             "turner-1884-samoa.txt", "stair-1897-old-samoa.txt",
             "mariner-martin-1818-tonga.txt",
             "gifford-1924-tongan-myths.txt",
             "samoa-bible-1887-tusi-paia.txt"]
KEYWORDS = ["Tagaloa", "Tangaloa", "Maui", "Tiiti", "mana", "tapu",
            "taboo", "alofa", "ofa", "palolo", "matai", "tulafale",
            "chiefly", "definitive", "fakau", "koma", "taha", "tasi",
            "sefulu", "hongofulu", "Pulotu", "Aho'eitu", "vaka", "va'a"]

# DOCTRINE: the Samoan proper letters per Pratt 1893 p.1 --
# five vowels, nine consonants; the break (') is the fifteenth
# seat when counted, which is exactly ST-06's parting.
SAM_LETTERS = set("aeioufglmnpstv'")
# DOCTRINE: Tongan letters per the modern 17-count; g lives
# only inside the digraph ng, so g is admitted to the token
# filter and ng is counted as one letter downstream.
TON_LETTERS = set("aefhiklmnopstuvg'")
TON_FUNC = {"koe", "pea", "ae", "mo", "oe", "ki", "he", "nae",
            "oku", "ka", "ko", "ia", "ai", "mei", "kihe", "o",
            "e", "a", "foki", "leva", "hono", "ene", "nau",
            "ke", "ihe"}

def samoan_stream():
    toks = re.findall(r"[a-z']+", read(WITNESSES[5]).lower())
    keep = [t for t in toks if len(t) >= 2 and set(t) <= SAM_LETTERS]
    foreign = [t for t in toks
               if any(c in "hkrdwbjxyzcq" for c in t)]
    return toks, keep, foreign

def tongan_stream():
    paras = re.split(r"\n\s*\n", read(WITNESSES[4]))
    sel = []
    for p in paras:
        w = re.findall(r"[a-z']+", p.lower())
        if len(w) >= 20 and sum(x in TON_FUNC for x in w) / len(w) >= 0.25:
            sel.append(p)
    toks = re.findall(r"[a-z']+", " ".join(sel).lower())
    keep = [t for t in toks if set(t) <= TON_LETTERS]
    return paras, sel, toks, keep

def clusters(tokens):
    """MECHANISM: consonant-cluster census -- the open-syllable
    court's measure. A native token with two consonants in a
    row (ng counted one) breaks the CV claim; OCR joints and
    loans are expected and printed."""
    bad = 0
    for t in tokens:
        s = t.replace("ng", "G").replace("'", "")
        if re.search(r"[^aeiou]{2}", s):
            bad += 1
    return bad

def main():
    out = {}
    for name in WITNESSES:
        data = open(os.path.join(CORPUS, name), "rb").read()
        text = data.decode("utf-8", "ignore")
        out[name] = {
            "bytes": len(data), "words": len(text.split()),
            "sha256": hashlib.sha256(data).hexdigest(),
            "keywords": {k: len(re.findall(r"(?i)\b" + re.escape(k) + r"\b", text))
                         for k in KEYWORDS}}
        print(name, out[name]["words"], "words",
              {k: v for k, v in out[name]["keywords"].items() if v})
    toks, keep, foreign = samoan_stream()
    letters = collections.Counter("".join(keep))
    out["samoan_bible_census"] = {
        "tokens_all": len(toks), "tokens_kept": len(keep),
        "letters_kept": sum(len(t) for t in keep),
        "letter_census": dict(letters.most_common()),
        "vowels": {v: letters[v] for v in "aeiou"},
        "break_marks": letters["'"],
        "foreign_letter_tokens": len(foreign),
        "cluster_tokens": clusters(keep),
        "top_words": collections.Counter(keep).most_common(15)}
    print("SAMOAN", out["samoan_bible_census"])
    paras, sel, ttoks, tkeep = tongan_stream()
    tletters = collections.Counter("".join(tkeep))
    out["tongan_gifford_census"] = {
        "paragraphs_all": len(paras), "paragraphs_tongan": len(sel),
        "tokens_all": len(ttoks), "tokens_kept": len(tkeep),
        "letters_kept": sum(len(t) for t in tkeep),
        "letter_census": dict(tletters.most_common()),
        "vowels": {v: tletters[v] for v in "aeiou"},
        "ng_digraphs": sum(t.count("ng") for t in tkeep),
        "fakaua_marks": tletters["'"],
        "cluster_tokens": clusters(tkeep),
        "top_words": collections.Counter(tkeep).most_common(15)}
    print("TONGAN", out["tongan_gifford_census"])
    json.dump(out, open(os.path.join(HERE, "courts_results.json"), "w"),
              indent=1, ensure_ascii=False)
    print("seated courts_results.json")

if __name__ == "__main__":
    main()
# 93 -- Live, Love, and let Love, Live.
