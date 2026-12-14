#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — house gematria doctrine, 2026-10-07.
#
# PONTIFEX_WEIGHING.PY — Europe Source 7. MECHANISM: German
# seat-words weighed in ordinal-30 + Agrippa-on-German, both
# DERIVED as a German bank (CLAIMS-FROZEN bank law; Agrippa
# ATTESTED for Latin, Source 4). W carries no Agrippa value:
# words with W print their Agrippa seat as unseated, never an
# invented number. Named-seat counts recomputed from the seated
# corpora beside the weighings. Reasoning inline in
# PONTIFEX-WEIGHING.md; tiers printed wherever a value is used.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 22° 40' Sagittarius, Luna in 23° 41' Aquarius,
# dies Lunae, Moon 10 / Day 18, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================

import re
import unicodedata
from collections import Counter
from pathlib import Path

from luther_faust_corpus import (AGRIPPA, CORPUS, ORDINAL, fold,
                                 load_faust, load_luther, words_of)

HERE = Path(__file__).resolve().parent

LUTHER_WORDS = ["LUTHER", "BIBEL", "GLAUBEN", "ALLEIN", "HERR",
                "GOTT", "CHRISTUS", "JAKOBUS", "STROERN", "WORT",
                "LICHT", "PSALM", "EVANGELIUM", "GNADEN", "SÜNDE",
                "WITTENBERG", "WARTBURG", "DOLMETSCHEN", "VOLK",
                "MAUL", "APOKRYPHEN", "OFFENBARUNG", "HERRLICHKEIT"]
FAUST_WORDS = ["FAUST", "MEPHISTOPHELES", "GRETCHEN", "MARGARETE",
               "WALPURGISNACHT", "VERWEILE", "AUGENBLICK", "LICHT",
               "HELENA", "EUPHORION", "TEUFEL", "SEELE", "STREBEN",
               "EWIG", "WEIBLICHE", "GERETTET", "GERICHTET",
               "KERKER", "BROCKEN", "GEIST", "VERNEINT", "GOETHE",
               "WAGNER", "HOMUNCULUS", "MATER", "GLORIOSA"]
ENGLISH = ["FAITH", "ALONE", "LIGHT", "STRAW", "WITCH"]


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

    emit("PONTIFEX WEIGHING — LUTHER BIBLE AND FAUST "
         "(ordinal-30 / Agrippa-on-German, DERIVED)")
    for title, words in (("Luther seats", LUTHER_WORDS),
                         ("Faust seats", FAUST_WORDS)):
        emit(f"\n{title}:")
        for w in words:
            f, o, a = weigh(w)
            emit(f"  {f} ordinal {o} agrippa "
                 f"{a if a is not None else 'UNSEATED (W)'}")
    emit("\nEnglish bridge (ordinal-26, DERIVED):")
    for w in ENGLISH:
        emit(f"  {w} {sum(ord(c) - 64 for c in w)}")

    # Named-seat counts in the seated corpora.
    books = load_luther()
    luther_text = " ".join(t for vs in books.values()
                           for _, _, t in vs)
    faust_words = []
    for part in (1, 2):
        scenes, _ = load_faust(part)
        faust_words.extend(w for _, ws in scenes for w in ws)
    faust_folded = Counter(fold(w) for w in faust_words)
    luther_folded = Counter(fold(w) for w in words_of(luther_text))
    emit("\nNamed seats, Luther shelf (folded word counts):")
    for w in ["HERR", "GOTT", "CHRISTUS", "GLAUBEN", "ALLEIN",
              "JAKOBUS", "LICHT"]:
        emit(f"  {w} {luther_folded.get(w, 0)}")
    emit(f"  'allein durch den Glauben' "
         f"{luther_text.count('allein durch den Glauben')}")
    emit("\nNamed seats, Faust spoken text (folded word counts):")
    for w in ["FAUST", "MEPHISTOPHELES", "GRETCHEN", "MARGARETE",
              "WALPURGISNACHT", "VERWEILE", "LICHT", "HELENA",
              "EUPHORION", "GERETTET", "GERICHTET"]:
        emit(f"  {w} {faust_folded.get(w, 0)}")
    # Phrase seats in DTA raw text (diplomatic dress).
    for part, fname in ((1, "faust1_dta_1808.xml"),
                        (2, "faust2_dta_1832.xml")):
        raw = unicodedata.normalize(
            "NFC", (CORPUS / fname).read_text(encoding="utf-8"))
        flat = re.sub(r"<[^>]+>", " ", raw)
        flat = re.sub(r"\s+", " ", flat)
        for phrase in ["Verweile doch", "verweile doch",
                       "Ewig-Weibliche", "ſtets verneint",
                       "stets verneint", "Mehr Licht",
                       "Sie ist gerichtet", "iſt gerettet",
                       "ist gerettet"]:
            n = flat.count(phrase)
            if n:
                emit(f"  Faust {part} phrase {phrase!r} x{n}")
    out = "\n".join(lines) + "\n"
    (HERE / "pontifex_weighing_output.txt").write_text(
        out, encoding="utf-8")


if __name__ == "__main__":
    main()

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
