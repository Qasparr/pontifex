#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — house gematria doctrine, 2026-10-07.
# GUARANI_CORPUS.PY — South America Source 3. Seats: gn.wikipedia
# witness (CC BY-SA, modern achegety); Anchieta 1595 via
# Platzmann 1874 (PD, Portuguese metalanguage + Old Tupi);
# Montoya 1639/1640 via Platzmann 1876 t.1 (PD, Spanish
# metalanguage + Classical Guarani). MECHANISM: achegety
# tokenizer, 33 chairs, digraphs one chair, nasal vowels own
# chairs, puso (') own chair; acute stress folded to base and
# counted apart; foreign letters counted apart, never cleaned
# into the tongue. DOCTRINE: y is a vowel chair [ɨ], seated
# among vowels — the GT-09 court.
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
# Achegety collating order of record (33): reasoning in TABVLA.
GT33 = ["a", "ã", "ch", "e", "ẽ", "g", "g̃", "h", "i", "ĩ", "j", "k",
        "l", "m", "mb", "n", "nd", "ng", "nt", "ñ", "o", "õ", "p",
        "r", "rr", "s", "t", "u", "ũ", "v", "y", "ỹ", "'"]
DIGRAPHS = ["ch", "mb", "nd", "ng", "nt", "rr"]
VOWELS = ["a", "ã", "e", "ẽ", "i", "ĩ", "o", "õ", "u", "ũ", "y", "ỹ"]
NASAL_VOWELS = ["ã", "ẽ", "ĩ", "õ", "ũ", "ỹ"]
ORAL_VOWELS = ["a", "e", "i", "o", "u", "y"]
ACUTE = {"á": "a", "é": "e", "í": "i", "ó": "o", "ú": "u", "ý": "y"}
PUSO_VARIANTS = {"’": "'", "ꞌ": "'", "ʼ": "'", "‘": "'"}
# Agrippa Latin bank (ATTESTED for Latin; on Guarani DERIVED).
# j=i=9, u=v=200 classical seats; y=400. Nasal vowels and ñ/g̃
# fold to base (tilde is nasality, not letter value — printed
# parting). Digraphs ligature-sum (Yoruba GB / Maori NG law).
# Puso (') has no Agrippa seat: VALUE drops it and counts it.
AGRIPPA_BASE = {"a": 1, "e": 5, "g": 7, "h": 8, "i": 9, "j": 9,
                "k": 10, "l": 20, "m": 30, "n": 40, "o": 50,
                "p": 60, "r": 80, "s": 90, "t": 100, "u": 200,
                "v": 200, "y": 400, "c": 3, "b": 2, "d": 4}
AGRIPPA = {}
for _c in GT33:
    if _c == "'":
        continue  # puso unseated in VALUE, by design and counted
    if _c in DIGRAPHS:
        AGRIPPA[_c] = sum(AGRIPPA_BASE[ch] for ch in _c)
    elif _c in NASAL_VOWELS:
        AGRIPPA[_c] = AGRIPPA_BASE[unicodedata.normalize("NFD", _c)[0]]
    elif _c == "ñ":
        AGRIPPA[_c] = AGRIPPA_BASE["n"]
    elif _c == "g̃":
        AGRIPPA[_c] = AGRIPPA_BASE["g"]
    else:
        AGRIPPA[_c] = AGRIPPA_BASE[_c]
ORDINAL = {c: i + 1 for i, c in enumerate(GT33)}


def fold(s):
    """NFC, lower, puso variants unified, acute stress folded.
    Nasal tildes are NEVER folded here: ã is its own chair."""
    s = unicodedata.normalize("NFC", s).lower()
    for k, v in PUSO_VARIANTS.items():
        s = s.replace(k, v)
    for k, v in ACUTE.items():
        s = s.replace(k, v)
    # g + combining tilde has no precomposed form; keep as g̃ pair
    return s


def tokenize_letters(text):
    """Return (achegety chairs, foreign Counter). Digraphs first."""
    t = fold(text); out = []; foreign = Counter(); i = 0
    while i < len(t):
        if t[i:i + 2] == "g̃" or t[i:i + 2] in DIGRAPHS:
            out.append(t[i:i + 2]); i += 2; continue
        c = t[i]
        if c in GT33:
            out.append(c)
        elif c.isalpha():
            foreign[c] += 1
        i += 1
    return out, foreign


def words(text):
    return re.findall(r"[^\W\d_]+(?:'[^\W\d_]+)*", fold(text), flags=re.UNICODE)


def load_witness():
    man = json.loads((CORPUS / "gn-witness" / "manifest.json").read_text())
    return [(m["title"], (CORPUS / "gn-witness" / m["file"]).read_text(errors="ignore"))
            for m in man]


def load_pd(name):
    return (CORPUS / name).read_text(errors="ignore")


def sha(s):
    return hashlib.sha256(s.encode()).hexdigest()[:12]


def census(name, txt):
    letters, foreign = tokenize_letters(txt); c = Counter(letters)
    acute = sum(txt.lower().count(k) for k in ACUTE)
    print(name, "chars", len(txt), "sha", sha(txt), "words", len(words(txt)),
          "native-letters", len(letters))
    print(" counts", {k: c.get(k, 0) for k in GT33})
    v = sum(c[x] for x in VOWELS); nv = sum(c[x] for x in NASAL_VOWELS)
    print(" vowels", v, round(100 * v / max(1, len(letters)), 2), "%",
          "nasal-vowels", nv, round(100 * nv / max(1, v), 2), "% of vowels",
          "y+ỹ", c.get("y", 0) + c.get("ỹ", 0))
    print(" acute-stress folded", acute,
          {k: txt.lower().count(k) for k in ACUTE})
    print(" foreign", foreign.most_common(15), "foreign-total", sum(foreign.values()))
    # word-shape census: vowel-final share, consonant-cluster words
    ws = words(txt)
    native = []
    for w in ws:
        ch, f = tokenize_letters(w)
        if ch and not f:
            native.append(ch)
    endv = sum(1 for ch in native if ch[-1] in VOWELS)
    clus = sum(1 for ch in native
               if any(a not in VOWELS and b not in VOWELS
                      for a, b in zip(ch, ch[1:])))
    print(name, "native-words", len(native), "end-vowel", endv,
          round(100 * endv / max(1, len(native)), 2), "%",
          "cluster-words", clus,
          round(100 * clus / max(1, len(native)), 2), "%")
    return letters, foreign


if __name__ == "__main__":
    units = load_witness(); alltxt = "\n".join(t for _, t in units)
    census("gn-witness", alltxt)
    for title, txt in units:
        print(" unit", title, len(txt), sha(txt))
    census("anchieta1595", load_pd("anchieta-1595-platzmann1874.txt"))
    census("montoya1639", load_pd("montoya-1639-40-platzmann1876-t1.txt"))
    # negation circumfix surface court: nd-/n- ... -i word shapes
    ws = words(alltxt)
    neg = [w for w in ws if re.match(r"^(nd|n)[aeiouyãẽĩõũỹ].*i$", w) and len(w) > 4]
    print("negation-shape candidates (nd/n-...-i):", len(neg), neg[:20])
    print("ñande", ws.count("ñande"), "ore", ws.count("ore"),
          "che", ws.count("che"), "nde", ws.count("nde"))

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
