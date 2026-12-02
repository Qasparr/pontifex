#!/usr/bin/env python3
# =============================================================================
# PONTIFEX — prime_minus_index.py — the prime-minus-index instrument
# v0.1.0 "The Apex, Weighed"
#
# Epigraph: "take any prime number p_n and subtract its index n,
# and you get the exact count of non-primes sitting below it."
# — the caption of John Daniel's post "PRIME MINUS INDEX:
#   THE 99551 APEX" (Facebook group post, 2026-12-01), the found
#   exhibit this instrument audits and answers; the exhibit's
#   source link is its credit. The sentence is an identity, and
#   §DOCTRINE below prints the one line that proves it — the
#   exhibit's interest is not the identity but where the
#   difference locks onto a perfect square.
#
# Thelemic date: Sol in 9° 51′ Sagittarius (249° 51′ ecliptical),
# Luna in 19° 31′ Virgo (169° 31′ ecliptical), dies Martis,
# Moon 10 / Day 5 of 28, Anno V:xii e.n. (2026-12-01)
#
# 93.
#
# Authorship: Johnathan 'Qasparr' (Κασπάρρ) Monroe,
# Keeper of the Secret Treasure.
# Built under the founder's order of 2026-12-01 19:42 EST: the
# usual routine — analyze the exhibit, and use what is useful
# across the projects in synergy. The doctrine is the author's;
# the mechanisms are not.
#
# SCIENTIFIC ILLUMINISM — hypothesis → method → observation → result:
#   Hypothesis: that the exhibit's landmarks (441 = 21²,
#     1089 = 33², 4900 = 70², 90000 = 300²) recompute exactly,
#     that its table is a SELECTION from a longer list of square
#     hits whose frequency a random model predicts, and that its
#     triangular generator is a reparametrization whose mechanism
#     can be exposed in one line of algebra.
#   Method: sieve, don't trust — every prime, index, square, and
#     triangular number below is recomputed from a sieve written
#     out in this file's sibling (prime_polar.primes_upto), and
#     the completeness enumeration runs to n = 100,000, ten times
#     past the exhibit's apex.
#   Observation: the exhibit's arithmetic verifies at every
#     coordinate but one — π(9551) is 1183, not the caption's
#     1179 — and the full enumeration finds 36 square hits to the
#     apex where the caption names 7, at a frequency the random
#     model predicts almost exactly (36 observed, 37.7 expected).
#     The apex's genuine distinction is narrower and stronger
#     than frequency: the conjunction prime-index + Sophie
#     Germain + square difference occurs at only three n up to
#     the apex itself (2, 4073, 9551), and a fourth at n = 70099
#     in the enumeration to 100,000. (The desk's first scratch
#     count missed 70099 through a sieve-bound slip in a
#     throwaway script; the parity battery's trial-division road
#     caught it, and the correction stands here in the open —
#     that catch is the battery's purpose.)
#   Result: the instrument below; the audit stands at
#     research/prime-minus-index/THE-PRIME-MINUS-INDEX-AUDIT.md.
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# "Live, Love, and let Love, Live."
# =============================================================================

"""The prime-minus-index instrument.

DOCTRINE: for the n-th prime p_n, the difference d_n = p_n − n
counts the non-primes below p_n — not by observation but by
arithmetic: the integers below p_n number p_n − 1, of which
exactly n − 1 are prime (p_n itself is the n-th), so the
non-primes below number (p_n − 1) − (n − 1) = p_n − n. The
identity is trivial and is printed as trivial. What is NOT
trivial is the difference's itinerary: d_n grows roughly like
n log n, wandering past the perfect squares, and occasionally
landing exactly on one. This instrument enumerates those
landings completely to a stated bound, tests the exhibit's
named landmarks against the full list, prices the landings
against a random-model base rate, and exposes the exhibit's
triangular generator for what it is: the triangular numbers
themselves, read at indices 16n + 1.
"""

import math

from .prime_polar import primes_upto

# -- The prime table, grown on demand ----------------------------------------
_PRIMES = []
_SIEVED_TO = 0


def _ensure(n):
    """Grow the cached prime table until it holds at least the
    first n primes. MECHANISM: the sieve bound is Rosser's
    theorem — for n ≥ 6, p_n < n(ln n + ln ln n) — with a small
    additive margin; the table is then cut to the sieve's full
    yield, so prime_pi stays exact for every x under the bound,
    not merely for the n that prompted the growth."""
    global _PRIMES, _SIEVED_TO
    if len(_PRIMES) >= n:
        return
    if n < 6:
        bound = 16
    else:
        bound = int(n * (math.log(n) + math.log(math.log(n)))) + 10
    if bound <= _SIEVED_TO:
        bound = _SIEVED_TO * 2 + 16
    _PRIMES = primes_upto(bound)
    _SIEVED_TO = bound


