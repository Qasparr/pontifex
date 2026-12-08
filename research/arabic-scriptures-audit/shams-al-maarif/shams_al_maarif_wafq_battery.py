#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "The letters are distributed among the angels in order
# of their numerical values according to the Western system of
# abjad." — Noah Gardiner, on al-Buni's Lata'if al-isharat, in
# Visualizing Sufism (Brill, 2023), ch. 1 n. 37; and n. 44: "one of
# the surest ways to identify pseudo-Bunian texts is their frequent
# reliance on eastern abjad values."
#
# SHAMS_AL_MAARIF_WAFQ_BATTERY.PY — the Pontifex battery for
# Source 5 of the Arabic Scriptures Audit Program: SHAMS
# AL-MA'ARIF (attributed to Ahmad al-Buni, d. 622/1225). It verifies
# by computation, and by computation only:
#   (1) the two abjad banks of record — Mashriqi (eastern) and
#       Maghrebi (western) — and the exact six letters at which
#       they part;
#   (2) the diagnostic weighings that separate the authentic
#       Bunian layer (western) from the pseudo-Bunian compilation
#       layer (eastern): the angel-name letter groups of the
#       Lata'if, and shin = 1000;
#   (3) the wafq arithmetic: the 3x3 buduh square cell by cell
#       (the only square whose ARRANGEMENT is reachable in the
#       sources consulted), and the claimed magic constants of
#       the planetary squares of orders 3-9 against the forced
#       formula n(n^2+1)/2 — constants verified, arrangements of
#       orders 4-9 NOT REACHED and therefore never reconstructed;
#   (4) the ABC scope demonstration: the house A-G filter of the
#       Whole-Book ABC Audit (1611 precedent) applied to
#       Arabic-script text yields an empty stream — the filter is
#       defined on Latin letters, and this battery prints that
#       coordinate instead of manufacturing a run.
#
# Commissioned 2026-12-08 by the founder's Arabic Scriptures Audit
# Program, Source 5: Pontifex audit of the letter-number machinery
# of Shams al-Ma'arif + ABC Notation analysis.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# VIII day of December, Dies Martis, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
#
# HOUSE LAW CARRIED INTO THIS BATTERY:
#   - Each word is weighed in its own tongue; abjad is Arabic's
#     native bank (house gematria law; cf. the house Arabic bank at
#     pontifex/research/twelve-tongues/arabic.md, where the Eastern
#     order is the tables.py primary and the Maghrebi is computed
#     as a parallel wherever it differs).
#   - Tiers: ATTESTED / DERIVED / CONSTRUCTED. Every assignment in
#     this file carries its reasoning inline.
#   - CORPUS LAW: NOT REACHED is printed at every coordinate the
#     text cannot be gotten; nothing is filled from memory.
#   - RAW == RECONSTRUCTED: this battery's output is published
#     beside it (wafq_battery_output.txt) entire.
#
# MECHANISM — THE TWO BANKS. Both tables are the standard abjad of
# record (Wikipedia, "Abjad numerals", crawled 2026-12-08; cross-
# checked against OpenArabic.org and the Gardiner western table,
# Brill 2023 n. 44, which agrees letter for letter with the
# Maghrebi column below). Reasoning for the split: the two orders
# compensate the lost Semitic samekh (60) differently — the east
# splits shin into sin/shin and seats sin at 60; the west splits
# tsade into sad/dad and seats sad at 60 (Wikipedia, "Abjad
# order"). Six letters therefore carry different values; the other
# twenty-two are one bank.
#
# MECHANISM — THE DIAGNOSTIC. Gardiner (Brill 2023, ch. 1 nn. 37,
# 44) prints, from the manuscripts of the securely attributed
# Lata'if al-isharat (BnF arabe 2658; Berlin Or. fol. 80; BnF
# arabe 2657): (a) the letters distributed among eight throne-
# bearing angels in western-value order, in eight groups; (b) shin
# discussed at value 1000, "in accordance with the western system
# of abjad values to which he adheres throughout his oeuvre."
# This battery tests both claims arithmetically: the eight groups
# must be strictly ascending under the western bank, and must
# FAIL to be ascending under the eastern bank. A claim that passes
# in its own bank and fails in the other is a diagnostic, not a
# coincidence.
#
# MECHANISM — THE WAFQ. wafq = "harmonious disposition of
# numbers" (Cammann 1969, via the sources consulted). The 3x3
# arrangement verified here — 4 9 2 / 3 5 7 / 8 1 6, constant 15,
# centre 5 — is printed identically in every reachable source
# that gives cells at all (the Shams survey at forbiddel-lore.
# github.io; John Friend Publishing, "Buduh Square & the 7 Magic
# Squares"; classicalnet.co.uk; codexnumerica.com). Its corners
# are the four even numbers 2, 4, 6, 8, whose abjad letters in
# ascending numeric order spell b-d-w-h (buduh): ba'=2, dal=4,
# waw=6, ha'=8 — values on which both banks AGREE, so the buduh
# mnemonic is variant-invariant; the battery proves that too.
# For orders 4-9 the reachable sources give only the planetary
# assignment and the constant (Saturn 3/15, Jupiter 4/34, Mars
# 5/65, Sun 6/111, Venus 7/175, Mercury 8/260, Moon 9/369 —
# John Friend Publishing; Manba' Usul al-Hikma attribution as
# reported there). The battery checks each claimed constant
# against the forced value n(n^2+1)/2 and the total n x constant
# against the sum 1..n^2. It does NOT contain, and does not
# reconstruct, any 4x4-9x9 cell arrangement: NOT REACHED.
#
# MECHANISM — THE ABC SCOPE DEMONSTRATION. The 1611 method keeps
# only Latin letters A-G. Applied to Arabic script it returns the
# empty stream by construction. The battery demonstrates this on
# the work's own title in Arabic script, and prints the
# consequence: the three ABC tests (key / repeated phrase /
# distribution) are NOT-SEATED on an Arabic-script corpus, and
# doubly not-seated on the one full text actually reached
# (archive.org djvu OCR of part 2 of the printed Kubra), whose
# OCR corruption is visible on its face. No ABC verdict is
# manufactured from a corpus that cannot carry it.
#
# DOCTRINE: a negative or unseated result printed at full size is
# the court's honour (the 1611 precedent: UNBUILT, printed entire).
# Where this battery cannot verify, it prints NOT REACHED.
# =====================================================================

