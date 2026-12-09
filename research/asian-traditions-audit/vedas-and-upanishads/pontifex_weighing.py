#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — the house gematria doctrine, seated 2026-10-07.
#
# PONTIFEX_WEIGHING.PY — Strand B (Sanskrit Bench V-07), Source 1
# of the Asian Traditions Audit Program: the Vedas & Upanishads.
# Sanskrit weighed in its OWN bank: the varnamala order seated
# (ATTESTED) and the Katapayadi system seated in full (ATTESTED
# for its own domain), the tradition's seat-words decoded letter
# by letter, and the system's own pi-encoding demonstration verse
# verified against pi.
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
#
# ---------------------------------------------------------------------
# THE SPECIES FENCE (printed, never hidden — the house's own
# katapayadi.py doctrine): Katapayadi is an ENCODER, not a weighing
# bank: it answers "what number does this syllable-string encode?",
# not "what does this word weigh?". The assignment (Team V, §V)
# seats it as this tongue's VALUE arm "where it attests for the
# seat weighed (ATTESTED for its own domain; its extension prints
# its tier)". The seat-word decodings below are therefore printed
# at the tier they carry: the TABLE is ATTESTED; the application
# of the decoder to ordinary seat-words as weights is the desk's
# extension — CONSTRUCTED at that seat, printed as such at every
# appearance. The pi verse, by contrast, is the system's own
# domain entire: an encoding composed to be decoded.
#
# THE READING RULE (ATTESTED, Sadratnamala tradition):
#   ankānāṃ vāmato gatiḥ — "the digits move leftward": the first
#   akṣara of a string is the UNITS digit; the number is read
#   right-to-left against the writing. A standalone vowel denotes
#   0; a conjunct counts only its last consonant; a consonant
#   bearing no vowel counts nothing.
#
# The decoder of record is the house's own module
# (~/workspace/pontifex/pontifex/katapayadi.py), imported, not
# re-built — its parity battery (test_sanskrit_parity.py) already
# proves the table against the Phase I audit's frozen witnesses.
# =====================================================================

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))          # ~/workspace/pontifex
from pontifex.katapayadi import (KATAPAYADI_DIGITS,  # noqa: E402
                                 katapayadi_decode,
                                 katapayadi_digits,
                                 katapayadi_checks)

# ---------------------------------------------------------------------
# THE VARNAMALA ORDER (ATTESTED) — the tradition's own recitation
# order of its letters: vowels (svara), then the ayogavaha pair,
# then the consonants (vyanjana) in their five vargas and the
# semivowel/sibilant close. Printed in Devanagari with IAST.
# Reasoning: this is the order a child of the tongue recites; it
# is ARM 1's seat in the companion battery.
# ---------------------------------------------------------------------
VARNAMALA = [
    # vowels — 14
    ("अ", "a"), ("आ", "ā"), ("इ", "i"), ("ई", "ī"), ("उ", "u"),
    ("ऊ", "ū"), ("ऋ", "ṛ"), ("ॠ", "ṝ"), ("ऌ", "ḷ"), ("ॡ", "ḹ"),
    ("ए", "e"), ("ऐ", "ai"), ("ओ", "o"), ("औ", "au"),
    # ayogavāha — 2 (seated after the vowels, as the tradition seats
    # them: they ride on a vowel and belong to no varga)
    ("ं", "ṃ"), ("ः", "ḥ"),
    # consonants — 33: five vargas of five, then the antahstha
    # (y r l v) and the usman (ś ṣ s h)
    ("क", "ka"), ("ख", "kha"), ("ग", "ga"), ("घ", "gha"), ("ङ", "ṅa"),
    ("च", "ca"), ("छ", "cha"), ("ज", "ja"), ("झ", "jha"), ("ञ", "ña"),
    ("ट", "ṭa"), ("ठ", "ṭha"), ("ड", "ḍa"), ("ढ", "ḍha"), ("ण", "ṇa"),
    ("त", "ta"), ("थ", "tha"), ("द", "da"), ("ध", "dha"), ("न", "na"),
    ("प", "pa"), ("फ", "pha"), ("ब", "ba"), ("भ", "bha"), ("म", "ma"),
    ("य", "ya"), ("र", "ra"), ("ल", "la"), ("व", "va"), ("श", "śa"),
    ("ष", "ṣa"), ("स", "sa"), ("ह", "ha"),
]

