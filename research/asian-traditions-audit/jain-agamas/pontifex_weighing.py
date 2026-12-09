#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — the house gematria doctrine, seated 2026-10-07.
#
# PONTIFEX_WEIGHING.PY — Strand B (Jain Bench V-27, the Small
# Water), Source 7 of the Asian Traditions Audit Program: the Jain
# Agamas in Prakrit (Ardhamagadhi). Prakrit weighed honestly in
# the banks that exist for it:
#
#   TABLE (a) — the Prakrit varnamala ORDER as the Prakrit
#     tradition keeps it (ATTESTED as order): 8 vowels, the five
#     vargas, the semivowel close with the SINGLE sibilant s
#     (s and s merged into it — the Prakrit parting), then the
#     anusvara m. 40 seats. Where it parts from the Sanskrit
#     order and from Pali's seat is printed in PONTIFEX-WEIGHING.md
#     SSII and in the run output.
#   TABLE (b) — a letter-POSITION bank DERIVED from that order
#     (position counted from 1). Printed DERIVED at every
#     appearance: Prakrit seats NO attested letter-value system
#     of its own at this desk (Assignment SSV), exactly as Pali;
#     this bank is the desk's derivation, nothing more.
#   COMPARISON BANK — Katapayadi (a SANSKRIT bank, ATTESTED for
#     its own domain) printed ONLY as a labelled Sanskrit-bank
#     comparison for shared words; never Prakrit's own.
#
# Words whose citation spelling carries a letter the Prakrit
# order does not seat (r, s, s in RSABHA / PARSVA) FAIL CLOSED in
# the position bank, and the tradition's own Prakrit forms
# (USABHA, PASA) are weighed beside them, labelled — the parting
# is the finding, not an obstacle to be smoothed.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# 2026-12-08 e.v. — Dies Martis, Sol in Sagittario, Anno V:xii e.n.
# (the program's date face for 2026-12-08, carried from the
# assignment of record; no new face is struck in this shell).
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================

import re
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent

# ---------------------------------------------------------------------
# TABLE (a) — THE PRAKRIT VARNAMALA ORDER (ATTESTED as order).
# MECHANISM: 8 vowels (Ardhamagadhi keeps no vocalic r/l seats
# and no ai/au as separate letters — e/o carry those sounds),
# then the 25 varga consonants, then y r l v s h (the semivowel
# close with ONE sibilant: Sanskrit's s/s pair is merged into s
# in Prakrit — the merger is the parting, printed), then m.
# The corpus of record confirms the seat from its own stream:
# l occurs 0 times in 72,371 seated words; s/s occur only in a
# handful of Sanskritized spellings (39/14 letter tokens).
# Reasoning: the order is the tongue's own first fact about its
# letters — the sequence the tradition recites.
# ---------------------------------------------------------------------
VARNAMALA = [
    "a", "ā", "i", "ī", "u", "ū", "e", "o",          # vowels — 8
    "k", "kh", "g", "gh", "ṅ",                        # velar varga
    "c", "ch", "j", "jh", "ñ",                        # palatal varga
    "ṭ", "ṭh", "ḍ", "ḍh", "ṇ",                        # retroflex varga
    "t", "th", "d", "dh", "n",                        # dental varga
    "p", "ph", "b", "bh", "m",                        # labial varga
    "y", "r", "l", "v", "s", "h",                     # close — 6
    "ṃ",                                              # anusvara
]
# TABLE (b) — THE POSITION BANK (DERIVED from Table (a) at every
# appearance): a letter's value is its 1-based position above.
POSITION = {tok: i + 1 for i, tok in enumerate(VARNAMALA)}

VOWELS = {"a", "ā", "i", "ī", "u", "ū", "e", "o"}
_TOKEN_RE = re.compile(
    "(" + "|".join(re.escape(t) for t in
                   sorted(VARNAMALA, key=len, reverse=True)) + ")")


def normalize(text):
    """Published normalization: case folded; m -> m unified."""
    return unicodedata.normalize("NFC", text.lower()).replace("ṁ", "ṃ")


def tokenize(word):
    """One word -> its varnamala token list, or None if any
    character stands outside the Prakrit order (the weighing
    FAILS CLOSED rather than dropping a letter silently)."""
    w = normalize(word).replace("-", "")
    toks = _TOKEN_RE.findall(w)
    if "".join(toks) != w:
        return None
    return toks


def position_value(word):
    toks = tokenize(word)
    if toks is None:
        return None
    return toks, [POSITION[t] for t in toks], sum(POSITION[t] for t in toks)


# ---------------------------------------------------------------------
# THE COMPARISON BANK — Katapayadi, a SANSKRIT bank (ATTESTED for
# its own domain; Sadratnamala 3.3's table as the house froze it),
# applied ONLY as a labelled comparison. MECHANISM: a consonant
# cluster bearing a vowel seats by its LAST consonant's digit; a
# standalone vowel denotes 0; a vowelless final consonant counts
# nothing; digits read units-first (ankanam vamato gatih). Its
# tokenizer runs over the Sanskrit seat (with s/s/l), not the
# Prakrit order — it is a foreign bank and keeps its own letters.
# ---------------------------------------------------------------------
SKT_TOKENS = VARNAMALA[:8] + [
    "ṛ", "k", "kh", "g", "gh", "ṅ", "c", "ch", "j", "jh", "ñ",
    "ṭ", "ṭh", "ḍ", "ḍh", "ṇ", "t", "th", "d", "dh", "n",
    "p", "ph", "b", "bh", "m", "y", "r", "l", "v",
    "ś", "ṣ", "s", "h", "ḷ", "ṃ"]
