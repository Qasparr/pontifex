#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — the house gematria doctrine, seated 2026-10-07.
#
# PONTIFEX_WEIGHING.PY — Strand B (Gurmukhi Bench V-09), Source 6
# of the Asian Traditions Audit Program: the Guru Granth Sahib.
# Gurmukhi weighed in its own seats:
#
#   TABLE (a) — THE PAINTI ORDER (ATTESTED as order): the 35
#     letters of the Gurmukhi Painti Akkhar, the order a child
#     of the tongue recites, printed entire with positions.
#   TABLE (b) — THE PAINTI-POSITION BANK (DERIVED at every
#     appearance): a letter's value is its Painti position,
#     1..35. This is the desk's DERIVED bank — the SAME bank
#     Team IV weighs the founder's coinage DOWAP in (Detroit
#     Pirate strike); the full table is printed in
#     PONTIFEX-WEIGHING.md so the two weighings read against
#     one table.
#   EXHIBIT — ੴ (Ik Onkar, U+0A74), the Granth's first glyph.
#
# TOKEN LAW, printed: Gurmukhi is an abugida. A seat-word is
# weighed on its BASE LETTERS only: consonants and independent
# vowel carriers take their Painti seats; vowel signs (matras),
# the virama, bindi/tippi/addak and the nukta carry no Painti
# seat and are dropped (a nukta letter weighs as its base
# letter: ਸ਼ as ਸ, ਖ਼ as ਖ, ਗ਼ as ਗ, ਜ਼ as ਜ, ਫ਼ as ਫ, ਲ਼ as ਲ;
# ਲ਼ weighs as ਲ). Every dropped sign is printed in the run log
# per word, so the law is auditable letter by letter.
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

import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent

# ---------------------------------------------------------------------
# TABLE (a) — THE PAINTI ORDER (ATTESTED as order), 35 seats.
# Reasoning: the Painti ("the thirty-five") is the Gurmukhi
# script's own canonical letter order: the three vowel carriers,
# ਸ and ਹ, then the five vargas of five, then the closing six.
# It is ARM 1's seat in the companion ABC battery.
# ---------------------------------------------------------------------
PAINTI = [
    ("ੳ", "URA"), ("ਅ", "AIRA"), ("ੲ", "IRI"), ("ਸ", "SASSA"),
    ("ਹ", "HAHA"),
    ("ਕ", "KAKKA"), ("ਖ", "KHAKHHA"), ("ਗ", "GAGGA"),
    ("ਘ", "GHAGGHA"), ("ਙ", "NGANGA"),
    ("ਚ", "CHACHCHA"), ("ਛ", "CHHACHHHA"), ("ਜ", "JAJJA"),
    ("ਝ", "JHAJJHA"), ("ਞ", "NJANJA"),
    ("ਟ", "TAINKA"), ("ਠ", "THATHHA"), ("ਡ", "DADDA (retroflex)"),
    ("ਢ", "DHADDHA (retroflex)"), ("ਣ", "NAANA"),
    ("ਤ", "TATTA"), ("ਥ", "THATHTHA"), ("ਦ", "DADDA (dental)"),
    ("ਧ", "DHADDHA (dental)"), ("ਨ", "NANNA"),
    ("ਪ", "PAPPA"), ("ਫ", "PHAPHHA"), ("ਬ", "BABBA"),
    ("ਭ", "BHABHA"), ("ਮ", "MAMMA"),
    ("ਯ", "YAYYA"), ("ਰ", "RARA"), ("ਲ", "LALLA"), ("ਵ", "VAVVA"),
    ("ੜ", "RHARHA"),
]
# TABLE (b) — THE PAINTI-POSITION BANK (DERIVED at every
# appearance): value = 1-based Painti position.
POSITION = {ch: i + 1 for i, (ch, _name) in enumerate(PAINTI)}
POSITION["ਲ਼"] = POSITION["ਲ"]   # nukta-less lla weighs as LALLA


def tokenize(word):
    """One Gurmukhi word -> (base letters, dropped signs).
    MECHANISM: NFD splits nukta letters into base + U+0A3C, so
    the nukta falls into the dropped set and the base weighs —
    the printed token law. Independent vowels beyond the three
    carriers (ਆ ਇ ਈ ਉ ਊ ਏ ਐ ਓ ਔ) are NOT Painti letters: where
    one occurs it is reported in the dropped set as UNSEATED,
    never silently mapped (no seat-word below contains one)."""
    letters, dropped = [], []
    for ch in unicodedata.normalize("NFD", word):
        if ch in POSITION:
            letters.append(ch)
        else:
            dropped.append(ch)
    return letters, dropped


def position_value(word):
    """The DERIVED Painti-position bank, letter by letter."""
    letters, dropped = tokenize(word)
    vals = [POSITION[c] for c in letters]
    return letters, vals, sum(vals), dropped


def english_ordinal(translit):
    """The English-ordinal bank (ATTESTED in its own court):
    diacritics folded to base letters, as that bank's rule
    prints. Applied to the seat-word's roman transliteration —
    a transliteration seat, labelled wherever it prints."""
    base = "".join(ch for ch in unicodedata.normalize(
        "NFD", translit.lower())
        if unicodedata.category(ch) != "Mn")
    return sum(ord(c) - 96 for c in base if "a" <= c <= "z")


