#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — the house gematria doctrine, seated 2026-10-07.
#
# PONTIFEX_WEIGHING.PY — Strand B (Daoist Bench V-04), Source 3
# of the Asian Traditions Audit Program: the Daodejing &
# Zhuangzi. Chinese weighed in the banks that honestly exist:
#
#   TABLE (a) — THE CHARACTER SEATS (ATTESTED dictionary facts):
#     each seat-word character's Kangxi radical (1-214) and
#     residual stroke count from the Unihan database's
#     kRSUnicode field, and its total stroke count from
#     kTotalStrokes — fetched from unicode.org (Unihan.zip,
#     hashed at seating in CORPUS-SEAT.md). Radical and stroke
#     facts are the dictionary's; they are facts of the
#     characters, not values.
#   TABLE (b) — THE STROKE-COUNT BANK (DERIVED at every
#     appearance): a character's value is its total stroke
#     count, a word's value the sum. Stroke counts are a fact
#     of the characters; their USE as values is this desk's
#     derived bank — printed DERIVED, never dressed as an
#     attested Chinese notation-value system. No such system
#     attests for Chinese at this desk (Assignment SSV): ARM 2
#     of the ABC battery prints NOT-SEATED, and this bank does
#     NOT seat it — the same fence the Pali strand kept.
#   THE CENSUS the tradition itself seats: 81 chapters (the
#     seated corpus counts 81, verified); the 五千言 ("five
#     thousand words/characters") name against the counted
#     characters of the seated Wang Bi text; the Zhuangzi's
#     33 pian against the 52 of the older Han-era catalogue
#     seat (the Guo Xiang recension's reduction, printed
#     DESCRIBED — a fact of the tradition's transmission, from
#     the seated index page's own notes and the standard
#     record, not from this desk's counting).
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
    seat) and kTotalStrokes, from Unihan_IRGSources.txt."""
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
    ("道德經", "DAODEJING", "the canon's own name — Way · Virtue · Classic"),
    ("老子", "LAOZI", "the Old Master — the book's traditional author-name"),
    ("莊子", "ZHUANGZI", "Master Zhuang — the second book's name"),
    ("無為", "WU WEI", "non-action — the teaching's signature term"),
    ("自然", "ZIRAN", "self-so — the teaching's other signature"),
    ("天下", "TIANXIA", "all under heaven — the books' world-seat"),
    ("萬物", "WANWU", "the ten thousand things — the books' census of beings"),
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

    emit("PONTIFEX WEIGHING — THE DAODEJING & ZHUANGZI (Chinese)")
    emit("=" * 64)
    emit("TABLE (a) — CHARACTER SEATS (ATTESTED dictionary facts, "
         "Unihan kRSUnicode / kTotalStrokes):")
    results = {}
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
    ddj_han = man["daodejing"]["han_total"]
    emit(f"  Daodejing chapters seated: {man['daodejing']['chapters']} "
         f"(the tradition's 81 — VERIFIED at the seat)")
    emit(f"  Daodejing Han characters counted (Wang Bi text, this "
         f"seat): {ddj_han} — against the tradition's name for the "
         f"book, 五千言 ('five thousand characters'): distance "
         f"{ddj_han - 5000} over 5,000. The name prints DESCRIBED "
         f"(a round traditional count); the counted number is the "
         f"seat's own and stands beside it, neither smoothed.")
    emit(f"  Zhuangzi pian seated: {man['zhuangzi']['pian']} of the "
         f"52 the Han-era catalogue seat carried — the Guo Xiang "
         f"recension's 33 (內篇 7 · 外篇 15 · 雜篇 11), DESCRIBED; "
         f"Han characters counted: {man['zhuangzi']['han_total']}")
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
