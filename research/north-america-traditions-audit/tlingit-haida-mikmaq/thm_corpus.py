#!/usr/bin/env python3
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is the bridge."
# THM_CORPUS.PY — North America Source 8. MECHANISM: phoneme-inventory
# courts counted from the published tables (Tlingit core vs marginal,
# Haida Lachler letter chairs, Mi'kmaq Francis-Smith chairs), lemma
# wordlist chair censuses, UDHR Mi'kmaq prose counts, Le Clercq PD
# text counts. DOCTRINE: a count is a seat with reasoning — 47 means
# 42 core + 5 marginal, printed, never rounded into a headline.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
import json, re, unicodedata
from collections import Counter
from pathlib import Path
HERE = Path(__file__).resolve().parent
CORPUS = HERE / "data/corpus"

# --- Tlingit inventory court (published table, popular orthography) ---
# Reasoning: rows are the table's own manner rows; marginal chairs in
# parentheses in the table (.w hw m ll y-velar) counted apart.
TL_CORE = {
 "unaspirated": ["d","dz","dl","j","g","gw","g̱","g̱w","."],
 "aspirated":   ["t","ts","tl","ch","k","kw","ḵ","ḵw"],
 "ejective_stop_affricate": ["t'","ts'","tl'","ch'","k'","k'w","ḵ'","ḵ'w"],
 "fricative":   ["s","l","sh","x","xw","x̱","x̱w","h"],
 "ejective_fricative": ["s'","l'","x'","x'w","x̱'","x̱'w"],
 "sonorant":    ["n","y","w"],
}
TL_MARGINAL = [".w", "hw", "m", "ll", "ÿ"]  # loan/obsolete/idiolectal
TL_VOWELS = ["a", "e", "i", "u"]  # x short/long = 8; tone by dialect

# --- Haida inventory court (Lachler 2010 Northern letter chairs) ---
# Reasoning: the dictionary's own letter list is the attested chair
# order for Alaskan (Northern) Haida; long vowels aa/ee/ii/uu are
# length chairs beside their short vowels, counted as listed.
HA_LETTERS = ("a aa b ch d dl e ee g ç ð h hl i ii j k k' ñ ñ' l 'l "
              "m n ng p' s t t' tl tl' ts' u uu w x ý þ y '").split()
HA_VOWEL_CHAIRS = ["a", "aa", "e", "ee", "i", "ii", "u", "uu"]
HA_CONS_CHAIRS = [c for c in HA_LETTERS if c not in HA_VOWEL_CHAIRS]

# --- Mi'kmaq inventory court (Francis-Smith / Listuguj) ---
# Reasoning: 5 full vowels + schwa; 11 consonant letters + kw/qw
# labialized phonemes = 13 consonant phonemes; apostrophe is the
# length/schwa chair in the seated texts, counted as a chair.
MK_ORDER = ["a","e","i","ɨ","j","k","l","m","n","o","p","q","s","t",
            "u","w","y","'"]
MK_VOWELS = ["a", "e", "i", "o", "u", "ɨ"]
MK_CONS_PHONEMES = ["p","t","k","kw","j","s","q","qw","m","n","l","y","w"]

# Agrippa Latin bank (ATTESTED Latin; on these tongues DERIVED).
AGRIPPA = {c: v for c, v in zip(
    "abcdefghiklmnopqrstuxyz",
    [1,2,3,4,5,6,7,8,9,10,20,30,40,50,60,70,80,90,100,200,300,400,500])}
AGRIPPA.update({"j": 9, "v": 200, "w": None, "ɨ": None, "'": None})

def fold(s):
    s = unicodedata.normalize("NFC", s).lower()
    for k in "ʼ’‘`´ꞌ": s = s.replace(k, "'")
    return s

def mikmaq_letters(text):
    """Chair tokenizer for the UDHR witness (k-orthography)."""
    t = fold(text); out, foreign = [], Counter()
    for ch in t:
        if ch in MK_ORDER: out.append(ch)
        elif ch.isalpha(): foreign[ch] += 1
    return out, foreign

def load(name):
    return (CORPUS / name).read_text(encoding="utf-8", errors="ignore")

def udhr_units():
    """Split UDHR witness into article units (prose court)."""
    body = load("mikmaq-udhr.txt")
    parts = re.split(r"\n(?=(?:Article|Preamble)\b)", body)
    units = []
    for p in parts:
        head = p.strip().splitlines()[0][:40] if p.strip() else "?"
        letters, _ = mikmaq_letters(p)
        if len(letters) >= 150:
            units.append((head, p))
    return units

if __name__ == "__main__":
    tl_core = sum(len(v) for v in TL_CORE.values())
    print("TLINGIT core", tl_core, {k: len(v) for k, v in TL_CORE.items()})
    print("TLINGIT marginal", len(TL_MARGINAL), TL_MARGINAL,
          "core+marginal", tl_core + len(TL_MARGINAL))
    print("TLINGIT ejectives",
          len(TL_CORE["ejective_stop_affricate"])
          + len(TL_CORE["ejective_fricative"]),
          "= 8 stop/affricate + 6 fricative; missing sh' only")
    print("TLINGIT vowels", len(TL_VOWELS), "x2 length =",
          len(TL_VOWELS) * 2)
    print("HAIDA letters", len(HA_LETTERS), "vowel chairs",
          len(HA_VOWEL_CHAIRS), "consonant chairs", len(HA_CONS_CHAIRS),
          HA_CONS_CHAIRS)
    print("HAIDA ejective chairs",
          [c for c in HA_CONS_CHAIRS if c.endswith("'") and c != "'"])
    print("MIKMAQ order chairs", len(MK_ORDER), "vowels", len(MK_VOWELS),
          "consonant phonemes", len(MK_CONS_PHONEMES))
    man = json.loads(load("manifest.json")); print("manifest", man)
    for name in ["tlingit", "haida", "mikmaq"]:
        words = load(f"{name}-lemmas.txt").splitlines()
        letters = Counter(c for w in words for c in fold(w) if c.isalpha()
                          or c == "'")
        print(name, "lemmas", len(words), "letters", sum(letters.values()),
              "distinct", len(letters), letters.most_common(12))
        ej = sum(1 for w in words if "'" in w)
        print(" ", name, "lemmas bearing apostrophe/ejective mark", ej,
              round(100 * ej / max(1, len(words)), 1), "%")
    units = udhr_units()
    alltxt = "\n".join(t for _, t in units)
    letters, foreign = mikmaq_letters(alltxt)
    c = Counter(letters)
    print("UDHR units", len(units), "native letters", len(letters),
          {k: c.get(k, 0) for k in MK_ORDER})
    v = sum(c[x] for x in MK_VOWELS)
    print("UDHR vowels", v, round(100 * v / len(letters), 2), "%",
          "foreign", foreign.most_common(8), sum(foreign.values()))
    ws = re.findall(r"[A-Za-zɨ']+", fold(alltxt))
    print("UDHR words", len(ws), "apostrophe chairs", c["'"],
          "g-letters (Listuguj seat)", foreign.get("g", 0),
          "k-letters", c["k"])
    lc = load("leclercq-1691-ganong1910.txt").lower()
    for term in ["hieroglyph", "character", "birch", "bark", "charcoal",
                 "prayer", "micmac", "gaspesian", "children", "memory"]:
        print("LECLERCQ", term, lc.count(term))
    print("LECLERCQ chars", len(lc), "words", len(lc.split()))
# 93 — Live, Love, and let Love, Live.
