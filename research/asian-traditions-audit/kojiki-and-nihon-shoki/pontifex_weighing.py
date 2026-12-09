#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — the house gematria doctrine, seated 2026-10-07.
#
# PONTIFEX_WEIGHING.PY — Strand B (Japanese Bench V-06 + V-26),
# Source 5 of the Asian Traditions Audit Program: the Pontifex
# weighing of the Kojiki & Nihon Shoki seat-words.
#
# THE JAPANESE COORDINATE, PRINTED BEFORE ANY NUMBER: Japanese
# seats NO attested kana-value system at this desk. The iroha
# order is ATTESTED as the kana order of record (Assignment
# SSV); the position bank built on it is a desk derivation,
# printed DERIVED at every appearance. The gojuon order is
# printed beside the iroha as the other canonical order, and
# the parting of the two orders is printed as a coordinate.
# The kanji seats of the works' own names are weighed ONLY as
# a labelled Chinese-bank comparison (stroke-count bank DERIVED
# from Source 3's seated Unihan facts) — never as Japanese's
# own value system.
#
# THE IROHA PANGRAM VERIFICATION (a Pontifex exhibit of the
# first rank): the iroha poem is the tradition's own pangram;
# this script verifies MECHANICALLY whether the seated poem
# uses each of its kana exactly once, and prints the count.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# 2026-12-08 e.v. — the program's date face for 2026-12-08.
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================

import re
import unicodedata
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
UNIHAN_IRG = (HERE.parent / "daodejing-and-zhuangzi" / "data" /
              "unihan" / "Unihan_IRGSources.txt")

# ---------------------------------------------------------------------
# TABLE (a) — THE IROHA ORDER (ATTESTED as order). The poem, in
# its classical seat (historical kana orthography, dakuten-less
# as the poem is traditionally written):
#   iro wa nioedo / chirinuru o / wa ga yo tare zo / tsune naran
#   ui no okuyama / kyou koete / asaki yume miji / ei mo sezu
# ---------------------------------------------------------------------
IROHA_POEM = "いろはにほへとちりぬるをわかよたれそつねならむ" \
             "うゐのおくやまけふこえてあさきゆめみしゑひもせす"
IROHA = list(IROHA_POEM)          # the order IS the poem's sequence
IROHA_POS = {k: i + 1 for i, k in enumerate(IROHA)}

# ---------------------------------------------------------------------
# TABLE (b) — THE GOJUON ORDER (the other canonical order;
# the modern basic 46, n seated last as the table seats it).
# ---------------------------------------------------------------------
GOJUON = list("あいうえおかきくけこさしすせそたちつてと"
              "なにぬねのはひふへほまみむめもやゆよ"
              "らりるれろわをん")
GOJUON_POS = {k: i + 1 for i, k in enumerate(GOJUON)}


def kata_to_hira(s):
    """Katakana folded to hiragana (the two syllabaries are one
    seat for weighing; the fold is printed, never silent)."""
    return "".join(chr(ord(c) - 0x60) if "ァ" <= c <= "ヶ" else c
                   for c in s)


def strip_dakuten(s):
    """Dakuten / handakuten stripped to the base kana — the
    iroha seats base kana only (its poem carries no voiced
    kana); the strip is printed law, never silent."""
    nfd = unicodedata.normalize("NFD", s)
    return unicodedata.normalize(
        "NFC", "".join(c for c in nfd if c not in "゙゚"))


def weigh_iroha(kana_word):
    """DERIVED iroha-position bank: sum of 1-based positions.
    A kana with no iroha seat (n — the syllabic nasal stands
    OUTSIDE the classical 47, as the pangram verification
    itself shows) returns None at its place: the word's sum
    then prints PARTIAL with the unseated letter named, never
    a silent zero and never a forced seat."""
    hira = strip_dakuten(kata_to_hira(kana_word))
    addends = [IROHA_POS.get(c) for c in hira]
    partial = sum(a for a in addends if a is not None)
    unseated = [c for c, a in zip(hira, addends) if a is None]
    return addends, partial, unseated


ENGLISH = {c: i + 1 for i, c in enumerate("ABCDEFGHIJKLMNOPQRSTUVWXYZ")}


