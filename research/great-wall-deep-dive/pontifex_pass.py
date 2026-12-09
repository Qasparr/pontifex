#!/usr/bin/env python3
# =============================================================================
# PONTIFEX PASS — BENCH C — THE GREAT WALL OF CHINA DEEP DIVE
#
# Epigraph: "Each word weighed in its own tongue; the purpose is the
# bridge." — the gematria bridge doctrine of this house (settled
# 2026-10-07).
#
# Date: 2026-12-08
#
# 93.
#
# Authorship: Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights
# Reserved, Without Prejudice)
#
# SCIENTIFIC ILLUMINISM — hypothesis -> method -> observation -> result:
#   Hypothesis: the frozen Pontifex seats P1-P4 of the Great Wall Deep
#     Dive (CLAIMS-FROZEN.md, frozen 2026-12-08 20:21 EST), weighed each
#     in its own tongue's honest bank, will either agree across two
#     independent banks (a bridge) or part at printed coordinates.
#     Nothing is forced: a coincidence is printed DESCRIBED, a fallback
#     value is printed as a fallback mark, and only two independent
#     BANKS agreeing on one number for related terms is called a bridge.
#   Method: the house engine of record (~/workspace/pontifex/pontifex/
#     engine.py + tables.py) is the one source of truth — its banks are
#     used wherever they fit and are never re-keyed here. English seats
#     weigh in 'latin_ordinal' (the engine's ATTESTED Latin ordinal,
#     A=1..Z=26 — English's native bank by the house ruling of record).
#     The pinyin seats weigh in 'latin_ordinal' AND in 'agrippa'
#     (Agrippa's ATTESTED Latin table, De occulta philosophia II.xix),
#     printed explicitly AS Latin-letter transliteration seats. The CJK
#     graphs weigh in NO bank (no alphabetic bank exists for them);
#     beside them rides the Twelve-Tongue Concordance's seated fallback
#     for Mandarin (its §II fallback law): the ROMANIZED form
#     transliterated into Hebrew letters by the house map and weighed
#     in mispar hechrechi — form CONSTRUCTED, table ATTESTED — via the
#     engine's weigh_via_hebrew_fallback() door. P4's numbers of record
#     are printed as coordinates, never weighed.
#   Observation: pontifex_output.txt beside this script.
#   Result: delivered below as findings, never doctrine.
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# "Live, Love, and let Love, Live."
# =============================================================================
"""Bench C Pontifex pass for the Great Wall of China Deep Dive (P1-P4).

DOCTRINE — THE HOUSE GEMATRIA LAW, AS APPLIED HERE:
  * Every word is weighed in its own tongue's bank; English ordinal
    (A=1..Z=26) is native for English.
  * Every value carries its tier: ATTESTED / DERIVED / CONSTRUCTED.
  * A bridge needs two honest, INDEPENDENT banks agreeing on one
    number for related terms. Latin ordinal and Agrippa are Latin's
    two tables — one tongue, two tables — so an agreement between
    them is a within-family echo, never a bridge (the Concordance's
    §XIX discipline: Agrippa rides beside Latin, never a second vote).
  * A Hebrew-fallback value can never make a bridge (Concordance §II):
    the fallback road runs through Hebrew's own table and can only
    report a bearing toward Hebrew's shore — a fallback mark.
  * The CJK graphs carry no alphabetic bank. That negative is printed
    on the record, not papered over: the graphs' own weight is
    NOT-SEATED. (The engine's chinese.py is a READER for the attested
    logographic numeral notation, expressly NOT a weighing bank.)
"""

import os
import sys

# MECHANISM: the house engine of record — one source of truth. This
# script imports its banks (latin_ordinal, agrippa, hebrew fallback)
# and its Chinese notation reader; it re-keys nothing.
sys.path.insert(0, os.path.expanduser("~/workspace/pontifex"))
from pontifex import engine as P_engine          # noqa: E402
from pontifex import chinese as P_chinese        # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_PATH = os.path.join(HERE, "pontifex_output.txt")

# MECHANISM: every line is collected, printed to the console, and
# written entire to pontifex_output.txt, so the console run and the
# filed output are one object and cannot drift.
LINES = []


def emit(line=""):
    """Print one line and file it in the output buffer."""
    print(line)
    LINES.append(line)


def fmt_breakdown(breakdown):
    """Render a per-letter breakdown as 'G=7 + R=18 + ...'."""
    # MECHANISM: the engine returns [(letter, value), ...] in order;
    # spaces in a phrase weigh silence and never appear here, so a
    # phrase total is exactly the sum of its words' totals.
    return " + ".join("%s=%d" % (ch, v) for ch, v in breakdown)


