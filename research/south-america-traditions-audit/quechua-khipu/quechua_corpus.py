#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — house gematria doctrine, 2026-10-07.
# QUECHUA_CORPUS.PY — South America Source 1. MECHANISM: longest-
# match tokenizer over the 28 Southern Quechua chairs (a ch chh ch'
# h i k kh k' l ll m n ñ p ph p' q qh q' r s t th t' u w y);
# foreign letters (e o b c d f g j v x z ...) counted apart, never
# silently cleaned into the tongue. DOCTRINE: every count in the
# audit recomputes from this file; reasoning rides with each chair
# in TABVLA.md; tiers printed, gates carry proof.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================
import hashlib
import json
import re
import unicodedata
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
CORPUS = HERE / "data" / "corpus"

# The 28 chairs of record (Southern Quechua standard inventory).
# Reasoning per chair in TABVLA.md. Order seat = this list order.
Q28 = ["a", "ch", "chh", "ch'", "h", "i", "k", "kh", "k'", "l",
       "ll", "m", "n", "ñ", "p", "ph", "p'", "q", "qh", "q'", "r",
       "s", "t", "th", "t'", "u", "w", "y"]
VOWELS = ["a", "i", "u"]          # the three-vowel seat (QQ-01)
ASPIRATES = ["chh", "kh", "ph", "qh", "th"]
EJECTIVES = ["ch'", "k'", "p'", "q'", "t'"]
# Agrippa Latin bank (ATTESTED for Latin; on Quechua DERIVED).
# Ligature-sum law: ch = c+h = 20+8 = 28; ll = 20+20 = 40.
# Modifier law (DERIVED, printed): aspiration h adds its 8
# (kh = 18); ejective apostrophe and ñ tilde carry no Agrippa
# value, base chair stands (k' = 10, ñ = 40). w UNSEATED in
# Agrippa though native entire — dropped and counted, never silent.
AGRIPPA = {"a": 1, "ch": 28, "chh": 36, "ch'": 28, "h": 8, "i": 9,
           "k": 10, "kh": 18, "k'": 10, "l": 20, "ll": 40, "m": 30,
           "n": 40, "ñ": 40, "p": 60, "ph": 68, "p'": 60, "q": 70,
           "qh": 78, "q'": 70, "r": 80, "s": 90, "t": 100,
           "th": 108, "t'": 100, "u": 200, "y": 400}
ORDINAL = {c: i + 1 for i, c in enumerate(Q28)}
# Longest chairs first so chh/ch' win over ch, kh over k, etc.
CHAIRS_BY_LEN = sorted(Q28, key=len, reverse=True)
APOS = {"’": "'", "‘": "'", "`": "'", "´": "'"}


def fold(s):
    """Lowercase, NFC, apostrophe variants to one mark, accents on
    vowels folded to base (Spanish dress counted, not hidden: the
    foreign census runs on the folded text and e/o still show)."""
    s = unicodedata.normalize("NFC", s).lower()
    for k, v in APOS.items():
        s = s.replace(k, v)
    out = []
    for ch in s:
        if ch == "ñ":
            out.append(ch)
            continue
        base = "".join(c for c in unicodedata.normalize("NFD", ch)
                       if unicodedata.category(c) != "Mn")
        out.append(base if len(base) == 1 else ch)
    return "".join(out)


def tokenize_letters(text):
    """Return (chair list, foreign Counter). One chair, one note."""
    t = fold(text)
    out, foreign, i = [], Counter(), 0
    while i < len(t):
        hit = None
        for c in CHAIRS_BY_LEN:
            if t.startswith(c, i):
                hit = c
                break
        if hit:
            out.append(hit)
            i += len(hit)
            continue
        if t[i].isalpha():
            foreign[t[i]] += 1
        i += 1
    return out, foreign


def words(text):
    return re.findall(r"[A-Za-zÑñÁÉÍÓÚáéíóú'’]+", text)


def sha(s):
    return hashlib.sha256(s.encode()).hexdigest()[:12]


def load_pd(name):
    return (CORPUS / name).read_text(errors="ignore")


def load_witness():
    man = json.loads((CORPUS / "qu-witness" / "manifest.json")
                     .read_text())
    units = []
    for m in man:
        if m["file"]:
            txt = (CORPUS / "qu-witness" / m["file"]).read_text(
                errors="ignore")
            units.append((m["title"], txt))
    return units


def report(name, txt):
    letters, foreign = tokenize_letters(txt)
    c = Counter(letters)
    vow = sum(c[v] for v in VOWELS)
    print(name, "chars", len(txt), "sha", sha(txt),
          "words", len(words(txt)), "native-chairs", len(letters))
    print(" counts", {k: c.get(k, 0) for k in Q28})
    print(" vowels-aiu", vow,
          round(100 * vow / max(1, len(letters)), 2), "%",
          "e", foreign.get("e", 0), "o", foreign.get("o", 0))
    print(" aspirates", sum(c[x] for x in ASPIRATES),
          {x: c.get(x, 0) for x in ASPIRATES})
    print(" ejectives", sum(c[x] for x in EJECTIVES),
          {x: c.get(x, 0) for x in EJECTIVES})
    print(" foreign", foreign.most_common(15),
          "foreign-total", sum(foreign.values()))
    return letters, foreign


if __name__ == "__main__":
    report("santo-tomas-1560", load_pd("santo-tomas-1560-lexicon.txt"))
    report("holguin-1607", load_pd("holguin-1607-gramatica.txt"))
    report("garcilaso-1869en", load_pd("garcilaso-markham-1869.txt"))
    units = load_witness()
    alltxt = "\n".join(t for _, t in units)
    letters, foreign = report("qu-witness", alltxt)
    for title, txt in units:
        print(" unit", title, len(txt), sha(txt))
    # Agglutination proxy (QQ-05): word length in chairs, long-word
    # share, and named suffix censuses on folded witness words.
    ws = [fold(w).strip("'") for w in words(alltxt)]
    ws = [w for w in ws if w]
    chairlens = [len(tokenize_letters(w)[0]) for w in ws]
    print("witness words", len(ws),
          "mean-chairs-per-word",
          round(sum(chairlens) / max(1, len(chairlens)), 2),
          "words>=8chairs", sum(1 for n in chairlens if n >= 8),
          "words>=10chairs", sum(1 for n in chairlens if n >= 10),
          "max-chairs", max(chairlens))
    for suf in ["kuna", "manta", "paq", "wan", "pi", "ta", "qa",
                "mi", "si", "cha", "rqa", "sqa", "chka", "sha",
                "yki", "nchik", "yku", "man", "kama", "rayku"]:
        print(" suffix -" + suf, sum(1 for w in ws
                                     if w.endswith(suf)))
    # e/o court (QQ-36): words carrying e or o, sampled honestly.
    eo = [w for w in ws if "e" in w or "o" in w]
    print("words-with-e-or-o", len(eo), "of", len(ws),
          round(100 * len(eo) / max(1, len(ws)), 2), "%",
          Counter(eo).most_common(20))

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
