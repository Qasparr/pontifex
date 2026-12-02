#!/usr/bin/env python3
# ===========================================================================
# 93
# THE PRIME-MINUS-INDEX — PARITY OF THE INSTRUMENT AGAINST FIRST
# PRINCIPLES
# A Scientific Illuminist proving of the prime-minus-index build
# (pontifex/prime_minus_index.py): every number the John Daniel
# exhibit's caption spends — 541, 441, 21, 1301, 1089, 33, 5641,
# 4900, 70, 99551, 90000, 300, 1179, 199103, and the generator's
# seven values and indices — is recomputed here by a road that
# does not pass through the module's own functions. The sieve in
# this file is written separately. Primality for the identity
# check is by trial division, integer by integer. The square test
# is a binary search, not isqrt. The triangular indices are found
# by walking the triangular numbers up from T_0, not by the
# quadratic formula. The generator's identity is expanded with
# exact Fractions. Negative controls then prove the battery can
# fail: a shifted index is not a hit, the caption's 1179 is
# caught as wrong by this file's own count, and a corrupted
# generator coefficient breaks the triangular property at once.
#
# Built 2026-12-01 under the founder's order of 19:42 EST: the
# usual routine, run in synergy — the exhibit
# (research/found-exhibits/EXHIBIT-prime-minus-index-post.md) is
# the claim as delivered, this battery is the claim as runnable,
# and neither is dressed as the other.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Built I day of December, dies Martis, Sol in 9° 51' Sagittarius
# (249° 51' ecliptical), Luna in 19° 31' Virgo (169° 31'
# ecliptical), Moon 10 / Day 5 of 28, Anno V:xii e.n. (2026 e.v.)
# Method of Science, Aim of Religion.
#
# MECHANISM: every check appends (name, passed, got) to RESULTS
#   through check(); the summary line counts from RESULTS alone
#   and the process exits nonzero on any failure, so a green run
#   is a measurement, not a mood.
#
# DOCTRINE — SELECTION VS COMPLETENESS: the exhibit's table is a
#   selection, and a selection cannot be falsified by staring at
#   it. The battery therefore enumerates the FULL list of square
#   hits to the apex and beyond, and checks the exhibit's rows as
#   members of that list — present, correctly valued — while the
#   omissions are counted and named by the audit, not hidden.
# ===========================================================================

import math
import sys
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))  # the pontifex package

from pontifex.prime_minus_index import (
    conjunction_hits, difference, expected_square_hits,
    first_even_root, generator_row, is_sophie_germain, nth_prime,
    prime_minus_index_checks, prime_pi, square_hits,
    triangular_generator)

RESULTS = []


def check(name, passed, got):
    RESULTS.append((name, bool(passed), got))
    print(f"  [{'PASS' if passed else 'FAIL'}] {name} :: {got}")