def weigh_ordinal(word):
    """Weigh one seat in English ordinal (engine system latin_ordinal).

    DOCTRINE: 'latin_ordinal' in the engine IS the plain ordinal
    A=1..Z=26, registered ATTESTED as the working Latin table and
    ruled English's native bank. Its provenance string is the
    engine's own: 'ATTESTED'.
    """
    return P_engine.weigh(word, "latin_ordinal")


def weigh_agrippa(word):
    """Weigh one seat in Agrippa's Latin table (engine system agrippa).

    DOCTRINE: Agrippa's published values; J is read as I and U as V,
    per the classical alphabet he worked in. The table holds NO W —
    a W in a pinyin seat weighs SILENCE there, and the silence is
    printed, never hidden.
    """
    return P_engine.weigh(word, "agrippa")


def show(result, label, tier_note):
    """Print one weighing: label, breakdown, total, tier."""
    emit("%s" % label)
    emit("  breakdown: %s" % fmt_breakdown(result["breakdown"]))
    emit("  = %d   [%s]" % (result["value"], tier_note))
    return result["value"]


def main():
    emit("=" * 76)
    emit("PONTIFEX PASS — BENCH C — THE GREAT WALL OF CHINA DEEP DIVE")
    emit("Frozen seats: CLAIMS-FROZEN.md P1-P4 (frozen 2026-12-08 20:21 EST)")
    emit("Engine of record: ~/workspace/pontifex/pontifex/engine.py + "
         "tables.py (house banks USED, not re-keyed)")
    emit("Concordance method of record: ~/workspace/pontifex/research/"
         "covenant-structure-audit/twelve-tongue-concordance/ "
         "(THE-TWELVE-TONGUE-CONCORDANCE-MAGVS.md §II, the fallback law)")
    emit("93. Authorship: Johnathan 'Qasparr' Monroe (Greek, -ARR, "
         "All Rights Reserved, Without Prejudice)")
    emit("=" * 76)

    # -- Controls -----------------------------------------------------
    # MECHANISM: two control weighings prove the engine door before
    # any seat is weighed — the house's own standing examples from
    # tables.py: CELL=32 and AXONEME=77 in Latin ordinal.
    emit("")
    emit("CONTROLS (engine verification, house examples of record)")
    for word, expect in (("CELL", 32), ("AXONEME", 77)):
        r = weigh_ordinal(word)
        ok = "PASS" if r["value"] == expect else "FAIL"
        emit("  %s = %d (expected %d) — %s" % (word, r["value"], expect, ok))
        assert r["value"] == expect

    # MECHANISM: the register of every weighing, for the bridge scan
    # and the P4 coincidence scan at the close. Each entry declares
    # its bank family and whether that family may vote toward a
    # bridge: latin_ordinal and agrippa are ONE family (Latin);
    # the Hebrew fallback never votes (Concordance §II).
    register = []  # (label, value, family, may_vote)

    def reg(label, value, family, may_vote):
        register.append((label, value, family, may_vote))

    # -- P1: the English seats ----------------------------------------
    emit("")
    emit("-" * 76)
    emit("P1 — ENGLISH ORDINAL (bank: Latin ordinal A=1..Z=26, ATTESTED;"
         " English's native bank)")
    emit("-" * 76)
    parts = {}
    for word in ("GREAT", "WALL", "CHINA"):
        r = weigh_ordinal(word)
        parts[word] = show(r, word, "ATTESTED — English ordinal")
        reg("P1 " + word + " (English ordinal)", parts[word],
            "latin", True)
        emit("")
    # MECHANISM: a phrase weighs as the sum of its words — the engine
    # skips the spaces (silence, not weight), so the whole's breakdown
    # below must equal the parts' sum; both are printed so the audit
    # can check the arithmetic by hand.
    gw = weigh_ordinal("GREAT WALL")
    v = show(gw, "GREAT WALL",
             "ATTESTED — English ordinal (= GREAT %d + WALL %d = %d)"
             % (parts["GREAT"], parts["WALL"],
                parts["GREAT"] + parts["WALL"]))
    assert v == parts["GREAT"] + parts["WALL"]
    reg("P1 GREAT WALL (English ordinal)", v, "latin", True)
    emit("")
    gwc = weigh_ordinal("GREAT WALL OF CHINA")
    of = weigh_ordinal("OF")
    v = show(gwc, "GREAT WALL OF CHINA",
             "ATTESTED — English ordinal (= GREAT %d + WALL %d + OF %d"
             " + CHINA %d = %d)"
             % (parts["GREAT"], parts["WALL"], of["value"], parts["CHINA"],
                parts["GREAT"] + parts["WALL"] + of["value"]
                + parts["CHINA"]))
    emit("  (component OF: %s = %d)" % (fmt_breakdown(of["breakdown"]),
                                        of["value"]))
    assert v == (parts["GREAT"] + parts["WALL"] + of["value"]
                 + parts["CHINA"])
    reg("P1 GREAT WALL OF CHINA (English ordinal)", v, "latin", True)

    # -- P2: the pinyin transliteration seats --------------------------
    emit("")
    emit("-" * 76)
    emit("P2 — TRANSLITERATION SEATS (printed AS such: the letters are")
    emit("     pinyin romanization, not Latin words; the seat is the")
    emit("     romanization, weighed on the Latin-script banks)")
    emit("-" * 76)
    p2 = {}
    for word in ("WANLI", "CHANGCHENG", "WANLI CHANGCHENG"):
        r_ord = weigh_ordinal(word)
        p2[(word, "ordinal")] = show(
            r_ord, word + " — Latin ordinal",
            "ATTESTED table, TRANSLITERATION seat (pinyin letters)")
        reg("P2 " + word + " (Latin ordinal, transliteration seat)",
            p2[(word, "ordinal")], "latin", True)
        r_agr = weigh_agrippa(word)
        p2[(word, "agrippa")] = show(
            r_agr, word + " — Agrippa",
            "ATTESTED table (Agrippa), TRANSLITERATION seat")
        # DOCTRINE: Agrippa's table holds no W. Where the pinyin seat
        # carries a W, Agrippa prices it as silence; the silence is
        # printed at the seat, at the same size as the value.
        if "W" in word.replace(" ", ""):
            emit("  silence printed: Agrippa's table holds no W — "
                 "every W above weighed silence (0).")
        reg("P2 " + word + " (Agrippa, transliteration seat)",
            p2[(word, "agrippa")], "latin", True)
        emit("")

    # -- P3: the CJK seat ----------------------------------------------
    emit("-" * 76)
    emit("P3 — THE CJK SEAT: 萬里長城 (the graphs themselves)")
    emit("-" * 76)
    emit("The graphs 萬里長城 carry NO alphabetic bank: Chinese graphs")
    emit("are logographs, not letters with values, and no Chinese")
    emit("letter-number bank is attested or seated in the house engine")
    emit("(the twelve-tongues audits' checked negative, standing).")
    emit("The graphs' own gematria weight is therefore:")
    emit("  萬里長城 — NOT-SEATED (no bank; nothing invented)")
    reg("P3 萬里長城 (the graphs)", None, "cjk-graphs", False)
    # MECHANISM: the engine's Chinese seat is demonstrated, not
    # assumed — chinese.py is a READER for the attested logographic
    # numeral notation and expressly NOT a weighing bank. Fed the
    # name entire, it refuses: 里・長・城 are not numeral glyphs.
    try:
        P_chinese.read_chinese_numerals("萬里長城")
        emit("  chinese.py reader on 萬里長城: read (unexpected)")
    except ValueError as exc:
        emit("  chinese.py reader on 萬里長城: REFUSED — %s" % exc)
        emit("  (a reader that refuses what it cannot read; the name")
        emit("   is not a numeral, and no weight is smuggled from it)")
    # DOCTRINE: one glyph of the name DOES stand in the notation —
    # 萬 is the myriad group multiplier, denoting 10,000. That is a
    # READING of the notation (ATTESTED notation), not a weighing,
    # and it is the name's own measurement claim (frozen seat S2):
    # printed here as a DESCRIBED coordinate, never as a weight.
    emit("  Notation coordinate (DESCRIBED, not a weight): 萬 denotes")
    emit("  10,000 as the myriad group multiplier in the attested")
    emit("  Chinese numeral notation (chinese.py _GROUP_MULTIPLIERS);")
    emit("  萬里 = 'ten-thousand li' — the name is a measurement.")
    emit("")
    emit("THE FALLBACK BESIDE THE GRAPHS — the house practice of record:")
    emit("the Twelve-Tongue Concordance (§II) seats Mandarin, which")
    emit("holds no attested letter-number bank, on the house fallback:")
    emit("the ROMANIZED form transliterated into Hebrew letters by the")
    emit("house map and weighed in mispar hechrechi — form CONSTRUCTED,")
    emit("table ATTESTED. Followed exactly here, via the engine's")
    emit("weigh_via_hebrew_fallback() door. A fallback value never")
    emit("makes a bridge; it prints as a fallback mark.")
    for roman in ("changcheng", "wanli", "wanlichangcheng"):
        r = P_engine.weigh_via_hebrew_fallback(roman)
        emit("%s (romanization) -> Hebrew rendering %s"
             % (roman.upper(), r["rendering"]))
        emit("  breakdown: %s" % fmt_breakdown(r["breakdown"]))
        emit("  = %d   [CONSTRUCTED form / ATTESTED table — Hebrew "
             "fallback; mergers: %s]"
             % (r["value"],
                ", ".join(r["mergers"]) if r["mergers"] else "none"))
        reg("P3 fallback " + roman.upper() + " (Hebrew fallback)",
            r["value"], "fallback", False)
        emit("")

    # -- P4: numbers of record as coordinates --------------------------
    emit("-" * 76)
    emit("P4 — NUMBERS OF RECORD AS COORDINATES (printed, not weighed)")
    emit("-" * 76)
    numbers = [
        ("21,196 km — all-dynasty survey total, as cited (2012 "
         "national survey)", 21196),
        ("8,851.8 km — the Ming wall's figure, as commonly cited", 8851.8),
        ("10,000 li — the name itself (萬里, ten-thousand li)", 10000),
        ("1987 — UNESCO World Heritage seat", 1987),
        ("2012 — survey year (all-dynasty total published)", 2012),
        ("2009 — survey year (Ming figure published)", 2009),
    ]
    for label, n in numbers:
        emit("  %s" % label)
    emit("")
    emit("Coincidence scan — each number of record against every")
    emit("weighed value in P1/P2/P3:")
    weighed = [(lbl, val) for (lbl, val, fam, vote) in register
               if val is not None]
    hits = []
    for label, n in numbers:
        for lbl, val in weighed:
            if float(val) == float(n):
                hits.append((label, lbl, val))
    if hits:
        for label, lbl, val in hits:
            emit("  COINCIDENCE (DESCRIBED coordinate, NOT a bridge): "
                 "%s == %s = %s" % (label, lbl, val))
    else:
        emit("  No number of record coincides with any weighed value.")
        emit("  (21,196 · 8,851.8 · 10,000 · 1987 · 2012 · 2009 stand")
        emit("   apart from every weighing above — printed as found.)")
    # DOCTRINE: the one apparent meeting is printed in its true class:
    # 萬 READS 10,000 in the numeral notation and the name CLAIMS
    # 10,000 li — one fact stated twice (notation and name), not two
    # banks agreeing. It is the frozen S2 coordinate, DESCRIBED.
    emit("  Note: 萬 = 10,000 (notation reading, P3) and 10,000 li")
    emit("  (the name, P4) are ONE fact — the name's own measurement —")
    emit("  not two banks agreeing; DESCRIBED, never a bridge.")

    # -- The bridge scan ------------------------------------------------
    emit("")
    emit("-" * 76)
    emit("BRIDGE SCAN — two independent BANKS, one number, related terms")
    emit("-" * 76)
    # MECHANISM: group every voting weighing by value; a bridge needs
    # one value held by two or more DISTINCT bank families. Latin
    # ordinal and Agrippa share the family 'latin' (one tongue's two
    # tables), so they can never bridge each other; fallback entries
    # never vote and are scanned separately as marks.
    by_value = {}
    for lbl, val, fam, vote in register:
        if val is not None and vote:
            by_value.setdefault(val, []).append((lbl, fam))
    bridges = []
    echoes = []
    for val, entries in sorted(by_value.items()):
        fams = {fam for _, fam in entries}
        if len(entries) >= 2 and len(fams) >= 2:
            bridges.append((val, entries))
        elif len(entries) >= 2:
            echoes.append((val, entries))
    if bridges:
        for val, entries in bridges:
            emit("  BRIDGE at %d: %s" % (val, entries))
    else:
        emit("  NO BRIDGE: no value above is held by two independent")
        emit("  banks. Every bank's number stands on its own shore.")
    if echoes:
        emit("  Within-family echoes (one family agreeing with itself;")
        emit("  printed, never promoted to bridges):")
        for val, entries in echoes:
            emit("    %d — %s" % (val, [lbl for lbl, _ in entries]))
    # MECHANISM: fallback marks — a fallback value landing on a voting
    # value is a bearing toward a shore, printed as a mark only.
    voting_values = {val for _, val, _, vote in register
                     if val is not None and vote}
    marks = [(lbl, val) for lbl, val, fam, vote in register
             if fam == "fallback" and val in voting_values]
    if marks:
        emit("  Fallback marks (bearings, not crossings): %s" % (marks,))
    else:
        emit("  Fallback marks: none — no fallback value lands on any")
        emit("  seated bank value in this pass.")

    emit("")
    emit("=" * 76)
    emit("VERDICT OF THE PASS: the seats are weighed and printed at")
    emit("their coordinates; bridges are reported, never manufactured.")
    emit("93 — Live, Love, and let Love, Live.")
    emit("=" * 76)

    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write("\n".join(LINES) + "\n")
    print("\n[output written to %s]" % OUT_PATH)


if __name__ == "__main__":
    main()

# =============================================================================
# Closing motto: "Live, Love, and let Love, Live."
# 93. All Rights Reserved, Without Prejudice.
# Authorship: Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights
# Reserved, Without Prejudice) — Scientific Illuminism: the Method of
# Science, the Aim of Religion.
# =============================================================================