def nth_prime(n):
    """The n-th prime, 1-indexed: nth_prime(1) == 2."""
    if n < 1:
        raise ValueError("the index n starts at 1")
    _ensure(n)
    return _PRIMES[n - 1]


def prime_pi(x):
    """π(x): the count of primes ≤ x, by binary search over the
    cached table. MECHANISM: the table is grown past x first
    (a prime-counting question is answered by the table, never
    estimated), so the count is exact."""
    import bisect
    _ensure(int(x / math.log(x)) + 10 if x > 10 else 10)
    while _PRIMES[-1] < x:
        _ensure(len(_PRIMES) * 2)
    return bisect.bisect_right(_PRIMES, x)


def is_prime(m):
    """Primality by the cached table where it reaches, else by
    trial division. MECHANISM: stated plainly — the seats this
    serves are small (indices and Sophie Germain partners), and
    trial division keeps the answer independent of the sieve."""
    if m < 2:
        return False
    d = 2
    while d * d <= m:
        if m % d == 0:
            return False
        d += 1 if d == 2 else 2
    return True


# -- The difference itself ----------------------------------------------------
def difference(n):
    """d_n = p_n − n: the exhibit's whole construction."""
    return nth_prime(n) - n


def nonprimes_below(p):
    """The count of non-prime integers strictly below p, counted
    directly: the integers below p number p − 1, of which π(p−1)
    are prime. This is the identity's right-hand side, computed
    without passing through the index n — the audit's C0 check
    compares the two sides as independent computations."""
    return (p - 1) - prime_pi(p - 1)


def is_square(x):
    """(True, root) if x is a perfect square, else (False, floor
    root). MECHANISM: integer square root, exact — no float ever
    touches a square test in this instrument."""
    if x < 0:
        return (False, 0)
    r = math.isqrt(x)
    return (r * r == x, r)


def square_hits(bound_n):
    """EVERY n ≤ bound_n whose difference is a perfect square,
    as [(n, p_n, d_n, root)]. This is the completeness seat the
    audit's C6 stands on: the exhibit names selected critical
    points; this function is the full list they were selected
    from, and the audit prints both side by side."""
    _ensure(bound_n)
    out = []
    for n in range(1, bound_n + 1):
        p = _PRIMES[n - 1]
        hit, r = is_square(p - n)
        if hit:
            out.append((n, p, p - n, r))
    return out


def first_even_root(bound_n):
    """The first square hit whose root is even, or None. The
    exhibit claims the seat for n = 741 (root 70); the claim is
    a statement about the full list, so it is answered from the
    full list."""
    for row in square_hits(bound_n):
        if row[3] % 2 == 0:
            return row
    return None


def is_sophie_germain(p):
    """p is a Sophie Germain prime when 2p + 1 is also prime —
    Sophie Germain's seat (her work on Fermat's Last Theorem,
    early 19th century): the primes for which the doubled-plus-one
    partner stays prime."""
    return is_prime(p) and is_prime(2 * p + 1)


def conjunction_hits(bound_n):
    """Square hits carrying the apex's full conjunction: the
    index n itself prime AND p_n a Sophie Germain prime. The
    audit's fairness seat: square hits alone are common (the
    base rate below), but this conjunction is the property the
    exhibit actually celebrates, so it is enumerated entire."""
    return [(n, p, d, r) for (n, p, d, r) in square_hits(bound_n)
            if is_prime(n) and is_sophie_germain(p)]


def expected_square_hits(bound_n):
    """The random-model base rate: if d_n were a uniformly random
    integer of its size, the chance it is a square is the local
    square density 1/(2√d_n) (consecutive squares near x stand
    ~2√x apart). Summed over n, this is the count of hits chance
    alone predicts. DOCTRINE: the sum is an expectation, not a
    law — the audit prints it beside the observed count so the
    landmarks read against chance, neither inflated nor
    dismissed."""
    _ensure(bound_n)
    total = 0.0
    for n in range(2, bound_n + 1):
        d = _PRIMES[n - 1] - n
        if d > 0:
            total += 1.0 / (2.0 * math.sqrt(d))
    return total


# -- The triangular seats ------------------------------------------------------
def triangular(k):
    """T_k = k(k + 1)/2 for ANY integer k, negative included.
    DOCTRINE: the formula is a polynomial, so it extends past
    zero without ceremony, and it satisfies T_{−k} = T_{k−1}
    identically — the convention the exhibit's negative side
    rides, whether or not the exhibit names it."""
    return k * (k + 1) // 2


def triangular_index(x):
    """The k with T_k = x, or None. MECHANISM: k solves
    k² + k − 2x = 0, so 1 + 8x must be a perfect square; both
    roots are returned by triangular_index_pair, and this seat
    returns the non-negative one (the exhibit's printed index),
    or None when x is not triangular."""
    pair = triangular_index_pair(x)
    return pair[0] if pair else None