# ---------------------------------------------------------------------
# THE SEAT-WORDS — the tradition's own names for its seats.
# (Gurmukhi, transliteration, reasoning)
# ---------------------------------------------------------------------
SEAT_WORDS = [
    ("ਵਾਹਿਗੁਰੂ", "VĀHIGURŪ", "the Wonderful Teacher — the "
     "tradition's own name of praise, the Gur Mantar"),
    ("ਸਤਿਨਾਮੁ", "SATINĀMU", "True is the Name — the Mool "
     "Mantar's own second and third words (ਸਤਿ + ਨਾਮੁ weighed "
     "together as the seat prints them: the compound seat-word "
     "of the commission)"),
    ("ਨਾਨਕ", "NĀNAK", "Guru Nanak — the first Guru, the "
     "Granth's first author"),
    ("ਗ੍ਰੰਥ", "GRANTH", "the Book — the corpus of record's own "
     "name for itself"),
    ("ਸਾਹਿਬ", "SĀHIB", "the Master / Revered — the second half "
     "of the corpus's title, Guru Granth Sahib"),
    ("ਖਾਲਸਾ", "KHĀLSĀ", "the Pure — the Khalsa, the community "
     "Guru Gobind Singh seated"),
    ("ਸਿੱਖ", "SIKH", "the learner / disciple — the tradition's "
     "own name for its adherent"),
    ("ਮੂਲ", "MŪL", "root — first word of the Mool Mantar seat "
     "(ਮੂਲ ਮੰਤ੍ਰ weighed as its words, per the commission)"),
    ("ਮੰਤ੍ਰ", "MANTRA", "mantra — second word of the Mool "
     "Mantar seat"),
]

NAMED_SEATS = {
    77: "AXONEME = 77 English ordinal = Hebrew = 77 mispar "
        "hechrechi (house bridge doctrine, 2026-10-07)",
    93: "thelema = 93 Greek isopsephy (ATTESTED in its court)",
    441: "emet = 441 Hebrew mispar hechrechi",
    666: "chi xi stigma = 666 Greek isopsephy, Rev 13:18",
    777: "RUTH in Arabic abjad = 777 (Ruth pilot)",
}


def main():
    out = []
    def emit(s=""):
        out.append(s)
        print(s, flush=True)

    emit("PONTIFEX WEIGHING — THE GURU GRANTH SAHIB (Gurmukhi)")
    emit("=" * 64)
    emit("TABLE (a) — THE PAINTI ORDER (ATTESTED as order), "
         f"{len(PAINTI)} seats:")
    for i, (ch, name) in enumerate(PAINTI):
        emit(f"  {i + 1:2d}. {ch} {name}")
    emit("TABLE (b) — PAINTI-POSITION BANK (DERIVED at every "
         "appearance): value = 1-based Painti position, summed "
         "over base letters under the printed token law.")
    emit("This is the SAME DERIVED bank Team IV weighs DOWAP in.")
    emit("")
    emit("EXHIBIT OF THE FIRST RANK — ੴ (Ik Onkar, U+0A74):")
    emit("  The Granth's first glyph, verse 1 of ang 1 as seated: "
         "the Gurmukhi digit ੧ (U+0A67, the numeral ONE — a "
         "numeral, ATTESTED as a digit) fused in one glyph with "
         "ਓ (U+0A13, the independent vowel O).")
    emit("  Weighing of the components, printed honestly: the "
         "digit weighs 1 as a numeral. ਓ is NOT one of the 35 "
         "Painti letters (the Painti vowel carriers are ੳ ਅ ੲ "
         "only), so ਓ — and therefore the fused glyph as a "
         "single letter — is NOT-SEATED in the Painti-position "
         "bank (DERIVED). No sum is seated for ੴ, and no "
         "doctrine is seated from it by this strand: the exhibit "
         "is the FACT — a scripture whose first glyph is a "
         "number-letter unity — printed at the first rank.")
    emit("")
    results = {}
    for gur, translit, why in SEAT_WORDS:
        letters, vals, total, dropped = position_value(gur)
        results[translit] = total
        eo = english_ordinal(translit)
        emit(f"  {translit} ({gur}): base letters {letters}")
        emit(f"      Painti-position bank (DERIVED): {vals} = "
             f"{total} · English ordinal (transliteration seat): "
             f"{eo}")
        emit(f"      dropped under the token law (no Painti "
             f"seat): {[hex(ord(c)) for c in dropped]}")
        emit(f"      Reasoning: {why}")
    mm = results["MŪL"] + results["MANTRA"]
    results["MŪL MANTRA (sum of its words)"] = mm
    emit(f"  MŪL MANTRA as its words: {results['MŪL']} + "
         f"{results['MANTRA']} = {mm} (DERIVED bank)")
    emit(f"      English ordinal: {english_ordinal('MUL') + english_ordinal('MANTRA')}")
    emit("")
    emit("BRIDGES — exact agreement only; near misses at their "
         "distance:")
    found = False
    for label, v in results.items():
        if v in NAMED_SEATS:
            emit(f"  FIND: {label} = {v} in the DERIVED "
                 f"Painti-position bank agrees with "
                 f"{NAMED_SEATS[v]} — both banks named; the "
                 f"Gurmukhi side is DERIVED, printed at that tier.")
            found = True
    for gur, translit, _why in SEAT_WORDS:
        eo = english_ordinal(translit)
        if eo in NAMED_SEATS:
            emit(f"  FIND (transliteration seat): {translit} "
                 f"English ordinal = {eo} agrees with "
                 f"{NAMED_SEATS[eo]} — both banks named.")
            found = True
    if not found:
        emit("  No exact agreement with a named seat of record "
             "(77 / 93 / 441 / 666 / 777) in any bank printed.")
    for label, v in results.items():
        for seat in NAMED_SEATS:
            if v != seat and abs(v - seat) <= 2:
                emit(f"  NEAR MISS: {label} Painti-position bank "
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
