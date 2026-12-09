#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — the house gematria doctrine, seated 2026-10-07.
#
# PONTIFEX_WEIGHING.PY — Strand B (Pali Bench V-08), Source 2 of
# the Asian Traditions Audit Program: the Pali Canon / Tipitaka.
# Pali weighed honestly in the banks that exist for it:
#
#   TABLE (a) — the Pali varnamala ORDER (ATTESTED as order): the
#     tradition's own recitation order of its 41 letters.
#   TABLE (b) — a letter-POSITION bank DERIVED from that order
#     (position counted from 1). Printed DERIVED at every
#     appearance: Pali seats NO attested letter-value system at
#     this desk (Assignment SSV), and this bank is the desk's
#     derivation from the attested order, nothing more.
#   COMPARISON BANK — Katapayadi (a SANSKRIT bank, ATTESTED for
#     its own domain) printed ONLY as a labelled Sanskrit-bank
#     comparison for shared words; it is never Pali's own bank,
#     and no Pali value is claimed from it.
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
# TABLE (a) — THE PALI VARNAMALA ORDER (ATTESTED as order).
# MECHANISM: 8 vowels (Pali keeps no r/l vocalics of the Sanskrit
# seat, no diphthong pair ai/au as separate letters), then the 32
# consonants in their five vargas with the semivowel / sibilant
# close and l (the retroflex lateral the roman stream carries in
# words like salayatana / veluvane — 7,740 corpus tokens carry it,
# counted by the battery), then the niggahita m seated last, as
# the Pali seats print it (it rides a vowel and belongs to no
# varga; some seats print it after the vowels — the parting is
# printed here, and the position bank below follows THIS seat).
# Reasoning: the order is the tongue's own first fact about its
# letters — the sequence a child of the tongue recites.
# ---------------------------------------------------------------------
VARNAMALA = [
    "a", "ā", "i", "ī", "u", "ū", "e", "o",          # vowels — 8
    "k", "kh", "g", "gh", "ṅ",                        # velar varga
    "c", "ch", "j", "jh", "ñ",                        # palatal varga
    "ṭ", "ṭh", "ḍ", "ḍh", "ṇ",                        # retroflex varga
    "t", "th", "d", "dh", "n",                        # dental varga
    "p", "ph", "b", "bh", "m",                        # labial varga
    "y", "r", "l", "v", "s", "h", "ḷ",                # close — 7
    "ṃ",                                              # niggahita
]
# TABLE (b) — THE POSITION BANK (DERIVED from Table (a) at every
# appearance): a letter's value is its 1-based position above.
POSITION = {tok: i + 1 for i, tok in enumerate(VARNAMALA)}

VOWELS = {"a", "ā", "i", "ī", "u", "ū", "e", "o"}
_TOKEN_RE = re.compile(
    "(" + "|".join(re.escape(t) for t in
                   sorted(VARNAMALA, key=len, reverse=True)) + ")")


def normalize(text):
    """Published normalization: case folded; m -> m (the bilara
    stream's niggahita glyph unified with the seat's)."""
    return unicodedata.normalize("NFC", text.lower()).replace("ṁ", "ṃ")


def tokenize(word):
    """One roman Pali word -> its varnamala token list (digraph
    aspirates are single letters of the order; longest match
    first). Hyphens are dropped BEFORE tokenizing — the printed
    handling for PATICCA-SAMUPPADA: the hyphen is an editorial
    separator of a compound, not a letter; the compound is
    weighed as the continuous letter-stream it names, and its
    two members are also weighed separately in the table."""
    return _TOKEN_RE.findall(normalize(word).replace("-", ""))


def position_value(word):
    """The DERIVED position bank: sum of 1-based varnamala
    positions, letter by letter. DERIVED at every appearance."""
    toks = tokenize(word)
    return toks, [POSITION[t] for t in toks], sum(POSITION[t] for t in toks)