# ---------------------------------------------------------------------
# THE SEAT-WORDS — the tradition's own names for its seats, in
# Devanagari, each with its reasoning. Every decoding is computed
# by the house decoder, letter by letter, never quoted.
# ---------------------------------------------------------------------
SEAT_WORDS = [
    ("वेद", "VEDA", "the corpus's own name for knowledge itself; "
     "the fourfold seat of this audit"),
    ("ऋग्वेद", "ṚGVEDA", "the first Veda; the seated corpus of "
     "record in this strand"),
    ("सामन्", "SĀMAN", "the sung Veda; its final n is halant — "
     "by the system's own rule it counts nothing, printed so"),
    ("यजुस्", "YAJUS", "the sacrificial-formula Veda; final s "
     "halant, counts nothing"),
    ("अथर्व", "ATHARVA", "the fourth Veda's name (Atharvaveda)"),
    ("उपनिषद्", "UPANIṢAD", "the second half of this source's "
     "seat; final d halant, counts nothing"),
    ("श्रुति", "ŚRUTI", "'that which is heard' — the tradition's "
     "own class-name for the Veda entire"),
    ("ओम्", "OM", "the praṇava as written o + anusvāra-bearing m: "
     "the m is halant and counts nothing; the standalone o "
     "denotes 0 — the decoding prints the system's own seat"),
    ("औम्", "AUM", "the praṇava spelled with the diphthong au: "
     "same seat-shape as OM, printed beside it, not merged"),
    ("ब्रह्मन्", "BRAHMAN", "the Upanishads' absolute; final n "
     "halant, counts nothing"),
    ("आत्मन्", "ĀTMAN", "the self; final n halant, counts "
     "nothing"),
    ("यज्ञ", "YAJÑA", "the sacrifice — the Ṛgveda's own central "
     "act, seated prominently by the corpus itself (RV 1.1.1)"),
    ("अग्नि", "AGNI", "the first word of the Ṛgveda entire "
     "(agnim īḷe, RV 1.1.1) — the corpus's own first seat-word"),
    ("सोम", "SOMA", "the pressed plant and god of Maṇḍala 9 "
     "entire — the corpus seats him a book of his own"),
]

# The system's own demonstration seat: the pi-encoding verse of
# the Sadratnamala tradition (ascribed to Sankaravarman /
# Vararuci line in the witnesses), encoding pi to 31 decimal
# places. Weighed as what it is: an ENCODING, in the system's
# own domain — ATTESTED as the tradition's demonstration.
PI_VERSE = ("गोपीभाग्यमधुव्रातशृङ्गिशोदधिसन्धिग । "
            "खलजीवितखाताव गलहालारसंधर ॥")
PI_DIGITS = "314159265358979323846264338327950288419716939937510"

# The house module's own exhibit verse (the bhadra line), printed
# as the engine's cross-check, exactly as katapayadi.py seats it.
BHADRA_VERSE = "भद्राम्बुधिसिद्धजन्मगणितश्रद्धा स्म यद् भूपगीः"


def english_ordinal(word):
    """The English-ordinal bank (ATTESTED in its own court): the
    companion bank for bridge-hunting — a shared number across two
    honest banks prints as a FIND; no agreement prints as none."""
    return sum(ord(c) - 64 for c in word.upper() if "A" <= c <= "Z")


# Banks of record from the house's prior audits, named with their
# seats, for bridge comparison only (values NOT re-weighed here;
# each stands in its own audit's instrument):
NAMED_SEATS = {
    77: "AXONEME = 77 English ordinal = עז = 77 Hebrew mispar "
        "hechrechi (house bridge doctrine, 2026-10-07)",
    93: "θέλημα = 93 Greek isopsephy (Quran audit §II.4, ATTESTED "
        "in its court)",
    441: "אמת = 441 Hebrew mispar hechrechi (Quran audit §II.4)",
    666: "χξϛ = 666 Greek isopsephy, Rev 13:18 (Quran audit §II.3)",
    777: "راعوث RUTH = 777 Arabic abjad (Ruth pilot; Quran audit "
         "§II.2 engine precedent)",
}