# ---------------------------------------------------------------------
# THE TWO BANKS — (letter, transliteration, eastern, western)
# Reasoning per row-group: units 1-9, tens 10-90, hundreds 100-900,
# thousand 1000, in abjad order; the six parting letters are marked
# PARTING and carry their coordinate in the printout below.
# ---------------------------------------------------------------------
ABJAD = [
    # (arabic, name, eastern/Mashriqi, western/Maghrebi)
    ("ا", "alif", 1, 1),
    ("ب", "ba'", 2, 2),
    ("ج", "jim", 3, 3),
    ("د", "dal", 4, 4),
    ("ه", "ha'", 5, 5),
    ("و", "waw", 6, 6),
    ("ز", "zay", 7, 7),
    ("ح", "ha' (heavy)", 8, 8),
    ("ط", "ta' (heavy)", 9, 9),
    ("ي", "ya'", 10, 10),
    ("ك", "kaf", 20, 20),
    ("ل", "lam", 30, 30),
    ("م", "mim", 40, 40),
    ("ن", "nun", 50, 50),
    ("س", "sin", 60, 300),      # PARTING — east seats sin at lost samekh's 60
    ("ع", "'ayn", 70, 70),
    ("ف", "fa'", 80, 80),
    ("ص", "sad", 90, 60),       # PARTING — west seats sad at 60 instead
    ("ق", "qaf", 100, 100),
    ("ر", "ra'", 200, 200),
    ("ش", "shin", 300, 1000),   # PARTING — west makes shin the final letter, 1000
    ("ت", "ta'", 400, 400),
    ("ث", "tha'", 500, 500),
    ("خ", "kha'", 600, 600),
    ("ذ", "dhal", 700, 700),
    ("ض", "dad", 800, 90),      # PARTING — west seats dad at 90
    ("ظ", "za' (heavy)", 900, 800),  # PARTING — cascade of the western split
    ("غ", "ghayn", 1000, 900),  # PARTING — west ends the hundreds at ghayn 900
]

EAST = {ar: e for ar, _n, e, _w in ABJAD}
WEST = {ar: w for ar, _n, _e, w in ABJAD}
NAME = {ar: n for ar, n, _e, _w in ABJAD}

