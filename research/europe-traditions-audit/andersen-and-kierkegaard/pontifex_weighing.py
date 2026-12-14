#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — house gematria doctrine, 2026-10-07.
#
# PONTIFEX_WEIGHING.PY — Europe Source 8 (FINAL). MECHANISM:
# Danish seat-words weighed in ordinal-29 + Agrippa-on-Danish,
# both DERIVED as a Danish bank (CLAIMS-FROZEN bank law; Agrippa
# ATTESTED for Latin, Source 4). W carries no Agrippa value:
# words with W print their Agrippa seat as unseated, never an
# invented number. Named-seat counts recomputed from the seated
# corpora beside the weighings. Reasoning inline in
# PONTIFEX-WEIGHING.md; tiers printed wherever a value is used.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 22° 41' Sagittarius, Luna in 23° 47' Aquarius,
# dies Lunae, Moon 10 / Day 18, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================

from collections import Counter
from pathlib import Path

from danish_corpus import (AGRIPPA, CORPUS, ORDINAL, clean, fold,
                           load_manifest, words_of)

HERE = Path(__file__).resolve().parent

ANDERSEN_WORDS = ["ANDERSEN", "EVENTYR", "ÆLLING", "SVANE",
                  "HAVFRUE", "KEISER", "PRINDSESSEN", "ÆRTEN",
                  "SNEDRONNINGEN", "SNEEDRONNINGEN", "BØRN",
                  "KJÆRLIGHED", "HJERTE", "SJÆL", "GUD", "DØD",
                  "LIV", "TOMMELISE", "NATTERGALEN", "FYRTØIET"]
KIERKEGAARD_WORDS = ["KIERKEGAARD", "ENTEN", "ELLER", "VICTOR",
                     "EREMITA", "WILHELM", "ÆSTHETISK", "ETHISK",
                     "KJÆRLIGHED", "ANGEST", "FORTVIVLELSE",
                     "TRO", "GUD", "FORFØREREN", "CORDELIA",
                     "JOHANNES", "DIA PSALMATA".replace(" ", ""),
                     "VALG", "EVIGHED", "ØIEBLIK", "FRYGT",
                     "BÆVEN"]
ENGLISH = ["FAIRY", "TALE", "DUCKLING", "SWAN", "EITHER", "OR",
           "CHOICE", "ANXIETY", "FAITH"]


def weigh(word):
    f = fold(word)
    ordinal = sum(ORDINAL[c] for c in f)
    if any(c not in AGRIPPA for c in f):
        agrippa = None  # W seat empty: unseated, printed
    else:
        agrippa = sum(AGRIPPA[c] for c in f)
    return f, ordinal, agrippa


def main():
    lines = []

    def emit(s=""):
        lines.append(s)
        print(s)

    emit("PONTIFEX WEIGHING — ANDERSEN AND KIERKEGAARD "
         "(ordinal-29 / Agrippa-on-Danish, DERIVED)")
    for title, words in (("Andersen seats", ANDERSEN_WORDS),
                         ("Kierkegaard seats", KIERKEGAARD_WORDS)):
        emit(f"\n{title}:")
        for w in words:
            f, o, a = weigh(w)
            emit(f"  {f} ordinal {o} agrippa "
                 f"{a if a is not None else 'UNSEATED (W)'}")
    emit("\nEnglish bridge (ordinal-26, DERIVED):")
    for w in ENGLISH:
        emit(f"  {w} {sum(ord(c) - 64 for c in w)}")

    man = load_manifest()
    for group, key in (("Andersen", "andersen"),
                       ("Kierkegaard", "kierkegaard")):
        folded = Counter()
        for r in man[key]:
            if r["status"] != "SEATED":
                continue
            text = clean((CORPUS / r["file"]).read_text(
                encoding="utf-8"))
            folded.update(fold(w) for w in words_of(text))
        emit(f"\nNamed seats, {group} (folded word counts):")
        for seat in ("ÆLLING", "SVANE", "HAVFRUE", "KEISER",
                     "ENTEN", "ELLER", "ÆSTHETISK", "ETHISK",
                     "KJÆRLIGHED", "ANGEST", "GUD", "VICTOR",
                     "EREMITA", "WILHELM", "CORDELIA",
                     "JOHANNES", "FORFØRERENS", "DAGBOG",
                     "BØRN", "EVENTYR", "HJERTE", "SJÆL"):
            emit(f"  {seat}: {folded.get(seat, 0)}")
    (HERE / "pontifex_weighing_output.txt").write_text(
        "\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