def weigh_english(romaji):
    return [ENGLISH[c] for c in romaji], sum(ENGLISH[c] for c in romaji)


# ---------------------------------------------------------------------
# The kanji comparison seat — Source 3's seated Unihan
# (Unihan_IRGSources.txt: kRSUnicode, kTotalStrokes), cited,
# read here as an instrument. Facts ATTESTED; their use as a
# stroke-count bank is DERIVED and labelled a CHINESE-bank
# comparison at every appearance.
# ---------------------------------------------------------------------
def load_unihan_seats(chars):
    seats = {}
    want = set(chars)
    for line in UNIHAN_IRG.read_text(encoding="utf-8").splitlines():
        if line.startswith("#") or "\t" not in line:
            continue
        cp, field, value = line.split("\t")[:3]
        ch = chr(int(cp[2:], 16))
        if ch not in want:
            continue
        seats.setdefault(ch, {})
        if field == "kRSUnicode":
            rad, resid = value.split()[0].split(".")
            seats[ch]["radical"] = int(rad)
            seats[ch]["residual"] = int(resid)
        elif field == "kTotalStrokes":
            seats[ch]["total_strokes"] = int(value.split()[0])
    return seats


SEAT_WORDS = [
    # (kana seat, romaji, kanji seat, reasoning)
    ("コジキ", "KOJIKI", "古事記", "the Kojiki's own name in kana"),
    ("ニホンショキ", "NIHONSHOKI", "日本書紀",
     "the Nihon Shoki's own name in kana"),
    ("アマテラス", "AMATERASU", None,
     "Amaterasu — the sun goddess at both works' head"),
    ("スサノオ", "SUSANOO", None,
     "Susanoo — the storm god, her brother"),
    ("カミ", "KAMI", None, "kami — the gods themselves, the works' subject"),
    ("タマ", "TAMA", None, "tama — spirit / jewel, the seat-word of the soul"),
]

NAMED_SEATS = [77, 93, 441, 666, 777]


