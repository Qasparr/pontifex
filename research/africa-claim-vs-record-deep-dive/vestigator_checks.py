#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Method of Science, Aim of Religion."
# VESTIGATOR_CHECKS.PY -- recompute every number seated in the
# Wells/TABVLA/VESTIGATOR annex to the Africa Claim-vs-Record Deep
# Dive: the eight-source Africa leg tallies, verdict percentages,
# the HEREKALI = TAMBUKA = 69 ordinal seat, CORPVS = 93, and the
# BABALON 47 / 156 seats in their own banks. Refuse on parting.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism -- Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
# =====================================================================
"""MECHANISM: tallies re-summed source by source from the eight
MAGVS-AUDIT.md tally lines of record; percentages recomputed from
the recomputed totals, never copied; ordinal and isopsephy values
re-summed letter by letter in their own banks.
DOCTRINE: PONTIFEX over every number -- a claim about the record
must itself survive the record. Each seat carries its expectation
so each seat can fail; the script exits nonzero on any FAIL, and
no 93 and no 156 is manufactured: both are computed or refused."""

# ---------------------------------------------------------------------
# MECHANISM: the tally of record, transcribed once from each source's
# MAGVS-AUDIT.md section I (africa-traditions-audit/<source>/).
# DOCTRINE: transcription is apparatus; the arithmetic below is the
# court. If a source tally is ever re-seated, this table is the one
# coordinate to re-transcribe and re-run.
# Columns: (source, VERIFIED, PARTED, DESCRIBED, NOT-SEATED, FAILS)
SOURCES = [
    ("S1 Egyptian and Coptic",        20,  8, 1, 1, 6),
    ("S2 Ge'ez Henok/Kebra Nagast",   12, 13, 3, 1, 7),
    ("S3 Tifinagh and Amazigh",       19, 11, 1, 0, 5),
    ("S4 Yoruba Ifa",                 19, 11, 4, 1, 1),
    ("S5 Mande Sunjata and Dan",      15, 11, 1, 3, 6),
    ("S6 Hausa and Igbo",             26,  6, 0, 2, 2),
    ("S7 Swahili Tambuka/Inkishafi",  20, 11, 2, 1, 2),
    ("S8 Click and Phonation",        18,  7, 1, 3, 3),
]
# MECHANISM: expected per-source claim counts (S8 froze 32, the rest 36).
EXPECTED_N = [36, 36, 36, 36, 36, 36, 36, 32]

CHECKS = []


def check(name, got, want):
    # MECHANISM: one seat, one expectation, printed either way.
    # DOCTRINE: a gate without its proof is a claim; a check without
    # its expectation cannot fail and therefore proves nothing.
    ok = got == want
    CHECKS.append((name, got, want, ok))
    print(f"{'PASS' if ok else 'FAIL'} {name}: {got} (want {want})")


def ordinal(word):
    # MECHANISM: English ordinal bank, A=1..Z=26, native for English;
    # bridge-CONSTRUCTED when laid over a transliterated foreign name,
    # and printed as such in the annex wherever that is the case.
    return sum(ord(c) - 64 for c in word if "A" <= c <= "Z")


# Greek isopsephy bank for the BABALON 156 seat (its own tongue's bank,
# per gematria bridge doctrine: each word weighed in its own tongue).
GREEK = {"Α": 1, "Β": 2, "Γ": 3, "Δ": 4, "Ε": 5, "Ζ": 7, "Η": 8,
         "Θ": 9, "Ι": 10, "Κ": 20, "Λ": 30, "Μ": 40, "Ν": 50,
         "Ξ": 60, "Ο": 70, "Π": 80, "Ρ": 100, "Σ": 200, "Τ": 300,
         "Υ": 400, "Φ": 500, "Χ": 600, "Ψ": 700, "Ω": 800}


def isopsephy(word):
    # MECHANISM: sum of seated Greek letter values, nothing else.
    return sum(GREEK[c] for c in word)


# --- Seat 1: every source row sums to its frozen claim count ---------
for (name, v, p, d, ns, f), want_n in zip(SOURCES, EXPECTED_N):
    check(f"row sum {name}", v + p + d + ns + f, want_n)

# --- Seat 2: column totals recomputed, then the leg entire -----------
totals = [sum(row[i] for row in SOURCES) for i in range(1, 6)]
labels = ["VERIFIED", "PARTED", "DESCRIBED", "NOT-SEATED", "FAILS"]
for label, got, want in zip(labels, totals, [149, 78, 13, 12, 32]):
    check(f"Africa leg {label}", got, want)
leg_n = sum(totals)
check("Africa leg claims entire", leg_n, 284)
check("Africa leg = 7x36 + 32", 7 * 36 + 32, leg_n)