def triangular_index_pair(x):
    """(k_nonneg, k_neg) with T_k = x under both roots of the
    quadratic, or None. The negative root is −k_nonneg − 1,
    always: the two roots of k(k+1)/2 = x sum to −1. The
    exhibit's generator walks the negative root's branch — see
    triangular_generator."""
    if x < 0:
        return None
    disc = 1 + 8 * x
    s = math.isqrt(disc)
    if s * s != disc or (s - 1) % 2:
        return None
    k = (s - 1) // 2
    return (k, -k - 1)


def triangular_generator(n):
    """The exhibit's generator, 128n² + 24n + 1 — exposed.

    DERIVATION (the mechanism, in one line of algebra):
        T_{16n+1} = (16n+1)(16n+2)/2 = (16n+1)(8n+1)
                  = 128n² + 16n + 8n + 1 = 128n² + 24n + 1.
    The generator IS the triangular numbers at indices 16n + 1 —
    every 16th triangular number, stepped evenly. For positive n
    the printed indices are 16n + 1 themselves (17, 33, 49). For
    negative n the index 16n + 1 is negative (−15, −31, −47),
    and the exhibit's printed indices (14, 30, 46) are the SAME
    values read under T_{−k} = T_{k−1}: T_{−15} = T_14,
    T_{−31} = T_30, T_{−47} = T_46. One polynomial, both sides;
    the audit prints the derivation because a generator whose
    mechanism is exposed is verified, not marvelled at."""
    return 128 * n * n + 24 * n + 1


def generator_row(n):
    """One row of the exhibit's generator table, fully checked:
    {n, value, triangular index as the exhibit prints it (the
    non-negative root), index under the direct 16n+1 reading,
    and whether the two readings name the same value}."""
    v = triangular_generator(n)
    pair = triangular_index_pair(v)
    return {
        'n': n,
        'value': v,
        'index_printed': pair[0] if pair else None,
        'index_direct': 16 * n + 1,
        'same_value': pair is not None and triangular(16 * n + 1) == v,
    }


def prime_minus_index_checks():
    """Self-checks for the prime-minus-index instrument.
    Returns [(name, passed, got)] — the music.py pattern."""
    checks = []
    # 1. The landmarks, recomputed: the exhibit's four square rows.
    rows = {n: difference(n) for n in (100, 212, 741, 9551)}
    checks.append(('landmark differences 441, 1089, 4900, 90000',
                   rows == {100: 441, 212: 1089, 741: 4900, 9551: 90000},
                   rows))
    # 2. The apex prime itself.
    checks.append(('p_9551 == 99551', nth_prime(9551) == 99551,
                   nth_prime(9551)))
    # 3. The identity C0, both sides computed independently.
    ok = all(difference(n) == nonprimes_below(nth_prime(n))
             for n in (1, 2, 12, 100, 212, 741, 9551))
    checks.append(('C0 identity: p_n − n == non-primes below p_n', ok, ok))
    # 4. The caption's one failing coordinate, printed as a check
    #    so the failure is the instrument's own finding, runnable:
    #    π(9551) is 1183, and the 1179th prime is 9521, not 9551.
    checks.append(('pi(9551) == 1183 (caption says 1179 — FAILS)',
                   prime_pi(9551) == 1183 and nth_prime(1179) == 9521,
                   (prime_pi(9551), nth_prime(1179))))
    # 5. Sophie Germain at the apex.
    checks.append(('99551 is Sophie Germain (2p+1 = 199103 prime)',
                   is_sophie_germain(99551), 2 * 99551 + 1))
    # 6. The generator is T_{16n+1}, both sides of the origin.
    ok = all(generator_row(n)['same_value'] for n in range(-3, 4))
    idx = [generator_row(n)['index_printed'] for n in range(-3, 4)]
    checks.append(('generator rows n=-3..3, indices 46,30,14,1,17,33,49',
                   ok and idx == [46, 30, 14, 1, 17, 33, 49], idx))
    # 7. The completeness count to the apex and the first even root.
    hits = square_hits(9551)
    checks.append(('36 square hits to n=9551; first even root at 741',
                   len(hits) == 36 and first_even_root(9551)[0] == 741,
                   (len(hits), first_even_root(9551))))
    # 8. The conjunction: three seats to the apex, a fourth by 1e5.
    conj = conjunction_hits(100_000)
    checks.append(('conjunction (n prime, p_n SG, square) to 1e5',
                   [c[0] for c in conj] == [2, 4073, 9551, 70099],
                   [c[0] for c in conj]))
    return checks


# =============================================================================
# Closing motto: "Live, Love, and let Love, Live."
# 93 — All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# =============================================================================