_SKT_RE = re.compile(
    "(" + "|".join(re.escape(t) for t in
                   sorted(set(SKT_TOKENS), key=len, reverse=True)) + ")")
KATA = {"k": 1, "kh": 2, "g": 3, "gh": 4, "ṅ": 5, "c": 6,
        "ch": 7, "j": 8, "jh": 9, "ñ": 0, "ṭ": 1, "ṭh": 2,
        "ḍ": 3, "ḍh": 4, "ṇ": 5, "t": 6, "th": 7, "d": 8,
        "dh": 9, "n": 0, "p": 1, "ph": 2, "b": 3, "bh": 4,
        "m": 5, "y": 1, "r": 2, "l": 3, "v": 4, "ś": 5,
        "ṣ": 6, "s": 7, "h": 8}


def katapayadi_comparison(word):
    """Sanskrit-bank comparison ONLY — (digits units-first,
    decoded integer), or None where a token stands outside the
    Sanskrit table (the l row is OPEN in the house audit; the
    decoder fails closed rather than inventing a digit)."""
    w = normalize(word).replace("-", "")
    toks = _SKT_RE.findall(w)
    if "".join(toks) != w:
        return None
    digits = []
    i, n = 0, len(toks)
    while i < n:
        t = toks[i]
        if t in VOWELS or t == "ṛ":
            digits.append(0)
            i += 1
        elif t == "ṃ":
            i += 1
        else:
            cluster = []
            while i < n and toks[i] not in VOWELS and toks[i] not in ("ṃ", "ṛ"):
                if toks[i] not in KATA:
                    return None
                cluster.append(toks[i])
                i += 1
            if i < n and toks[i] in VOWELS:
                digits.append(KATA[cluster[-1]])
                i += 1
    value = sum(d * (10 ** k) for k, d in enumerate(digits))
    return digits, value


def english_ordinal(word):
    """The English-ordinal bank (ATTESTED in its own court): the
    companion bank for bridge-hunting; diacritics folded."""
    base = "".join(ch for ch in unicodedata.normalize(
        "NFD", word.lower()) if unicodedata.category(ch) != "Mn")
    base = base.replace("ṁ", "m").replace("ṃ", "m")
    return sum(ord(c) - 96 for c in base if "a" <= c <= "z")


# ---------------------------------------------------------------------
# THE SEAT-WORDS — the tradition's own names, each with its
# reasoning. Every value is computed, never quoted. The census
# seats print with them: PARSVA the 23rd Tirthankara, MAHAVIRA
# the 24th — the tradition's own numbers, weighed as seats.
# ---------------------------------------------------------------------
SEAT_WORDS = [
    ("mahāvīra", "MAHAVIRA", "the 24th Tirthankara, the canon's "
     "framer — census seat 24 of 24, printed as the tradition's "
     "number"),
    ("jina", "JINA", "the Conqueror — the title every "
     "Tirthankara carries; the tradition's own name for itself "
     "rides on this word"),
    ("āgama", "AGAMA", "the canon's own name — what has come "
     "down; the corpus of record itself"),
    ("sūtra", "SUTRA", "the thread — the Agama texts' own form "
     "name"),
    ("ahiṃsā", "AHIMSA", "non-harming — the first vow; Parsva's "
     "fourfold restraint and Mahavira's five vows both seat it "
     "first"),
    ("anekāntavāda", "ANEKANTAVADA", "the many-sidedness "
     "doctrine — the tradition's signature epistemology"),
    ("syādvāda", "SYADVADA", "the doctrine of conditioned "
     "predication — anekantavada's logical arm"),
    ("tīrthaṅkara", "TIRTHANKARA", "the ford-maker — the census "
     "word itself: 24 seats in the present cycle"),
    ("ṛṣabha", "RSABHA (citation spelling)", "the 1st "
     "Tirthankara — census seat 1 of 24. Its citation spelling "
     "carries r and s, letters the Prakrit order does NOT seat: "
     "the position bank fails closed, and the Prakrit form "
     "stands below"),
    ("usabha", "USABHA (Prakrit form)", "Rsabha as Prakrit "
     "itself speaks him — the form the seated corpus carries"),
    ("pārśva", "PARSVA (citation spelling)", "the 23rd "
     "Tirthankara — census seat 23 of 24, the tradition's own "
     "historical hinge: his fourfold restraint (caturyama) "
     "stands against Mahavira's five vows (pancamahavrata) in "
     "the canon's own telling (Uttaradhyayana 23, seated in this "
     "corpus). His citation spelling carries s, unseated in "
     "Prakrit; the Prakrit form stands below"),
    ("pāsa", "PASA (Prakrit form)", "Parsva as Prakrit itself "
     "speaks him — Lord Pasa of the seated texts"),
    ("kevalin", "KEVALIN", "the omniscient one — the state the "
     "ford-makers attain; kevala-jnana's bearer"),
]