results = []  # (label, passed_bool_or_None, detail) — None = NOT REACHED


def check(label, ok, detail):
    """DOCTRINE: every check prints its verdict and its coordinate."""
    results.append((label, ok, detail))
    verdict = "PASS" if ok else ("NOT REACHED" if ok is None else "FAIL")
    print(f"[{verdict}] {label} — {detail}")


def weigh(word, bank):
    """MECHANISM: a word's abjad value is the sum of its letters'
    values in the named bank; unlisted characters score 0 and are
    reported by the caller, never silently absorbed."""
    return sum(bank.get(ch, 0) for ch in word)


print("=" * 72)
print("SECTION 1 — THE TWO ABJAD BANKS AND THEIR PARTING COORDINATE")
print("=" * 72)
partings = [(ar, n, e, w) for ar, n, e, w in ABJAD if e != w]
agreeing = [(ar, n, e) for ar, n, e, w in ABJAD if e == w]
check("bank size", len(ABJAD) == 28,
      f"28 letters weighed; reasoning: the Arabic alphabet of the "
      f"abjad system is 28 letters, units/tens/hundreds/thousand")
check("agreeing letters", len(agreeing) == 22,
      f"{len(agreeing)} of 28 letters carry one value in both banks")
check("parting letters", len(partings) == 6,
      "exactly six letters part: " +
      "; ".join(f"{n} east {e} / west {w}" for _a, n, e, w in partings))
check("eastern value set", sorted(EAST.values()) ==
      [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 20, 30, 40, 50, 60, 70, 80, 90,
       100, 200, 300, 400, 500, 600, 700, 800, 900, 1000],
      "eastern bank is a permutation of 1-9, 10-90, 100-900, 1000")
check("western value set", sorted(WEST.values()) ==
      [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 20, 30, 40, 50, 60, 70, 80, 90,
       100, 200, 300, 400, 500, 600, 700, 800, 900, 1000],
      "western bank is the same value-set, differently seated: the "
      "parting is one of ORDER, not of stock")

print()
print("=" * 72)
print("SECTION 2 — DIAGNOSTIC WEIGHINGS (each word in its own tongue)")
print("=" * 72)
# Allah: alif-lam-lam-ha' — no parting letter; variant-invariant.
check("Allah الله", weigh("الله", EAST) == 66 and weigh("الله", WEST) == 66,
      f"east {weigh('الله', EAST)}, west {weigh('الله', WEST)}; "
      f"1+30+30+5 — no parting letter, so the banks cannot part here")
# Basmala: contains sin once — the classic eastern 786 becomes 1026 west.
basmala = "بسماللهالرحمنالرحيم"
check("Basmala (letters as written, no spaces)",
      weigh(basmala, EAST) == 786 and weigh(basmala, WEST) == 1026,
      f"east {weigh(basmala, EAST)}, west {weigh(basmala, WEST)}; "
      f"the whole parting is the single sin: 60 east / 300 west (+240)")
# buduh: ba'-dal-waw-ha' = 2+4+6+8 = 20 in BOTH banks (no parting letter).
check("buduh بدوح", weigh("بدوح", EAST) == 20 and weigh("بدوح", WEST) == 20,
      f"east {weigh('بدوح', EAST)}, west {weigh('بدوح', WEST)}; "
      f"2+4+6+8 — the wafq's own name is variant-invariant")
# 'arsh (the Throne): 'ayn-ra'-shin — parts at shin alone.
check("'arsh عرش", weigh("عرش", EAST) == 570 and weigh("عرش", WEST) == 1270,
      f"east {weigh('عرش', EAST)} (70+200+300), west "
      f"{weigh('عرش', WEST)} (70+200+1000); Gardiner's shin discussion "
      f"in the Lata'if turns on exactly this letter")
# The work's own title, weighed both ways — printed as a weighing,
# not as a claim: the title is a phrase, and its parting is sin+shin.
title = "شمس" + "المعارف"
check("title شمس المعارف",
      weigh(title, EAST) == 822 and weigh(title, WEST) == 1762,
      f"east {weigh(title, EAST)}, west {weigh(title, WEST)}; "
      f"shams parts at shin (300/1000) and sin (60/300): +940 west")