# ---------------------------------------------------------------------
# THE COMPARISON BANK — Katapayadi, a SANSKRIT bank (ATTESTED for
# its own domain; Sadratnamala 3.3's table, as the house module
# froze it), applied here ONLY as a labelled comparison.
# MECHANISM (the Sanskrit system's own rules): a consonant cluster
# bearing a vowel seats by its LAST consonant's digit; a
# standalone vowel denotes 0; a vowelless (final) consonant counts
# nothing; digits read units-first (ankānām vāmato gatih).
# ---------------------------------------------------------------------
KATA = {"k": 1, "kh": 2, "g": 3, "gh": 4, "ṅ": 5, "c": 6,
        "ch": 7, "j": 8, "jh": 9, "ñ": 0, "ṭ": 1, "ṭh": 2,
        "ḍ": 3, "ḍh": 4, "ṇ": 5, "t": 6, "th": 7, "d": 8,
        "dh": 9, "n": 0, "p": 1, "ph": 2, "b": 3, "bh": 4,
        "m": 5, "y": 1, "r": 2, "l": 3, "v": 4, "ś": 5,
        "ṣ": 6, "s": 7, "h": 8}


def katapayadi_comparison(word):
    """Sanskrit-bank comparison ONLY — returns (digits units-first,
    decoded integer), or None where a token stands outside the
    Sanskrit table (the l row is OPEN in the house audit; the
    decoder fails closed rather than inventing a digit)."""
    toks = tokenize(word)
    digits = []
    i, n = 0, len(toks)
    while i < n:
        t = toks[i]
        if t in VOWELS:
            digits.append(0)
            i += 1
        elif t == "ṃ":
            i += 1
        else:
            cluster = []
            while i < n and toks[i] not in VOWELS and toks[i] != "ṃ":
                if toks[i] not in KATA:
                    return None
                cluster.append(toks[i])
                i += 1
            if i < n and toks[i] in VOWELS:
                digits.append(KATA[cluster[-1]])
                i += 1
            # else vowelless — counts nothing, by the system's rule
    value = sum(d * (10 ** k) for k, d in enumerate(digits))
    return digits, value


def english_ordinal(word):
    """The English-ordinal bank (ATTESTED in its own court): the
    companion bank for bridge-hunting; diacritics folded to their
    base letters, as that bank's own rule prints."""
    base = "".join(ch for ch in unicodedata.normalize(
        "NFD", word.lower()) if unicodedata.category(ch) != "Mn")
    base = base.replace("ṁ", "m").replace("ṃ", "m")
    return sum(ord(c) - 96 for c in base if "a" <= c <= "z")