# -- Independent roads, written in this file --------------------------------
def own_sieve(n):
    """A sieve written for this battery alone (Eratosthenes by
    odd-only marking — a different mechanism from the module's
    borrowed prime_polar sieve)."""
    flags = bytearray(b"\x01") * ((n + 1) // 2)
    flags[0] = 0
    i = 3
    while i * i <= n:
        if flags[i // 2]:
            step = i
            start = i * i // 2
            flags[start::step] = b"\x00" * len(flags[start::step])
        i += 2
    return [2] + [2 * i + 1 for i, v in enumerate(flags) if v and 2 * i + 1 <= n]


def own_is_prime(m):
    """Trial division, integer by integer — no sieve, no table."""
    if m < 2:
        return False
    d = 2
    while d * d <= m:
        if m % d == 0:
            return False
        d += 1 if d == 2 else 2
    return True


def own_is_square(x):
    """Square test by binary search for the root — no isqrt."""
    if x < 0:
        return (False, 0)
    lo, hi = 0, x
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if mid * mid <= x:
            lo = mid
        else:
            hi = mid - 1
    return (lo * lo == x, lo)


def own_triangular_index(x):
    """Triangular index by walking T_k up from T_0 — no formula."""
    k, t = 0, 0
    while t < x:
        k += 1
        t += k
    return k if t == x else None


OWN = own_sieve(1_300_000)  # covers p_100000 = 1299709


def own_p(n):
    return OWN[n - 1]


def own_pi(x):
    import bisect
    return bisect.bisect_right(OWN, x)


def main():
    print("THE PRIME-MINUS-INDEX PARITY BATTERY")
    print("Road A: this file's own sieve / trial division / binary search.")
    print("Road B: the module. Every check compares the two.\n")

    # 1. The sieve control: π(10000) is a known constant, 1229.
    check("control: own pi(10000) == 1229 and module agrees",
          own_pi(10000) == 1229 and prime_pi(10000) == 1229,
          (own_pi(10000), prime_pi(10000)))

    # 2. The landmark primes by both roads.
    check("p_100=541, p_212=1301, p_741=5641, p_9551=99551 (both roads)",
          (own_p(100), own_p(212), own_p(741), own_p(9551))
          == (nth_prime(100), nth_prime(212), nth_prime(741), nth_prime(9551))
          == (541, 1301, 5641, 99551),
          (own_p(100), own_p(212), own_p(741), own_p(9551)))

    # 3. The differences and their roots, square-tested by binary search.
    rows = []
    for n in (100, 212, 741, 9551):
        d = own_p(n) - n
        hit, r = own_is_square(d)
        rows.append((n, d, hit, r, difference(n) == d))
    check("differences 441=21^2, 1089=33^2, 4900=70^2, 90000=300^2",
          rows == [(100, 441, True, 21, True), (212, 1089, True, 33, True),
                   (741, 4900, True, 70, True), (9551, 90000, True, 300, True)],
          rows)

    # 4. The non-square table row: n=32, diff 99 = 3*33, not a square.
    d32 = own_p(32) - 32
    check("n=32 row: p=131, diff 99 = 3*33, not square (both roads)",
          own_p(32) == 131 and d32 == 99 == 3 * 33
          and not own_is_square(d32)[0] and difference(32) == 99,
          (own_p(32), d32))

    # 5. C0 by brute force: literally count non-primes below p_n.
    ok = True
    for n in (1, 2, 3, 12, 50, 100):
        p = own_p(n)
        counted = sum(1 for m in range(1, p) if not own_is_prime(m))
        if counted != p - n:
            ok = False
    check("C0 identity by brute-force count of non-primes below p_n",
          ok, ok)

    # 6. The caption's failing coordinate, caught by this file's
    #    own count: pi(9551) = 1183, and p_1179 = 9521.
    check("pi(9551) == 1183 by own sieve (caption's 1179 FAILS); p_1179 == 9521",
          own_pi(9551) == 1183 and prime_pi(9551) == 1183
          and own_p(1179) == 9521 and nth_prime(1179) == 9521,
          (own_pi(9551), own_p(1179)))

    # 7. Sophie Germain by trial division alone.
    check("99551 and 2*99551+1 = 199103 both prime by trial division",
          own_is_prime(99551) and own_is_prime(199103)
          and is_sophie_germain(99551),
          (own_is_prime(99551), own_is_prime(199103)))

    # 8. The generator's seven values, triangular indices found by walking.
    grows = [generator_row(n) for n in range(-3, 4)]
    walked = [own_triangular_index(g['value']) for g in grows]
    check("generator values 1081,465,105,1,153,561,1225; walked indices match",
          [g['value'] for g in grows] == [1081, 465, 105, 1, 153, 561, 1225]
          and walked == [46, 30, 14, 1, 17, 33, 49]
          and all(g['index_printed'] == w for g, w in zip(grows, walked)),
          walked)
    check("generator index sums: negative side 90, positive side (incl 0) 100",
          sum(walked[:3]) == 90 and sum(walked[3:]) == 100,
          (sum(walked[:3]), sum(walked[3:])))

    # 9. The generator identity by exact rational expansion:
    #    (16n+1)(16n+2)/2 expanded with Fractions == 128n^2+24n+1.
    ok = True
    for n in range(-10, 11):
        lhs = Fraction((16 * n + 1) * (16 * n + 2), 2)
        if lhs != triangular_generator(n):
            ok = False
    check("T_{16n+1} == 128n^2+24n+1 by exact Fraction expansion, n=-10..10",
          ok, ok)

    # 10. Completeness: the full hit list to the apex, enumerated
    #     by this file's own sieve and square test.
    own_hits = []
    for n in range(1, 9552):
        hit, r = own_is_square(OWN[n - 1] - n)
        if hit:
            own_hits.append((n, OWN[n - 1], OWN[n - 1] - n, r))
    mod_hits = square_hits(9551)
    check("full enumeration to 9551: 36 hits, module list == own list entire",
          len(own_hits) == 36 and mod_hits == own_hits,
          (len(own_hits), len(mod_hits)))
    check("the exhibit's named hits are all members of the full list",
          all(h in own_hits for h in
              [(1, 2, 1, 1), (2, 3, 1, 1), (12, 37, 25, 5),
               (100, 541, 441, 21), (212, 1301, 1089, 33),
               (741, 5641, 4900, 70), (9551, 99551, 90000, 300)]),
          "7 named, all present")
    check("first even root is n=741 (root 70) on the full list",
          next(h for h in own_hits if h[3] % 2 == 0) == (741, 5641, 4900, 70)
          and first_even_root(9551) == (741, 5641, 4900, 70),
          next(h for h in own_hits if h[3] % 2 == 0))

    # 11. The conjunction, independently: n prime (trial division),
    #     p_n Sophie Germain (trial division), square (binary search).
    own_conj = [(n, OWN[n - 1]) for n in range(1, 100001)
                if own_is_square(OWN[n - 1] - n)[0]
                and own_is_prime(n) and own_is_prime(OWN[n - 1])
                and own_is_prime(2 * OWN[n - 1] + 1)]
    check("conjunction to 100000: exactly n = 2, 4073, 9551, 70099 (both roads)",
          [c[0] for c in own_conj] == [2, 4073, 9551, 70099]
          and [c[0] for c in conjunction_hits(100_000)] == [2, 4073, 9551, 70099],
          [c[0] for c in own_conj])

    # 12. The base rate: observed vs the random-model expectation.
    exp = expected_square_hits(9551)
    check("base rate to 9551: observed 36 vs expected ~37.7 (within 10%)",
          abs(exp - 37.7) < 1.0 and abs(len(own_hits) - exp) / exp < 0.10,
          (len(own_hits), round(exp, 2)))

    # 13. NEGATIVE CONTROL — a shifted index is not a hit: the
    #     neighbours of the landmarks must NOT appear in the list.
    check("negative control: n = 99, 101, 211, 213, 740, 742, 9550, 9552 absent",
          all(n not in [h[0] for h in own_hits]
              for n in (99, 101, 211, 213, 740, 742, 9550, 9552)),
          "neighbours absent")

    # 14. NEGATIVE CONTROL — a corrupted generator (127n^2+24n+1)
    #     breaks the triangular property immediately.
    bad = [own_triangular_index(127 * n * n + 24 * n + 1) for n in range(0, 4)]
    check("negative control: corrupted coefficient 127 breaks triangularity",
          bad[1] is None or bad[2] is None or bad[3] is None, bad)

    # 15. The module's self-checks, required entire.
    self_checks = prime_minus_index_checks()
    check("module self-checks prime_minus_index_checks() all pass",
          all(p for _, p, _ in self_checks) and len(self_checks) == 8,
          [(n, p) for n, p, _ in self_checks])

    failed = [r for r in RESULTS if not r[1]]
    print(f"\nBATTERY: {len(RESULTS) - len(failed)}/{len(RESULTS)} PASS"
          + (f" — FAILURES: {[f[0] for f in failed]}" if failed else ""))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