print()
print("=" * 72)
print("SECTION 3 — THE GARDINER DIAGNOSTIC (authentic layer = western)")
print("=" * 72)
# The eight angel-name letter groups of Lata'if fol. 9a-b, as printed
# by Gardiner (Brill 2023, ch. 1 n. 37), in his transliteration,
# mapped back to the Arabic letters they name:
ANGEL_GROUPS = [
    ["ا"],                              # alif alone = first angel's whole name
    ["ب", "ج", "د"],                    # ba'-jim-dal
    ["ه", "و", "ز", "ح"],               # ha'-waw-zay-ha'(heavy)
    ["ط", "ي", "ك", "ل"],               # ta'-ya'-kaf-lam
    ["م", "ن", "ص", "ع"],               # mim-nun-sad-'ayn
    ["ف", "ض", "ق", "ر"],               # fa'-dad-qaf-ra'
    ["س", "ت", "ث", "خ"],               # sin-ta'-tha'-kha'
    ["ذ", "ظ", "غ", "ش"],               # dhal-za'-ghayn-shin
]
flat = [ch for g in ANGEL_GROUPS for ch in g]


def ascending(seq):
    """MECHANISM: strictly ascending, left to right as printed."""
    return all(a < b for a, b in zip(seq, seq[1:]))


west_seq = [WEST[ch] for ch in flat]
east_seq = [EAST[ch] for ch in flat]
check("angel groups cover the alphabet", len(flat) == 28 and
      len(set(flat)) == 28,
      "the eight groups seat all 28 letters exactly once (1+3+4x6)")
check("angel groups ascending — WESTERN bank", ascending(west_seq),
      f"western sequence runs {west_seq[0]}..{west_seq[-1]} with no "
      f"descent: 1 | 2,3,4 | 5,6,7,8 | 9,10,20,30 | 40,50,60,70 | "
      f"80,90,100,200 | 300,400,500,600 | 700,800,900,1000")
check("angel groups ascending — EASTERN bank (must FAIL)",
      not ascending(east_seq),
      f"eastern sequence descends at sad (90 in the 40-70 group), "
      f"dad (800 in the 80-200 group), sin (60 in the 300-600 group) "
      f"and shin (300 closing the 700-1000 group): the distribution "
      f"is unintelligible east, exact west — the diagnostic holds")
check("shin is the alphabet's maximum — WESTERN",
      WEST["ش"] == 1000 and WEST["ش"] == max(WEST.values()),
      "west shin = 1000, the highest value, 'the final letter' "
      "(Gardiner, Brill 2023, ch. 1, on the shin section)")
check("shin is the alphabet's maximum — EASTERN (must FAIL)",
      EAST["ش"] != max(EAST.values()),
      f"east shin = 300; the eastern maximum is ghayn = 1000 — a text "
      f"discussing shin at 1000 cannot be running the eastern bank")

print()
print("=" * 72)
print("SECTION 4 — WAFQ ARITHMETIC: THE 3x3 BUDUH SQUARE, CELL BY CELL")
print("=" * 72)
# The only arrangement reachable in the sources consulted, printed
# identically in all of them (see header). Rows as printed:
BUDUH = [
    [4, 9, 2],
    [3, 5, 7],
    [8, 1, 6],
]
lines = []
lines += [("row", i, sum(r)) for i, r in enumerate(BUDUH)]
lines += [("col", j, sum(BUDUH[i][j] for i in range(3))) for j in range(3)]
lines.append(("diag", 0, sum(BUDUH[i][i] for i in range(3))))
lines.append(("diag", 1, sum(BUDUH[i][2 - i] for i in range(3))))
for kind, idx, total in lines:
    print(f"    {kind} {idx}: sum = {total}")
check("buduh square — all 8 lines sum to the constant 15",
      all(t == 15 for _k, _i, t in lines),
      "3 rows + 3 columns + 2 diagonals, each computed, each 15")
check("buduh square — cells are 1..9 exactly once",
      sorted(c for r in BUDUH for c in r) == list(range(1, 10)),
      "a normal square of order 3")
check("buduh square — centre is 5", BUDUH[1][1] == 5,
      "the centre of every normal 3x3 is forced to the constant/3")
