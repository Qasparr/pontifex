#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — house gematria doctrine, 2026-10-07.
# MAPUDUNGUN_CORPUS.PY — South America Source 4. MECHANISM: two
# counted seats normalized onto one chair set (Unificado dress,
# 27 chairs, DERIVED order — no consensus order exists, MD-18).
# Seat 1 Lenz 1895-97: numbered Mapudungun lines only (Spanish
# gloss lines excluded by the numbering mechanism, printed).
# Lenz dress: v=/ɣ/ -> g; t' = retroflex -> tr; q = /ɻ/ -> r;
# ü, ñ, ch, ll as seated; ŋ OCR'd n (dungun prints dunu).
# Seat 2 Incubator Wp/arn witness (Raguileo dress): v=ü, c=ch,
# x=tr, j=ll, z=d, g=ng, b=ḻ, h=ṉ (one grapheme per phoneme is
# Raguileo's own law; the mapping is that law read backwards).
# Foreign letters counted apart, never silently cleaned.
# DOCTRINE: the orthography war is measured here, not described
# only: same chairs, two dresses, counts beside each.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================
import json
import re
import unicodedata
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
CORPUS = HERE / "data" / "corpus"

# 27 chairs, Unificado dress, DERIVED order (alphabetical with
# digraphs seated after their base letter; interdentals ḻ ṉ ṯ
# after l n t). Reasoning per chair in TABVLA.md.
CHAIRS = ["a", "ch", "d", "e", "f", "g", "i", "k", "l", "ḻ", "ll",
          "m", "n", "ṉ", "ñ", "ng", "o", "p", "r", "s", "t", "ṯ",
          "tr", "u", "ü", "w", "y"]
VOWELS = ["a", "e", "i", "o", "u", "ü"]
ORDINAL = {c: i + 1 for i, c in enumerate(CHAIRS)}
# Agrippa bank on Mapudungun letters, DERIVED (house bank as in
# Maori TABVLA: a1 e5 h8 i9 k10 m30 n40 o50 p60 r80 t100 u200).
# Digraphs sum (ligature law): ch=3+8, ll=20+20, ng=40+7, tr=100+80.
# Interdentals fold to base (diacritic variant, printed).
# ü UNSEATED: Agrippa seats five vowels; the sixth drops+counts.
# w UNSEATED (no Agrippa chair, as in Maori/Yoruba precedent).
# ñ = n seated (tilde variant of n, printed); y=300 extension.
AGRIPPA = {"a": 1, "ch": 11, "d": 4, "e": 5, "f": 6, "g": 7,
           "i": 9, "k": 10, "l": 20, "ḻ": 20, "ll": 40, "m": 30,
           "n": 40, "ṉ": 40, "ñ": 40, "ng": 47, "o": 50, "p": 60,
           "r": 80, "s": 90, "t": 100, "ṯ": 100, "tr": 180,
           "u": 200, "y": 300}  # ü, w unseated


def fold_accents(s):
    """Lowercase; strip accents except ü/ñ (phonemic chairs)."""
    s = s.lower().replace("ü", "\x01").replace("ñ", "\x02")
    s = "".join(c for c in unicodedata.normalize("NFD", s)
                if unicodedata.category(c) != "Mn")
    return s.replace("\x01", "ü").replace("\x02", "ñ")


def normalize(text, dress):
    """Map a seat's dress onto Unificado chairs (see header)."""
    s = fold_accents(text)
    if dress == "raguileo":
        # Order matters: protect nothing; Raguileo is 1:1 already.
        # placeholders first: c->ch must not feed h->ṉ (ch=0 bug
        # caught on first count, marked here, never vanished)
        s = (s.replace("c", "\x03").replace("x", "\x04")
              .replace("j", "\x05").replace("g", "\x06")
              .replace("v", "ü").replace("z", "d")
              .replace("b", "ḻ").replace("h", "ṉ")
              .replace("\x03", "ch").replace("\x04", "tr")
              .replace("\x05", "ll").replace("\x06", "ng"))
    elif dress == "lenz":
        s = (s.replace("t'", "tr").replace("t’", "tr")
              .replace("v", "g").replace("q", "r"))
    return s