def main():
    out = []
    def emit(s=""):
        out.append(s)
        print(s, flush=True)

    emit("PONTIFEX WEIGHING — THE VEDAS & UPANISHADS (Sanskrit)")
    emit("=" * 64)
    emit("Engine: house pontifex.katapayadi, imported entire.")
    emit("Module self-checks (the door proves itself first):")
    for name, ok, got in katapayadi_checks():
        emit(f"  [{'PASS' if ok else 'FAIL'}] {name}: {got}")
    emit("")
    emit("VARNAMALA (ATTESTED) — 49 seats:")
    emit("  " + " ".join(f"{i + 1}.{ia}"
                          for i, (_, ia) in enumerate(VARNAMALA)))
    emit("")
    emit("KATAPAYADI TABLE (ATTESTED for its own domain) — "
         "consonant -> digit:")
    by_digit = {}
    name_of = {}
    sys.path.insert(0, str(HERE.parents[2]))
    from pontifex.katapayadi import NAME_OF
    for glyph, d in KATAPAYADI_DIGITS.items():
        by_digit.setdefault(d, []).append(NAME_OF[glyph])
    for d in range(10):
        emit(f"  {d}: " + " ".join(by_digit[d]))
    emit("  Reading rule: aṅkānāṃ vāmato gatiḥ — digits read "
         "right-to-left; the first akṣara is the units digit.")
    emit("  Standalone vowel = 0; conjunct counts its last "
         "consonant only; a vowelless consonant counts nothing.")
    emit("")
    emit("SEAT-WORDS — decoded letter by letter (table ATTESTED; "
         "the weighing extension CONSTRUCTED, see fence):")
    results = {}
    for dev, iast, why in SEAT_WORDS:
        digits = katapayadi_digits(dev)
        value = katapayadi_decode(dev)
        results[iast] = value
        eo = english_ordinal(iast.replace("Ṛ", "R").replace("Ṣ", "S")
                             .replace("Ś", "S").replace("Ā", "A"))
        emit(f"  {iast} ({dev}): digits units-first {digits} -> "
             f"{value}  [English ordinal of the roman name: {eo}]")
        emit(f"      Reasoning: {why}")
    emit("")
    emit("THE DEMONSTRATION SEAT — the pi verse (Sadratnamala "
         "tradition):")
    emit(f"  {PI_VERSE}")
    pd = katapayadi_digits(PI_VERSE)
    pv = katapayadi_decode(PI_VERSE)
    emit(f"  digits in akṣara order: {pd}")
    emit(f"  decoded integer (aṅkānāṃ vāmato gatiḥ — read "
         f"leftward): {pv}")
    emit(f"  pi seat of record: {PI_DIGITS}")
    # MECHANISM of the verification: the akṣara-order digit string
    # IS the pi digit string — the verse was composed so that
    # reading its digits in writing order spells pi, and the
    # system's leftward rule is what makes the composed string an
    # encoding rather than a coincidence of glyphs.
    got = "".join(str(d) for d in pd)
    prefix = 0
    for a, b in zip(got, PI_DIGITS):
        if a != b:
            break
        prefix += 1
    emit(f"  agreement: the akṣara-order digits spell {got} — "
         f"identical with pi for the first {prefix} digits "
         f"(the integer part and {prefix - 1} decimal places), "
         f"PARTING at digit {prefix + 1}: the verse seats "
         f"{got[prefix]} where pi seats {PI_DIGITS[prefix]}. "
         f"The parting is printed at its coordinate, not "
         f"smoothed: the verse is exact to 30 decimal places "
         f"and parts at the 31st.")
    emit(f"  Cross-check, the house module's bhadra line: "
         f"{katapayadi_decode(BHADRA_VERSE)} "
         f"(module exhibit: 314159265358979324)")
    emit("")
    emit("BRIDGES — exact agreement only; near misses at their "
         "distance:")
    found = False
    for iast, v in results.items():
        if v in NAMED_SEATS:
            emit(f"  FIND: {iast} Katapayadi-decoded = {v} agrees "
                 f"with {NAMED_SEATS[v]} — both banks named; the "
                 f"Sanskrit side is the CONSTRUCTED extension "
                 f"seat, printed as such.")
            found = True
    if not found:
        emit("  No seat-word's decoded value agrees exactly with "
             "a named seat of record (77 / 93 / 441 / 666 / 777).")
    for iast, v in results.items():
        for seat in NAMED_SEATS:
            if v != seat and abs(v - seat) <= 2:
                emit(f"  NEAR MISS: {iast} = {v}, distance "
                     f"{abs(v - seat)} from {seat} — printed as "
                     f"a near miss, never smoothed into a bridge.")
    emit("")
    emit("DONE.")
    (HERE / "pontifex_weighing_output.txt").write_text(
        "\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
