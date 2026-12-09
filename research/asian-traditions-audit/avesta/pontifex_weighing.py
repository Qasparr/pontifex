#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — the house gematria doctrine, seated 2026-10-07.
#
# PONTIFEX_WEIGHING.PY — Strand B (Avestan Bench V-10, Cardinal
# W), Source 8 of the Asian Traditions Audit Program: the Avesta
# in Avestan. Avestan weighed honestly in the banks that exist:
#
#   TABLE (a) — the Avestan alphabet ORDER (ATTESTED as order):
#     the alphabet the tradition invented late, for this text —
#     45 seats in the transliteration of record (the script itself
#     counts ~53 glyphs with its ligatures and variant seats;
#     the transliteration tokens are what the corpus of record
#     carries, and they are what is seated here, printed).
#   TABLE (b) — a letter-POSITION bank DERIVED from that order
#     (position counted from 1). Printed DERIVED at every
#     appearance: Avestan seats NO attested letter-value system
#     at this desk (Assignment SSV) — ARM 2 · VALUE is
#     NOT-SEATED for Avestan, and this bank is the desk's
#     derivation from the attested order, nothing more.
#
# The HAOMA seat prints, in PONTIFEX-WEIGHING.md, beside a
# labelled cross-reference to Source 1's SOMA: the linguistic
# identity (Avestan haoma = Sanskrit soma) is the wells'; no
# number crosses the bridge unless both banks independently
# seat it — where each falls is printed, and that is all.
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
# TABLE (a) — THE AVESTAN ALPHABET ORDER (ATTESTED as order).
# MECHANISM: 14 vowel seats, then the consonants in the order the
# grammatical tradition recites them: velars, palatals, dentals
# (with the syllable-boundary t seated apart as ṯ), labials, the
# nasal series, the glides, the liquids, the sibilants, h last.
# Reasoning: the order is the tongue's own first fact about its
# letters — a late, deliberate invention of the Sasanian-era
# tradition for writing this text (the Din Dabireh), seated here
# in the transliteration tokens of the corpus of record (Geldner
# via TITUS): ϑ is written θ, the creaky t (t̰) is seated as ṯ,
# the dot-below sibilant (ṣ̌) as ṣ̌, the labialized seats as
# xʷ / ŋʷ, the acute nasal as ŋ́, and Geldner's glide spellings
# ii / uu are read as the single letters y / w.
# ---------------------------------------------------------------------
ALPHABET = [
    "a", "ā", "ə", "ə̄", "e", "ē", "o", "ō", "å", "ą",
    "i", "ī", "u", "ū",                                # vowels — 14
    "k", "g", "γ", "x", "xʷ",                          # velars
    "č", "ǰ",                                          # palatals
    "ṯ", "θ", "d", "δ", "t",                           # dentals
    "p", "f", "b", "β",                                # labials
    "ŋ", "ŋ́", "ŋʷ", "n", "m",                          # nasals
    "y", "w", "v",                                     # glides
    "r",                                               # liquid
    "s", "z", "š", "ž", "ṣ̌",                          # sibilants
    "h",                                               # close
]
# TABLE (b) — THE POSITION BANK (DERIVED from Table (a) at every
# appearance): a letter's value is its 1-based position above.
POSITION = {tok: i + 1 for i, tok in enumerate(ALPHABET)}

_TOKEN_RE = re.compile(
    "(" + "|".join(re.escape(t) for t in
                   sorted(ALPHABET, key=len, reverse=True)) + ")")


def normalize(text):
    """Published normalization, shared with the ABC battery:
    case folded; TITUS glyph variants seated (ϑ -> θ, t̰ -> ṯ,
    ṣ̌ -> ṣ̌, xᵛ -> xʷ, ŋᵛ -> ŋʷ, ŋ + acute -> ŋ́, ā + ring -> å);
    Geldner's glide spellings ii / uu read as y / w; remaining
    stray combining marks stripped."""
    w = unicodedata.normalize("NFC", text.lower())
    w = w.replace("ϑ", "θ").replace("ϑ", "θ")
    w = w.replace("t̰", "ṯ").replace("ṣ̌", "ṣ̌")
    w = w.replace("xᵛ", "xʷ").replace("ŋᵛ", "ŋʷ")
    w = w.replace("ŋ́", "ŋ́").replace("ā̊", "å").replace("å̊", "å")
    w = w.replace("ə̄", "ə̄")
    w = "".join(ch for ch in w
                if unicodedata.category(ch) != "Mn"
                or ch in "̄́̌")
    w = w.replace("ii", "y").replace("uu", "w")
    return w


def tokenize(word):
    """One word -> its alphabet token list, or None if any
    character stands outside the Avestan order (the weighing
    FAILS CLOSED rather than dropping a letter silently)."""
    w = normalize(word).replace("-", "").replace(".", "")
    toks = _TOKEN_RE.findall(w)
    if "".join(toks) != w:
        return None
    return toks


def position_value(word):
    toks = tokenize(word)
    if toks is None:
        return None
    return toks, [POSITION[t] for t in toks], sum(POSITION[t] for t in toks)


def english_ordinal(word):
    """The English-ordinal bank (ATTESTED in its own court): the
    companion bank for bridge-hunting; diacritics folded."""
    base = "".join(ch for ch in unicodedata.normalize(
        "NFD", word.lower()) if unicodedata.category(ch) != "Mn")
    base = base.replace("ϑ", "")
    # NFD folding only: ą -> a, ṣ̌ -> s, ṯ -> t ride their base
    # letters; ə and ŋ have no Latin base and sound nothing here.
    return sum(ord(c) - 96 for c in base if "a" <= c <= "z")