DIGRAPHS = ["ch", "ll", "ng", "tr"]
SINGLES = [c for c in CHAIRS if len(c) == 1]


def tokenize(text, dress):
    """Greedy digraph-first tokenizer; returns (chairs, foreign)."""
    s = normalize(text, dress)
    out, foreign, i = [], Counter(), 0
    while i < len(s):
        two = s[i:i + 2]
        if two in DIGRAPHS:
            out.append(two); i += 2
        elif s[i] in SINGLES:
            out.append(s[i]); i += 1
        else:
            if s[i].isalpha():
                foreign[s[i]] += 1
            i += 1
    return out, foreign


def words_of(text, dress):
    """Word tokens in normalized dress (letters + ü/ñ/ḻ/ṉ/ṯ)."""
    s = normalize(text, dress)
    return re.findall(r"[a-züñḻṉṯ']+", s)


def load_lenz():
    """Numbered Mapudungun lines from Lenz XI-XII (PD).

    Mechanism: lines beginning with a number (the dialogue/phrase
    numbering) carry the Mapudungun; the following line is the
    Spanish gloss and is excluded. Boundary printed in CORPUS-SEAT:
    some numbered lines carry Spanish notes; OCR dress entire.
    """
    raw = (CORPUS / "estudiosaraucano12lenz.txt").read_text(
        encoding="utf-8", errors="replace")
    lines = []
    for line in raw.splitlines():
        m = re.match(r"^\s*\d+\s*[a-z]?\s*[.)]\s+(.*\S)\s*$", line)
        if m and len(m.group(1)) >= 3:
            lines.append(m.group(1))
    return lines


def load_witness():
    man = json.loads((CORPUS / "arn-witness" / "manifest.json")
                     .read_text(encoding="utf-8"))
    return [(m["title"].split("/", 2)[-1],
             (CORPUS / "arn-witness" / m["file"]).read_text(
                 encoding="utf-8")) for m in man]


def seat_counts(label, text, dress):
    chairs, foreign = tokenize(text, dress)
    c = Counter(chairs)
    total = sum(c.values())
    vow = sum(c[v] for v in VOWELS)
    ws = words_of(text, dress)
    # vowel-final words: last chair of word is a vowel
    vf = 0
    for w in ws:
        wc, _ = tokenize(w, "unificado")
        if wc and wc[-1] in VOWELS:
            vf += 1
    print(f"{label}: {total} native chairs, {len(ws)} words")
    print("  " + " ".join(f"{ch}{c.get(ch,0)}" for ch in CHAIRS))
    print(f"  vowels {vow} = {100*vow/total:.2f}%  "
          f"ü {c.get('ü',0)} = {100*c.get('ü',0)/total:.2f}%  "
          f"vowel-final words {vf}/{len(ws)} = "
          f"{100*vf/max(len(ws),1):.2f}%")
    print(f"  foreign apart: {dict(foreign.most_common())} "
          f"total {sum(foreign.values())}")
    return c, foreign, ws


if __name__ == "__main__":
    lenz_lines = load_lenz()
    lenz_text = "\n".join(lenz_lines)
    print(f"Lenz numbered lines: {len(lenz_lines)}, "
          f"{len(lenz_text)} chars")
    seat_counts("LENZ 1895-97 (numbered lines)", lenz_text, "lenz")
    wit = load_witness()
    wit_text = "\n".join(t for _, t in wit)
    print(f"Witness articles: {len(wit)}, {len(wit_text)} chars")
    seat_counts("WITNESS Wp/arn (Raguileo)", wit_text, "raguileo")
    # Febres/Augusta apparatus probes: sixth-vowel marking in OCR
    for name in ("artedelalenguage00febr.txt",
                 "gramticaaraucan00augugoog.txt"):
        t = (CORPUS / name).read_text(encoding="utf-8",
                                      errors="replace")
        print(f"{name}: {len(t)} chars, ü={t.lower().count('ü')} "
              f"ï={t.lower().count('ï')} ñ={t.lower().count('ñ')}")

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
