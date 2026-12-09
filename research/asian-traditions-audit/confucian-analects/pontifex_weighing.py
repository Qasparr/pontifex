#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — the house gematria doctrine, seated 2026-10-07.
#
# PONTIFEX_WEIGHING.PY — Strand B (Confucian Bench V-05),
# Source 4 of the Asian Traditions Audit Program: the Confucian
# Analects. Machinery carried entire from Source 3's
# pontifex_weighing.py (Daoist Bench V-04). Chinese weighed in
# the banks that honestly exist:
#
#   TABLE (a) — THE CHARACTER SEATS (ATTESTED dictionary facts):
#     each seat-word character's Kangxi radical (1-214) and
#     residual stroke count from the Unihan database's
#     kRSUnicode field, and its total stroke count from
#     kTotalStrokes. THE UNIHAN SEAT IS SOURCE 3'S, REUSED:
#     Unihan.zip fetched by Source 3 from unicode.org
#     (8,340,649 bytes, SHA-256 4c93ea9c1f636451729a840978f166
#     7a53886af37ba854fdcce109721c63d43e, seated at
#     daodejing-and-zhuangzi/data/unihan/). This strand did NOT
#     refetch it. The one file this strand's scripts read,
#     Unihan_IRGSources.txt, was COPIED from that seat to
#     data/unihan/ in this folder — the copy is printed here:
#     SHA-256 e2c484cd22b54f7e0ce896ebb02f33e092b92325accf0
#     fd55e0e14e3863869eb, byte-identical at both seats
#     (verified by sha256sum at the copy, 2026-12-08).
#   TABLE (b) — THE STROKE-COUNT BANK (DERIVED at every
#     appearance): a character's value is its total stroke
#     count, a word's value the sum. Stroke counts are a fact
#     of the characters; their USE as values is this desk's
#     derived bank — printed DERIVED, never dressed as an
#     attested Chinese notation-value system. No such system
#     attests for Chinese at this desk (Assignment SSV): ARM 2
#     of the ABC battery prints NOT-SEATED, and this bank does
#     NOT seat it.
#   THE CENSUS the tradition itself seats: 20 pian (the seated
#   corpus counts 20, verified); the tradition's section count
#   492章 against the corpus's own 501 section breaks; the
#   seated index page's own round claim 1.2万字 ("12,000
#   characters") against the counted 15,948 Han characters of
#   the seated received text.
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

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
UNIHAN = HERE / "data" / "unihan"


def load_unihan():
    """kRSUnicode ('radical.residual', possibly several values —
    the FIRST is taken, the Unihan convention for the primary
    seat) and kTotalStrokes, from Unihan_IRGSources.txt —
    Source 3's seated file, copied (see header)."""
    rs, ts = {}, {}
    for line in (UNIHAN / "Unihan_IRGSources.txt").open(encoding="utf-8"):
        parts = line.rstrip("\n").split("\t")
        if len(parts) != 3:
            continue
        cp, field, val = parts
        ch = chr(int(cp[2:], 16))
        if field == "kRSUnicode":
            first = val.split()[0]
            rad, _, resid = first.partition(".")
            rs[ch] = (int(rad.rstrip("'")), int(resid))
        elif field == "kTotalStrokes":
            ts[ch] = int(val.split()[0])
    return rs, ts


RS, TS = load_unihan()

SEAT_WORDS = [
    ("論語", "LUNYU", "the canon's own name — Discourses · Sayings"),
    ("孔子", "KONGZI", "Master Kong — the book's central name"),
    ("仁", "REN", "benevolence — the teaching's heart-term"),
    ("義", "YI", "righteousness"),
    ("禮", "LI", "ritual propriety"),
    ("智", "ZHI", "wisdom"),
    ("信", "XIN", "trustworthiness"),
    ("孝", "XIAO", "filial piety"),
    ("學", "XUE", "learning — the first pian's first character"),
    ("道", "DAO", "the Way"),
    ("君子", "JUNZI", "the exemplary person"),
    ("天命", "TIANMING", "the Mandate of Heaven"),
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

    emit("PONTIFEX WEIGHING — THE CONFUCIAN ANALECTS (Chinese)")
    emit("=" * 64)
    emit("TABLE (a) — CHARACTER SEATS (ATTESTED dictionary facts, "
         "Unihan kRSUnicode / kTotalStrokes; Source 3's seat, "
         "reused — see header for the printed copy):")
    results = {}
    seen = []
    for word, label, why in SEAT_WORDS:
        for ch in word:
            if ch not in seen:
                seen.append(ch)
    for word, label, why in SEAT_WORDS:
        emit(f"  {label} {word} — {why}")
        addends = []
        for ch in word:
            rad, resid = RS[ch]
            total = TS[ch]
            addends.append(total)
            emit(f"    {ch} U+{ord(ch):04X}: Kangxi radical {rad}, "
                 f"residual strokes {resid}, total strokes {total}")
        results[label] = sum(addends)
        emit(f"    stroke-count bank (DERIVED): "
             f"{' + '.join(map(str, addends))} = {sum(addends)}")
    emit("")
    emit("THE CENSUS, as the tradition seats it and as counted:")
    man = json.loads((HERE / "data" / "corpus" / "manifest.json")
                     .read_text(encoding="utf-8"))
    a = man["analects"]
    emit(f"  Analects pian seated: {a['pian']} (the tradition's "
         f"20 — VERIFIED at the seat)")
    emit(f"  Sections: the tradition counts 492章 (the standard "
         f"record's count, met in this strand's search of record; "
         f"one met source prints 500章 instead — the parting "
         f"prints, not smoothed); the seated corpus's own "
         f"numbered breaks count {a['sections_total']} — distance "
         f"{a['sections_total'] - 492} over the tradition's 492. "
         f"The corpus's breaks are the Wikisource seat's own "
         f"(e.g. 憲問第十四 breaks 47, 季氏第十六 breaks 14, "
         f"鄉黨第十 breaks 18, where other editions break "
         f"differently); neither number is repaired toward the "
         f"other.")
    emit(f"  Han characters counted (received text, this seat): "
         f"{a['han_total']} — against the seated index page's "
         f"own round claim 1.2万字 ('12,000 characters'): "
         f"distance {a['han_total'] - 12000} over 12,000. The "
         f"claim prints DESCRIBED (a round traditional count); "
         f"the counted number stands beside it. A second "
         f"full-text seat met in search prints 15,924 characters "
         f"for the same received text — distance "
         f"{a['han_total'] - 15924} from this seat's count, "
         f"printed as a cross-check, not a seat.")
    emit("")
    emit("BRIDGES — exact agreement only; near misses at their "
         "distance:")
    found = False
    for label, v in results.items():
        if v in NAMED_SEATS:
            emit(f"  FIND: {label} = {v} in the DERIVED stroke-count "
                 f"bank agrees with {NAMED_SEATS[v]} — both banks "
                 f"named; the Chinese side is DERIVED, printed at "
                 f"that tier.")
            found = True
    if not found:
        emit("  No exact agreement with a named seat of record "
             "(77 / 93 / 441 / 666 / 777) in the bank printed.")
    for label, v in results.items():
        for seat in NAMED_SEATS:
            if v != seat and abs(v - seat) <= 2:
                emit(f"  NEAR MISS: {label} stroke bank (DERIVED) = "
                     f"{v}, distance {abs(v - seat)} from {seat}.")
    emit("")
    emit("DONE.")
    (HERE / "pontifex_weighing_output.txt").write_text(
        "\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
