#!/usr/bin/env python3
# =============================================================================
# "Numbers end arguments." — the desk's standing maxim
#
# Thelemic date: VII day of December, Dies Lunae, Sol in 15° 55' Sagittarius,
# Luna in 4° 51' Sagittarius, Moon 10 / Day 11 of 28, Anno V:xii e.n.
#
# 93.
#
# rodin_mod9.py — the Vestigator's arithmetic battery for the audit of the
# Mathemetica reel (2026-12-07): "The 'Rodin coil' is really arithmetic
# mod 9."
#
# By Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice.
#
# METHOD (Scientific Illuminism): every claim in the exhibit is elementary
# and fully computable, so the battery does not sample — it exhausts. The
# grid is struck entire (81 cells), the formula is checked against the
# iterated digit sum over a closed range, and the orbit claims are decided
# twice: once by enumeration and once by the algebra that forces them
# (the order of 2 in the unit group U(9), and the gcd-class partition of
# Z/9). A number without its reasoning is not shippable: each block states
# what it counts and why the count is the claim's own.
#
# MECHANISM: pure stdlib integer arithmetic. Self-tests run first and must
# pass before any figure is struck; a failed test stops the battery rather
# than letting a wrong figure through.
#
# Live, Love, and let Love, Live. — 93.
# All Rights Reserved, Without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# =============================================================================

from math import gcd

FAILURES = []


def check(name, got, want):
    """DOCTRINE: a self-test is a gate, not a decoration. Failures are
    collected and printed, and the battery exits nonzero if any stands."""
    ok = got == want
    print(f"  [{'PASS' if ok else 'FAIL'}] {name}: got {got!r}, want {want!r}")
    if not ok:
        FAILURES.append(name)


def dr(n):
    """MECHANISM: the caption's own formula, dr(n) = 1 + (n - 1) mod 9,
    stated for positive integers. Returns a root in 1..9."""
    return 1 + (n - 1) % 9


def digit_sum_root(n):
    """MECHANISM: the digital root by its definition — iterate the base-10
    digit sum until one digit remains. The independent road against which
    the closed formula is checked."""
    while n >= 10:
        n = sum(int(d) for d in str(n))
    return n


def orbit(step, start, root=dr):
    """MECHANISM: the orbit of `start` under repeated multiplication by
    `step`, in root space, until the start recurs. Returns the cycle in
    visit order, without the repeated closing element."""
    seen, cur = [], start
    while cur not in seen:
        seen.append(cur)
        cur = root(step * cur)
    return seen