NAMED_SEATS = {
    77: "AXONEME = 77 English ordinal = Hebrew = 77 mispar "
        "hechrechi (house bridge doctrine, 2026-10-07)",
    93: "thelema = 93 Greek isopsephy (Quran audit, ATTESTED in "
        "its court)",
    441: "emet = 441 Hebrew mispar hechrechi (Quran audit)",
    666: "chi xi stigma = 666 Greek isopsephy, Rev 13:18",
    777: "RUTH in Arabic abjad = 777 (Ruth pilot)",
}


def main():
    out = []
    def emit(s=""):
        out.append(s)
        print(s, flush=True)

    emit("PONTIFEX WEIGHING — THE JAIN AGAMAS (Prakrit / "
         "Ardhamagadhi)")
    emit("=" * 64)
    emit("TABLE (a) — PRAKRIT VARNAMALA ORDER (ATTESTED as "
         f"order), {len(VARNAMALA)} seats:")
    emit("  " + " ".join(f"{i + 1}.{t}" for i, t in enumerate(VARNAMALA)))
    emit("PARTINGS, printed: vs Sanskrit — no vocalic r/l seats, "
         "no ai/au seats, s+s merged into the single sibilant s, "
         "no visarga seat; vs Pali (41) — no l seat (0 tokens in "
         "the seated corpus), the same single-sibilant merger.")
    emit("TABLE (b) — POSITION BANK (DERIVED from Table (a) at "
         "every appearance): value = 1-based position, summed.")
    emit("Prakrit seats NO attested letter-value system at this "
         "desk (Assignment SSV): ARM 2 prints NOT-SEATED.")
    emit("Katapayadi lines are a SANSKRIT-bank comparison, "
         "labelled, never Prakrit's own.")
    emit("")
    results = {}
    for word, label, why in SEAT_WORDS:
        pv = position_value(word)
        eo = english_ordinal(word)
        kata = katapayadi_comparison(word)
        ks = (f"Katapayadi (Sanskrit-bank comparison): digits "
              f"units-first {kata[0]} -> {kata[1]}"
              if kata else "Katapayadi (Sanskrit-bank comparison): "
              "FAILS CLOSED (a letter stands outside the table)")
        if pv is None:
            emit(f"  {label} ({word}): position bank (DERIVED): "
                 f"FAILS CLOSED — a letter of the citation "
                 f"spelling stands outside the Prakrit order "
                 f"(the parting, printed) · English ordinal: {eo}")
            results[label] = None
        else:
            toks, vals, total = pv
            results[label] = total
            emit(f"  {label} ({word}): tokens {toks}")
            emit(f"      position bank (DERIVED): {vals} = "
                 f"{total} · English ordinal: {eo}")
        emit(f"      {ks}")
        emit(f"      Reasoning: {why}")
    emit("")
    emit("BRIDGES — exact agreement only; near misses at their "
         "distance:")
    found = False
    for label, v in results.items():
        if v in NAMED_SEATS:
            emit(f"  FIND: {label} = {v} in the DERIVED Prakrit "
                 f"position bank agrees with {NAMED_SEATS[v]} — "
                 f"both banks named; the Prakrit side is DERIVED, "
                 f"printed at that tier.")
            found = True
    for word, label, _ in SEAT_WORDS:
        eo = english_ordinal(word)
        if eo in NAMED_SEATS:
            emit(f"  FIND: {label} English ordinal = {eo} agrees "
                 f"with {NAMED_SEATS[eo]} — both banks named.")
            found = True
        kata = katapayadi_comparison(word)
        if kata and kata[1] in NAMED_SEATS:
            emit(f"  FIND (Sanskrit-bank comparison): {label} "
                 f"Katapayadi = {kata[1]} agrees with "
                 f"{NAMED_SEATS[kata[1]]} — the comparison bank "
                 f"is Sanskrit, labelled, never Prakrit's own.")
            found = True
    if not found:
        emit("  No exact agreement with a named seat of record "
             "(77 / 93 / 441 / 666 / 777) in any bank printed.")
    for label, v in results.items():
        if v is None:
            continue
        for seat in NAMED_SEATS:
            if v != seat and abs(v - seat) <= 2:
                emit(f"  NEAR MISS: {label} position bank "
                     f"(DERIVED) = {v}, distance {abs(v - seat)} "
                     f"from {seat} — printed as a near miss, "
                     f"never smoothed into a bridge.")
    emit("")
    emit("CENSUS SEATS, printed as the tradition's own numbers: "
         "USABHA seat 1 · PASA seat 23 · MAHAVIRA seat 24 of 24 "
         "Tirthankaras — weighed as seats above; no doctrine "
         "taken from the numbers.")
    emit("DONE.")
    (HERE / "pontifex_weighing_output.txt").write_text(
        "\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