# --- Seat 3: percentages recomputed from the recomputed totals -------
# MECHANISM: round-half-even at two decimals, Python round(); the
# annex prints exactly these strings so print and run cannot part.
for label, total, want in zip(labels, totals,
                              [52.46, 27.46, 4.58, 4.23, 11.27]):
    check(f"percent {label}", round(100.0 * total / leg_n, 2), want)
check("percent column sums (rounded)",
      round(sum(round(100.0 * t / leg_n, 2) for t in totals), 2), 100.0)
check("VERIFIED+PARTED share %",
      round(100.0 * (totals[0] + totals[1]) / leg_n, 2), 79.93)

# --- Seat 4: per-source VERIFIED rates (the spread is a finding) -----
rates = {row[0]: round(100.0 * row[1] / sum(row[1:]), 2)
         for row in SOURCES}
for name, rate in rates.items():
    print(f"     rate VERIFIED {name}: {rate}%")
check("highest VERIFIED rate is S6 Hausa/Igbo",
      max(rates, key=rates.get), "S6 Hausa and Igbo")
check("lowest VERIFIED rate is S2 Ge'ez",
      min(rates, key=rates.get), "S2 Ge'ez Henok/Kebra Nagast")
check("S6 VERIFIED rate %", rates["S6 Hausa and Igbo"], 72.22)
check("S2 VERIFIED rate %", rates["S2 Ge'ez Henok/Kebra Nagast"], 33.33)

# --- Seat 5: circuit context (prior legs as chartered/recorded) ------
# MECHANISM: Asia 296 and Europe 288 from the Africa PROGRAM-CHARTER;
# circuit entire 1,726 (V872 P540 D130 NS49 F135) from the house
# record of the completed world circuit. Africa's share recomputed.
check("circuit tally sums", 872 + 540 + 130 + 49 + 135, 1726)
check("Africa share of circuit %", round(100.0 * leg_n / 1726, 2), 16.45)
check("Asia+Europe+Africa claims", 296 + 288 + leg_n, 868)

# --- Seat 6: the weighing seats ---------------------------------------
# DOCTRINE: HEREKALI and TAMBUKA are transliterations; the English
# ordinal bank over them is bridge-CONSTRUCTED, a rhyme seated as a
# rhyme. CORPVS is Latin in inscriptional dress weighed in the
# ordinal bank, as seated in the psychic-healing MAGVS. BABALON is
# weighed twice, each time in a named bank: ordinal 47 (house seat),
# Greek isopsephy 156 (the Thelemic record's seat). No bank is
# silently swapped to reach a wanted number.
check("ordinal HEREKALI", ordinal("HEREKALI"), 69)
check("ordinal TAMBUKA", ordinal("TAMBUKA"), 69)
check("HEREKALI = TAMBUKA", ordinal("HEREKALI"), ordinal("TAMBUKA"))
check("ordinal CORPVS", ordinal("CORPVS"), 93)
check("ordinal CORPUS (undressed)", ordinal("CORPUS"), 92)
check("ordinal BABALON", ordinal("BABALON"), 47)
check("isopsephy ΒΑΒΑΛΟΝ", isopsephy("ΒΑΒΑΛΟΝ"), 156)
check("BABALON banks part by", 156 - 47, 109)
# MECHANISM: letter-by-letter printout, so the sums can be audited
# by eye against the annex TABVLA without trusting this script.
for word in ("HEREKALI", "TAMBUKA", "CORPVS", "BABALON"):
    parts = "+".join(f"{c}{ord(c) - 64}" for c in word)
    print(f"     {word} = {parts} = {ordinal(word)}")
print("     ΒΑΒΑΛΟΝ = Β2+Α1+Β2+Α1+Λ30+Ο70+Ν50 = "
      f"{isopsephy('ΒΑΒΑΛΟΝ')}")

# --- Seat 7: Ifa architecture beside the dial (correspondence) -------
# MECHANISM: 16 principal Meji squared; arithmetic only. DOCTRINE:
# the correspondence to house dial mathematics is printed as
# correspondence in the annex, never upgraded by this equality.
check("Ifa Odu 16x16", 16 * 16, 256)
check("Ifa 16 Meji + 240 Amulu", 16 + 240, 256)

passed = sum(1 for c in CHECKS if c[3])
print(f"VESTIGATOR {passed}/{len(CHECKS)}")
assert passed == len(CHECKS), "VESTIGATOR PARTED -- issuance refused"

# Closing motto, as seated: Method of Science. Aim of Religion.
# 93 -- Live, Love, and let Love, Live.