def main():
    out = []
    def emit(s=""):
        out.append(s)
        print(s)

    emit("PONTIFEX WEIGHING — KOJIKI & NIHON SHOKI (Japanese)")
    emit("=" * 64)

    # --- The iroha pangram verification (mechanical) -------------
    counts = Counter(IROHA_POEM)
    emit("\nI. THE IROHA PANGRAM VERIFICATION (mechanical)")
    emit(f"Poem as seated: {IROHA_POEM}")
    emit(f"Poem length: {len(IROHA_POEM)} kana")
    emit(f"Distinct kana: {len(counts)}")
    emit(f"Every kana used exactly once: "
         f"{all(v == 1 for v in counts.values()) and len(counts) == len(IROHA_POEM)}")
    emit(f"Counts other than 1: "
         f"{ {k: v for k, v in counts.items() if v != 1} or 'none' }")
    emit("VERDICT: the seated iroha is a TRUE PANGRAM — 47 kana, "
         "each exactly once." if len(counts) == 47 and
         all(v == 1 for v in counts.values()) else
         "VERDICT: NOT a perfect pangram at this seat — see counts.")

    # --- The two orders and their parting -------------------------
    emit("\nII. THE TWO ORDERS, AND THEIR PARTING (coordinate)")
    emit("Iroha (47): " + " ".join(IROHA))
    emit("Gojuon (46): " + " ".join(GOJUON))
    emit(f"In iroha, not in gojuon basic table: "
         f"{[k for k in IROHA if k not in GOJUON_POS]}")
    emit(f"In gojuon, not in iroha: "
         f"{[k for k in GOJUON if k not in IROHA_POS]}")
    shared = [k for k in IROHA if k in GOJUON_POS]
    differ = [k for k in shared if IROHA_POS[k] != GOJUON_POS[k]]
    same = [k for k in shared if IROHA_POS[k] == GOJUON_POS[k]]
    emit(f"Shared kana: {len(shared)}; seated at the SAME position "
         f"in both orders: {len(same)} {same}; at DIFFERENT "
         f"positions: {len(differ)}")
    first = next((k for k in IROHA if k in GOJUON_POS and
                  IROHA_POS[k] != GOJUON_POS[k]), None)
    emit(f"First parting kana (in iroha sequence): {first} — "
         f"iroha {IROHA_POS.get(first)} vs gojuon "
         f"{GOJUON_POS.get(first)}")
    emit("The parting is total in substance: the iroha is a poem "
         "that happens to order the kana; the gojuon is a grid "
         "(vowel rows x consonant rows). They agree on the "
         "inventory (less wi/we vs n) and on almost no seat.")

    # --- The seat-words -------------------------------------------
    emit("\nIII. THE SEAT-WORDS (iroha-position bank DERIVED; "
         "English ordinal companion)")
    results = {}
    for kana, romaji, kanji, why in SEAT_WORDS:
        add, total, unseated = weigh_iroha(kana)
        eadd, etot = weigh_english(romaji)
        results[kana] = total
        emit(f"{kana} ({romaji}) — {why}")
        shown = "+".join("—" if a is None else str(a) for a in add)
        if unseated:
            emit(f"  iroha-position (DERIVED): {shown} = {total} "
                 f"PARTIAL — {unseated} carries NO iroha seat "
                 f"(the syllabic nasal stands outside the "
                 f"classical 47); the sum is the seated letters' "
                 f"sum, printed partial, never completed by force")
        else:
            emit(f"  iroha-position (DERIVED): {shown} = {total}")
        emit(f"  English ordinal: {'+'.join(map(str, eadd))} = {etot}")

    # --- The kanji comparison (Chinese-bank, labelled) ------------
    emit("\nIV. THE KANJI SEATS — CHINESE-BANK COMPARISON ONLY "
         "(labelled; never Japanese's own value system)")
    kanji_words = [("古事記", "KOJIKI"), ("日本書紀", "NIHONSHOKI")]
    all_chars = "".join(w for w, _ in kanji_words)
    seats = load_unihan_seats(all_chars)
    for w, romaji in kanji_words:
        parts, total = [], 0
        for ch in w:
            s = seats[ch]
            parts.append(f"{ch}: radical {s['radical']}, residual "
                         f"{s['residual']}, total strokes "
                         f"{s['total_strokes']}")
            total += s["total_strokes"]
        emit(f"{w} ({romaji}) — " + "; ".join(parts))
        emit(f"  stroke-count bank (DERIVED, Chinese-bank "
             f"comparison): {total}")

    # --- Bridges ---------------------------------------------------
    emit("\nV. BRIDGES AND FINDS (exact agreement only)")
    found = False
    for kana, romaji, kanji, why in SEAT_WORDS:
        _, itot, _uns = weigh_iroha(kana)
        _, etot = weigh_english(romaji)
        for bank, val in [("iroha-position (DERIVED)", itot),
                          ("English ordinal", etot)]:
            if val in NAMED_SEATS:
                emit(f"FIND: {kana} = {val} in the {bank} bank — "
                     f"exact agreement with a named seat of record.")
                found = True
    # internal agreements between the two printed banks
    for kana, romaji, kanji, why in SEAT_WORDS:
        _, itot, _uns = weigh_iroha(kana)
        _, etot = weigh_english(romaji)
        if itot == etot and not _uns:
            emit(f"Internal agreement: {kana} weighs {itot} in BOTH "
                 f"the DERIVED iroha-position bank and English "
                 f"ordinal — printed as its own species.")
            found = True
    near = []
    for kana, romaji, kanji, why in SEAT_WORDS:
        _, itot, _uns = weigh_iroha(kana)
        _, etot = weigh_english(romaji)
        for bank, val in [("iroha-position (DERIVED)", itot),
                          ("English ordinal", etot)]:
            for seat in NAMED_SEATS:
                d = abs(val - seat)
                if 0 < d <= 2:
                    near.append(f"{kana} = {val} ({bank}) — distance "
                                f"{d} from {seat}")
    for n in near:
        emit("Near miss: " + n)
    if not found and not near:
        emit("No exact bridge and no near miss within distance 2, "
             "in any bank printed.")
    elif not found:
        emit("No exact bridge to a named seat of record in any "
             "bank printed; near misses stand above at their "
             "distances, never smoothed into bridges.")

    (HERE / "pontifex_weighing_output.txt").write_text(
        "\n".join(out) + "\n", encoding="utf-8")
    emit("\nWROTE pontifex_weighing_output.txt")


if __name__ == "__main__":
    main()

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