def main():
    print("SELF-TESTS")
    # The formula's anchors, pinned before it is spent on any claim.
    check("dr(9)", dr(9), 9)
    check("dr(10)", dr(10), 1)
    check("dr(18)", dr(18), 9)
    check("dr(123456789) vs digit sum", dr(123456789),
          digit_sum_root(123456789))
    # The group facts the orbit verdicts rest on, pinned as arithmetic.
    check("2^6 mod 9", pow(2, 6, 9), 1)
    check("2^3 mod 9 (order does not divide 3)", pow(2, 3, 9), 8)
    check("2^2 mod 9 (order does not divide 2)", pow(2, 2, 9), 4)
    check("gcd(4, 9)", gcd(4, 9), 1)
    check("gcd(3, 9)", gcd(3, 9), 3)
    check("gcd(5, 12) (the winding's closure)", gcd(5, 12), 1)
    if FAILURES:
        print(f"BATTERY STOPPED: {len(FAILURES)} self-test(s) failed.")
        return 1

    print("\n1. THE FORMULA (C1) — dr(n) = 1 + (n - 1) mod 9 against the "
          "iterated digit sum")
    # Exhaustive over a closed range: the formula and the definition must
    # agree at every integer, not at samples.
    bad = [n for n in range(1, 100001) if dr(n) != digit_sum_root(n)]
    print(f"  range 1..100000: disagreements = {len(bad)}")
    # The edge the caption does not visit: n = 0. The digit-sum convention
    # gives dr(0) = 0; the formula's mod convention gives 9. Same residue
    # class (0 = 9 in Z/9) — which is precisely why 9 is the fixed root.
    print(f"  edge n=0: digit-sum convention 0; formula convention "
          f"{1 + (0 - 1) % 9} — one class, two spellings")

    print("\n2. THE GRID (C2) — G(i, j) = dr(i + 4j), i = 1..9, j = 0..8")
    grid = [[dr(i + 4 * j) for j in range(9)] for i in range(1, 10)]
    print("       j=0  1  2  3  4  5  6  7  8")
    for i, row in enumerate(grid, start=1):
        print(f"  i={i}:  " + "  ".join(str(v) for v in row))
    counts = {v: sum(r.count(v) for r in grid) for v in range(1, 10)}
    print(f"  cell census over 81 cells: {counts} — each root exactly "
          f"9 times: {all(c == 9 for c in counts.values())}")
    # The torus wrap is seamless, not decorative: shifting i by 9 or j by
    # 9 changes no cell (9 = 0 mod 9; 4*9 = 36 = 0 mod 9), so the flat
    # grid IS a labeling of Z/9 x Z/9 — opposite edges already agree.
    wrap_i = all(dr(i + 9 + 4 * j) == dr(i + 4 * j)
                 for i in range(1, 10) for j in range(9))
    wrap_j = all(dr(i + 4 * (j + 9)) == dr(i + 4 * j)
                 for i in range(1, 10) for j in range(9))
    print(f"  wrap check: shift i by 9 leaves every cell: {wrap_i}; "
          f"shift j by 9 leaves every cell: {wrap_j}")

    print("\n3. THE COUNTING TRAVERSAL (C3) — fixed j, i runs 1..9")
    base = list(range(1, 10))
    rots = []
    for j in range(9):
        row = [dr(i + 4 * j) for i in range(1, 10)]
        k = row.index(1)
        rots.append(row[k:] + row[:k] == base)
    print(f"  every row a cyclic rotation of 1..9: {all(rots)}; "
          f"the j=0 row in exact order: "
          f"{[dr(i) for i in range(1, 10)]}")

    print("\n4. THE STEP-BY-4 TRAVERSAL (C4) — fixed i, j runs 0..8")
    col4 = [dr(4 + 4 * j) for j in range(9)]
    print(f"  column i=4: {col4}")
    print(f"  the caption's sequence 4 8 3 7 2 6 1 5 9, verbatim: "
          f"{col4 == [4, 8, 3, 7, 2, 6, 1, 5, 9]}")
    steps_ok = all(dr(i + 4 * (j + 1)) == dr(dr(i + 4 * j) + 4)
                   for i in range(1, 10) for j in range(8))
    perms = all(sorted(dr(i + 4 * j) for j in range(9)) == base
                for i in range(1, 10))
    print(f"  every column steps by +4 in root space: {steps_ok}; "
          f"every column a permutation of 1..9: {perms} "
          f"(forced: gcd(4, 9) = 1, so +4 generates Z/9)")

    print("\n5. THE DOUBLING ORBITS (C5, C6, C7) — multiplication by 2 in "
          "root space")
    powers = [pow(2, k, 9) for k in range(7)]
    print(f"  powers of 2 mod 9, k = 0..6: {powers} — the order of 2 "
          f"in U(9) is 6, and U(9) = {{1, 2, 4, 5, 7, 8}} has "
          f"phi(9) = 6 elements: 2 generates the whole unit group")
    for start in (1, 3, 9):
        print(f"  orbit of {start} under x2: {orbit(2, start)}")
    print("  the partition that forces it: multiplication by a unit "
          "preserves gcd(n, 9), so Z/9 splits by gcd class —")
    for g in (1, 3, 9):
        members = [n for n in range(1, 10) if gcd(n, 9) == g]
        print(f"    gcd(n, 9) = {g}: {members}")

    print("\n6. THE x4 ORBITS (synergy computation) — the triangles of "
          "the Masters Of The Current weighing, priced")
    # The house weighed this cycle on 2026-12-07 in another post's dress:
    # triangles 1-4-7 and 2-8-5. Multiplication by 4 in root space has
    # exactly those triangles as its unit orbits.
    for start in (1, 2, 3, 6, 9):
        print(f"  orbit of {start} under x4: {orbit(4, start)}")

    print("\n7. THE BASE COORDINATE — the same construction in bases 8 "
          "and 12")
    # Digit sums in base b give roots mod (b - 1). The mod-9 structure is
    # the mod-(10 - 1) structure: decimal arithmetic, not a constant of
    # nature. The battery strikes the two nearest bases as the proof.
    for b in (8, 12):
        m = b - 1
        def drb(n, m=m):
            return 1 + (n - 1) % m
        seen, orbits = set(), []
        for s in range(1, m + 1):
            if s in seen:
                continue
            o = orbit(2, s, root=drb)
            orbits.append(o)
            seen.update(o)
        print(f"  base {b}: roots mod {m}; doubling orbits {orbits}")

    print("\n8. THE WINDING'S ONE NUMBER (the scope court) — Rodin & "
          "Volk's 12-by-5 traverse")
    # The physical coil's published pattern: 12 passes around the cross
    # section, 5 around the ring. Whether the path visits every position
    # before closing is gcd arithmetic — struck here; what the field
    # does is the physics court's, not this battery's.
    print(f"  gcd(5, 12) = {gcd(5, 12)}: the traverse visits all 12 "
          f"positions before closing — a star polygon, closed by the "
          f"same coprimality that drives C4")

    print("\nBATTERY COMPLETE — all figures above are the audit's to "
          "spend.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