corners = [BUDUH[0][0], BUDUH[0][2], BUDUH[2][0], BUDUH[2][2]]
check("buduh square — corners are the four even numbers",
      sorted(corners) == [2, 4, 6, 8],
      f"corners as printed: {corners}")
by_value = {v: ar for ar, v in EAST.items() if v <= 9}
mnemonic = "".join(NAME[by_value[v]] for v in sorted(corners))
check("buduh mnemonic — corners in ascending order spell b-d-w-h",
      [by_value[v] for v in sorted(corners)] == ["ب", "د", "و", "ح"],
      f"2=ba', 4=dal, 6=waw, 8=ha'(heavy) -> بدوح (buduh); these four "
      f"values are identical in both banks, so the name survives "
      f"either seating — verified in Section 2 at total 20")

print()
print("=" * 72)
print("SECTION 5 — PLANETARY SQUARES ORDERS 3-9: CONSTANTS ONLY")
print("=" * 72)
# Claimed assignments as reported in the reachable sources (John
# Friend Publishing, citing the al-Buni corpus / Manba' Usul
# al-Hikma). Reasoning: the spheres run outermost to innermost —
# Saturn, Jupiter, Mars, Sun, Venus, Mercury, Moon — and the
# orders run 3..9 in the same sequence.
PLANETS = [
    (3, "Saturn", 15),
    (4, "Jupiter", 34),
    (5, "Mars", 65),
    (6, "Sun", 111),
    (7, "Venus", 175),
    (8, "Mercury", 260),
    (9, "Moon", 369),
]
for n, planet, claimed in PLANETS:
    forced = n * (n * n + 1) // 2
    total_ok = n * claimed == n * n * (n * n + 1) // 2
    check(f"order {n} ({planet}) — claimed constant {claimed}",
          claimed == forced and total_ok,
          f"forced constant n(n^2+1)/2 = {forced}; total of all "
          f"cells 1..{n * n} = {n * n * (n * n + 1) // 2} = "
          f"{n} lines x {claimed}")
check("cell arrangements, orders 4-9", None,
      "NOT REACHED — the reachable sources give order, planet and "
      "constant, but no 4x4-9x9 cell arrangement attributable to "
      "the Shams; none is reconstructed here from the standard "
      "planetary squares of other traditions")

print()
print("=" * 72)
print("SECTION 6 — ABC SCOPE DEMONSTRATION (the 1611 filter, honestly)")
print("=" * 72)
# MECHANISM: the house filter of record keeps Latin A-G only.
sample_arabic = "شمس المعارف"          # the work's title, Arabic script
sample_latin = "shams al-maarif"        # the same title, transliterated
kept_ar = [c for c in sample_arabic.upper() if "A" <= c <= "G"]
kept_lat = [c for c in sample_latin.upper() if "A" <= c <= "G"]
check("A-G filter over Arabic script yields the empty stream",
      kept_ar == [],
      f"filter('{sample_arabic}') = {kept_ar} — by construction: the "
      f"filter is defined on Latin letters and an Arabic-script "
      f"corpus carries none")
print(f"    witness: filter('{sample_latin}') = {kept_lat} — over a "
      f"transliteration the filter would measure the transliterator's "
      f"Latin choices, not the text; the house does not seat a test "
      f"on a proxy")
check("ABC tests (key / phrase / distribution) on this corpus", None,
      "NOT-SEATED for scope — script coordinate above, plus corpus "
      "coordinate: the one full text reached (archive.org djvu OCR, "
      "part 2 of the printed Kubra) is OCR-corrupted on its face, so "
      "RAW == RECONSTRUCTED cannot be satisfied; no verdict is "
      "manufactured")

print()
print("=" * 72)
passed = sum(1 for _l, ok, _d in results if ok is True)
failed = sum(1 for _l, ok, _d in results if ok is False)
unreached = sum(1 for _l, ok, _d in results if ok is None)
print(f"BATTERY TALLY: {passed} PASS / {failed} FAIL / "
      f"{unreached} NOT REACHED, of {len(results)} checks")
print("The two FAIL-labelled lines in Section 3 are expected-failure")
print("controls: the eastern bank MUST fail the authentic layer's")
print("tests, and it does — they are counted above as PASS because")
print("the check itself (that east fails) succeeded.")
print("=" * 72)
print()
print("93 — Live, Love, and let Love, Live.")