# ---------------------------------------------------------------------
# THE SEAT-WORDS — the tradition's own names, in Avestan form,
# each with its reasoning. Phrases weigh word by word and as a
# whole; both print. Every value is computed, never quoted.
# ---------------------------------------------------------------------
SEAT_WORDS = [
    ("zaraθuštra", "ZARATHUSTRA (Zaraθuštra)",
     "the prophet's own name in Avestan form — the corpus's "
     "centre seat"),
    ("ahura mazdā", "AHURA MAZDĀ (phrase)",
     "the Wise Lord — the corpus's god, named in his own tongue; "
     "the two words weigh apart below as well"),
    ("ahura", "AHURA", "lord — the first word of the phrase"),
    ("mazdā", "MAZDĀ", "wise — the second word of the phrase"),
    ("gāθā", "GĀTHĀ (gāθā)",
     "the five hymn-cycles at the Yasna's heart (Y 28-34, 43-51, "
     "53) — the Old Avestan core, separately unit-able in the "
     "battery"),
    ("yasna", "YASNA",
     "the liturgy itself — the battery's spine (72 chapters, "
     "the Gathas inside it)"),
    ("haoma", "HAOMA",
     "the pressed plant-god of Yasna 9-11 — Avestan haoma is "
     "Sanskrit soma (the wells' linguistic identity); its seat "
     "prints beside Source 1's SOMA in PONTIFEX-WEIGHING.md, "
     "each in its own bank, no number crossing"),
    ("aṣ̌a", "AŠA (aṣ̌a)",
     "truth / order — the corpus's load-bearing word (aṣ̌əm vohū "
     "is its first prayer)"),
    ("vohu manah", "VOHU MANAH (phrase)",
     "Good Mind — first of the Aməša Spəntas; the words weigh "
     "apart below as well"),
    ("vohu", "VOHU", "good — the phrase's first word"),
    ("manah", "MANAH", "mind — the phrase's second word"),
    ("spənta mainiiu", "SPƏNTA MAINYU (phrase)",
     "the Bounteous Spirit; mainiiu is Geldner's spelling of "
     "mainyu (ii = y) — the words weigh apart below as well"),
    ("spənta", "SPƏNTA", "bounteous — the phrase's first word"),
    ("mainiiu", "MAINYU (mainiiu)", "spirit — the shared second "
     "word of both phrases that follow"),
    ("aŋra mainiiu", "ANGRA MAINYU (phrase)",
     "the Hostile Spirit — the corpus's adversary, named in "
     "Avestan form (aŋra, with the plain nasal seat)"),
    ("aŋra", "ANGRA (aŋra)", "hostile — the phrase's first word"),
    ("frauuaṣ̌i", "FRAVAŠI (frauuaṣ̌i)",
     "the guardian spirit — the corpus's own form carries the "
     "glide spelling uu = w (frauuaṣ̌i); the commissioned name "
     "FRAVAŠI is the same word in its citation dress, printed"),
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

    emit("PONTIFEX WEIGHING — THE AVESTA (Avestan)")
    emit("=" * 64)
    emit("TABLE (a) — AVESTAN ALPHABET ORDER (ATTESTED as order), "
         f"{len(ALPHABET)} seats:")
    emit("  " + " ".join(f"{i + 1}.{t}" for i, t in enumerate(ALPHABET)))
    emit("TABLE (b) — POSITION BANK (DERIVED from Table (a) at "
         "every appearance): value = 1-based position, summed.")
    emit("Avestan seats NO attested letter-value system at this "
         "desk (Assignment SSV): ARM 2 prints NOT-SEATED.")
    emit("")
    results = {}
    for word, label, why in SEAT_WORDS:
        eo = english_ordinal(word.replace(" ", ""))
        pv = position_value(word.replace(" ", ""))
        if pv is None:
            emit(f"  {label} ({word}): position bank (DERIVED): "
                 f"FAILS CLOSED — a letter stands outside the "
                 f"Avestan order · English ordinal: {eo}")
            results[label] = None
        else:
            toks, vals, total = pv
            results[label] = total
            emit(f"  {label} ({word}): tokens {toks}")
            emit(f"      position bank (DERIVED): {vals} = "
                 f"{total} · English ordinal: {eo}")
        emit(f"      Reasoning: {why}")
    emit("")
    emit("BRIDGES — exact agreement only; near misses at their "
         "distance:")
    found = False
    for label, v in results.items():
        if v in NAMED_SEATS:
            emit(f"  FIND: {label} = {v} in the DERIVED Avestan "
                 f"position bank agrees with {NAMED_SEATS[v]} — "
                 f"both banks named; the Avestan side is DERIVED, "
                 f"printed at that tier.")
            found = True
    for word, label, _ in SEAT_WORDS:
        eo = english_ordinal(word.replace(" ", ""))
        if eo in NAMED_SEATS:
            emit(f"  FIND: {label} English ordinal = {eo} agrees "
                 f"with {NAMED_SEATS[eo]} — both banks named.")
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
    emit("HAOMA / SOMA CROSS-REFERENCE (labelled, the wells'): "
         "HAOMA's DERIVED Avestan position value and English "
         "ordinal print above; Source 1's SOMA weighed 57 in the "
         "Katapayadi decoding (CONSTRUCTED extension seat) and "
         "48 English ordinal. No number crosses unless both "
         "banks independently seat it — the comparison is made "
         "in PONTIFEX-WEIGHING.md at the printed numbers.")
    emit("DONE.")
    (HERE / "pontifex_weighing_output.txt").write_text(
        "\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