# ---------------------------------------------------------------------
# THE SEAT-WORDS — the tradition's own names for its seats, each
# with its reasoning. Every value is computed, never quoted.
# ---------------------------------------------------------------------
SEAT_WORDS = [
    ("buddha", "BUDDHA", "the Awakened One — the canon's centre"),
    ("dhamma", "DHAMMA", "the teaching; second refuge"),
    ("saṅgha", "SANGHA", "the community; third refuge — printed in "
     "the Pali spelling sangha (niggahita before gh)"),
    ("nibbāna", "NIBBANA", "the goal; the Sanskrit cognate "
     "NIRVANA is weighed beside it as a labelled comparison only"),
    ("tipiṭaka", "TIPITAKA", "the canon's own name — 'three "
     "baskets' — the corpus of record itself"),
    ("sutta", "SUTTA", "the discourse basket's unit; the seated "
     "corpus is the Sutta Pitaka entire"),
    ("vinaya", "VINAYA", "the discipline basket — met in the "
     "bilara tree, NOT seated as corpus (Queued Seats)"),
    ("abhidhamma", "ABHIDHAMMA", "the higher-teaching basket — "
     "met, NOT seated as corpus (Queued Seats)"),
    ("arahant", "ARAHANT", "the worthy one, in the Pali form; "
     "the stem ARHAT is weighed beside it, labelled"),
    ("arhat", "ARHAT", "the stem form, printed beside ARAHANT, "
     "not merged with it"),
    ("kamma", "KAMMA", "action — Pali form of the word the "
     "Sanskrit seat spells karma"),
    ("saṃsāra", "SAMSARA", "the wandering-on; printed in the Pali "
     "stream's own glyph seat (samsara with niggahita)"),
    ("anattā", "ANATTA", "not-self — the doctrine's signature "
     "teaching"),
    ("paṭicca-samuppāda", "PATICCA-SAMUPPADA", "dependent "
     "origination; hyphen handling printed at tokenize(): the "
     "hyphen is dropped, the compound weighed continuous, and "
     "its members weighed separately below"),
    ("paṭicca", "PATICCA (member 1)", "first member of the "
     "compound, weighed on its own for the hyphen accounting"),
    ("samuppāda", "SAMUPPADA (member 2)", "second member of the "
     "compound, weighed on its own for the hyphen accounting"),
    ("nirvāṇa", "NIRVANA (Sanskrit spelling)", "the Sanskrit "
     "cognate of NIBBANA — a comparison seat, labelled; its "
     "position-bank line uses the PALI order over the shared "
     "letters and prints as comparison only"),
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

    emit("PONTIFEX WEIGHING — THE PALI CANON / TIPITAKA (Pali)")
    emit("=" * 64)
    emit("TABLE (a) — PALI VARNAMALA ORDER (ATTESTED as order), "
         f"{len(VARNAMALA)} seats:")
    emit("  " + " ".join(f"{i + 1}.{t}" for i, t in enumerate(VARNAMALA)))
    emit("TABLE (b) — POSITION BANK (DERIVED from Table (a) at "
         "every appearance): value = 1-based position, summed.")
    emit("Pali seats NO attested letter-value system at this desk "
         "(Assignment SSV): ARM 2 prints NOT-SEATED.")
    emit("Katapayadi lines are a SANSKRIT-bank comparison, "
         "labelled, never Pali's own.")
    emit("")
    results = {}
    for pali, label, why in SEAT_WORDS:
        toks, vals, total = position_value(pali)
        results[label] = total
        eo = english_ordinal(pali)
        kata = katapayadi_comparison(pali)
        ks = (f"Katapayadi (Sanskrit-bank comparison): digits "
              f"units-first {kata[0]} -> {kata[1]}"
              if kata else "Katapayadi (Sanskrit-bank comparison): "
              "FAILS CLOSED (a letter stands outside the table)")
        emit(f"  {label} ({pali}): tokens {toks}")
        emit(f"      position bank (DERIVED): {vals} = {total} · "
             f"English ordinal: {eo}")
        emit(f"      {ks}")
        emit(f"      Reasoning: {why}")
    emit("")
    emit("BRIDGES — exact agreement only; near misses at their "
         "distance:")
    found = False
    for label, v in results.items():
        if v in NAMED_SEATS:
            emit(f"  FIND: {label} = {v} in the DERIVED Pali "
                 f"position bank agrees with {NAMED_SEATS[v]} — "
                 f"both banks named; the Pali side is DERIVED, "
                 f"printed at that tier.")
            found = True
    # English-ordinal side bridges, computed on the fly:
    for pali, label, _ in SEAT_WORDS:
        eo = english_ordinal(pali)
        if eo in NAMED_SEATS:
            emit(f"  FIND: {label} English ordinal = {eo} agrees "
                 f"with {NAMED_SEATS[eo]} — both banks named.")
            found = True
        kata = katapayadi_comparison(pali)
        if kata and kata[1] in NAMED_SEATS:
            emit(f"  FIND (Sanskrit-bank comparison): {label} "
                 f"Katapayadi = {kata[1]} agrees with "
                 f"{NAMED_SEATS[kata[1]]} — the comparison bank is "
                 f"Sanskrit, labelled, never Pali's own.")
            found = True
    if not found:
        emit("  No exact agreement with a named seat of record "
             "(77 / 93 / 441 / 666 / 777) in any bank printed.")
    for label, v in results.items():
        for seat in NAMED_SEATS:
            if v != seat and abs(v - seat) <= 2:
                emit(f"  NEAR MISS: {label} position bank "
                     f"(DERIVED) = {v}, distance {abs(v - seat)} "
                     f"from {seat} — printed as a near miss, "
                     f"never smoothed into a bridge.")
    emit("")
    emit("DONE.")
    (HERE / "pontifex_weighing_output.txt").write_text(
        "\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
