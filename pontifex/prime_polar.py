#!/usr/bin/env python3
# =============================================================================
# PONTIFEX — prime_polar.py — the prime-polar instrument
# v0.1.0 "The First Turning"
#
# Epigraph: "Neither pattern is really about primes."
# — the caption of the Charthaus reel "Prime Spirals"
#   (Facebook, 2026-11-30), the found exhibit this instrument
#   audits and answers; the exhibit's source link is its credit.
#   The sentence is half the truth, and §DOCTRINE below prints
#   which half.
#
# Thelemic date: Sol in 9° 26′ Sagittarius (249° 26′ ecliptical),
# Luna in 14° 04′ Virgo (164° 04′ ecliptical), dies Martis,
# Moon 10 / Day 5 of 28, Anno V:xii e.n. (2026-12-01)
#
# 93.
#
# Authorship: Johnathan 'Qasparr' (Κασπάρρ) Monroe,
# Keeper of the Secret Treasure.
# Built under the founder's order of 2026-12-01 10:07 EST: the
# same routine as the morning's tritone dive — analyze the
# exhibit, and use what is useful across the projects in synergy.
# The doctrine is the author's; the mechanisms are not.
#
# SCIENTIFIC ILLUMINISM — hypothesis → method → observation → result:
#   Hypothesis: that the arm-and-ray structure of the prime polar
#     plot is fully accounted by two rational approximations to π
#     (22/7 and 355/113) and Euler's totient — no prime mystery
#     required for the skeleton, and exactly one prime theorem
#     (confinement + Dirichlet occupancy) required for the flesh.
#   Method: recompute everything from first principles — sieve,
#     factorisation, continued fractions — and measure the plot's
#     structure from the data, never from the picture.
#   Observation: the caption's numbers (44, 20, 710, 280) are
#     reproduced exactly; its framing sentence parts in two.
#   Result: the instrument below; the audit stands at
#     research/prime-polar/THE-PRIME-POLAR-AUDIT.md.
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# "Live, Love, and let Love, Live."
# =============================================================================

"""The prime-polar instrument.

DOCTRINE: a prime plotted at (r, θ) = (p, p) draws two patterns
at once. The SKELETON — how many arms, how straight, how far they
hold — belongs to the integers and to π: any step s whose radian
measure nearly closes a whole number of turns folds the integers
into s arms, and the good steps are twice the numerators of π's
continued-fraction convergents. The FLESH — which arms carry
primes, and how evenly — belongs to the primes alone: a prime
above the step's own prime divisors can only stand in a class
coprime to the step (there are φ(step) of those), and Dirichlet's
theorem spreads the primes over those classes without favour.
The exhibit's caption says the patterns are "not really about
primes": the skeleton is not; the empty arms are. This instrument
computes both halves and prints which is which.
"""

import math
from fractions import Fraction

TAU = 2.0 * math.pi


# -- The primes themselves ---------------------------------------------------
def primes_upto(n):
    """All primes ≤ n, by the sieve of Eratosthenes.

    MECHANISM: a bytearray flag field; composites are struck by
    their smallest prime factor's stride. Nothing is imported —
    the sieve is the first principle the whole instrument stands
    on, so it is written out, not borrowed.
    """
    if n < 2:
        return []
    is_p = bytearray(b"\x01") * (n + 1)
    is_p[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if is_p[i]:
            is_p[i * i::i] = b"\x00" * len(is_p[i * i::i])
    return [i for i, v in enumerate(is_p) if v]


def polar_point(p):
    """The exhibit's construction: prime p at (r, θ) = (p, p).

    MECHANISM: θ is taken mod 2π for the Cartesian seat; the raw
    radian count p is returned beside it, because the arm
    structure lives in the unwrapped count (numbers differing by
    a near-turn step share an arm), not in the wrapped angle.
    Returns (r, theta_mod, x, y).
    """
    theta = math.fmod(p, TAU)
    return (p, theta, p * math.cos(theta), p * math.sin(theta))


# -- The skeleton: steps, turns, residuals -----------------------------------
def turn_residual(step):
    """(turns, residual) for a step: how nearly `step` radians
    closes a whole number of turns.

    MECHANISM: turns = the nearest whole count of 2π in step;
    residual = step − turns·2π, signed. The residual is the whole
    instrument in one number: it is the angle an arm advances per
    step-group, so |residual| small is what "almost exactly" means
    on the exhibit's face — and the audit prints it, never the
    adjective alone.
    """
    turns = int(round(step / TAU))
    return turns, step - turns * TAU


def factorise(n):
    """Prime factorisation of n as {prime: exponent}, by trial
    division. MECHANISM: stated plainly — the bounds this
    instrument serves are small (steps, not cryptograms), and a
    first-principles factorisation keeps the totient honest."""
    f = {}
    d = 2
    m = n
    while d * d <= m:
        while m % d == 0:
            f[d] = f.get(d, 0) + 1
            m //= d
        d += 1 if d == 2 else 2
    if m > 1:
        f[m] = f.get(m, 0) + 1
    return f


def totient(n):
    """Euler's φ(n) from the factorisation: n · Π (1 − 1/p).

    DOCTRINE: φ(step) is the count of arms a prime is ALLOWED to
    stand in. The law under it is divisibility, not taste: if
    d > 1 divides both a class k and the step, then d divides
    every integer in that class, so no prime above d can stand
    there. The parity battery recomputes φ by brute-force gcd
    count as well — the formula is checked against the law, never
    against itself.
    """
    out = n
    for p in factorise(n):
        out = out // p * (p - 1)
    return out


def eligible_classes(step):
    """The residue classes mod `step` a prime may occupy: those
    coprime to the step. MECHANISM: gcd by the Euclidean law;
    class 0 is eligible only for step 1 (gcd(0, 1) = 1), which is
    the degenerate one-arm case and is left standing as such."""
    return [k for k in range(step) if math.gcd(k, step) == 1]


def arm_structure(step):
    """The full skeleton of one step, as a dict:

      step             the integer step (arms for ALL integers)
      turns            whole turns the step nearly closes
      residual_rad     signed remainder, radians (printed, always)
      drift_per_group  the arm's angular advance per step-group —
                       the same residual; an arm is a spiral whose
                       pitch this number sets
      arms             = step (one arm per residue class)
      eligible         = φ(step), the prime-allowed arms
      arm_spacing_rad  2π / step
      blur_radius      2π / |residual|: the radius at which an
                       arm's drift accumulates one full arm
                       spacing and the structure washes out —
                       the computed border between one step's
                       reign and the next one's. Infinite when
                       the residual is 0 (no step achieves this;
                       π is irrational, stated, not assumed away).
    """
    turns, residual = turn_residual(step)
    return {
        'step': step,
        'turns': turns,
        'residual_rad': residual,
        'drift_per_group': residual,
        'arms': step,
        'eligible': totient(step),
        'arm_spacing_rad': TAU / step,
        'blur_radius': (TAU / abs(residual)) if residual else math.inf,
    }


# -- The ladder: π's convergents ---------------------------------------------
def pi_convergents(count):
    """The first `count` continued-fraction convergents of π, as
    Fractions. MECHANISM: terms are extracted from the float
    math.pi by the Euclidean recurrence; at double precision the
    terms through 292 are exact, which covers every convergent
    this instrument names (the sixth term already wobbles — the
    battery therefore checks only the first five, and this
    docstring prints the boundary instead of hiding it).
    DOCTRINE: a convergent a/b of π is a BEST approximation —
    nothing with a smaller denominator comes closer — which is
    why the plot's reigns change at convergent steps and nowhere
    else."""
    terms = []
    y = math.pi
    for _ in range(count + 2):
        a = int(math.floor(y))
        terms.append(a)
        frac = y - a
        if frac < 1e-15:
            break
        y = 1.0 / frac
    convs = []
    (p0, p1), (q0, q1) = (0, 1), (1, 0)
    for a in terms[:count + 1]:
        p0, p1 = p1, a * p1 + p0
        q0, q1 = q1, a * q1 + q0
        convs.append(Fraction(p1, q1))
        if len(convs) >= count:
            break
    return convs


def convergent_steps(count):
    """The arm-steps the convergents seat: for a convergent a/b
    of π, the step 2a radians nearly closes b whole turns
    (2a ≈ 2πb exactly as a ≈ πb). Returns arm_structure dicts
    with the convergent attached. The ladder for count = 5:
    3/1 → step 6 · 22/7 → 44 · 333/106 → 666 · 355/113 → 710 ·
    103993/33102 → 207986. The exhibit names the second and
    fourth rungs; the instrument seats them all, and the audit
    prints what the skipped third rung (666) does and does not
    do — its blur radius is a near-tie with 44's, so it reigns
    nowhere, which is the arithmetic reason the reel can pass
    from 44 to 710 without lying."""
    out = []
    for c in pi_convergents(count):
        s = arm_structure(2 * c.numerator)
        s['convergent'] = c
        out.append(s)
    return out


# -- The flesh: confinement and occupancy ------------------------------------
def confinement_exceptions(bound, step):
    """Primes ≤ bound standing OUTSIDE the eligible classes.

    DOCTRINE: the theorem says this list is exactly the step's
    own prime divisors (each stands in its own class, once, as
    itself). The function returns the measured list; the audit
    compares measurement against theorem and prints both."""
    elig = set(eligible_classes(step))
    return [p for p in primes_upto(bound) if (p % step) not in elig]


def occupancy(bound, step):
    """{class: prime count} over the eligible classes, primes
    ≤ bound. DOCTRINE: Dirichlet's theorem on primes in
    arithmetic progressions promises these counts grow without
    bound and without favour among eligible classes; the
    instrument measures the spread (min/max) and prints it —
    equidistribution is shown as a measurement, not recited."""
    elig = set(eligible_classes(step))
    occ = {k: 0 for k in elig}
    for p in primes_upto(bound):
        k = p % step
        if k in elig:
            occ[k] += 1
    return occ


def shell_deviation(step, shells, bound):
    """Mean |wrapped deviation| of primes from their own class's
    straight ray, per radial shell. MECHANISM: a prime
    p = k + step·m in an eligible class k sits at angle
    k + m·residual (mod 2π) from the ray through angle k; the
    wrapped absolute deviation, averaged over the shell's
    primes, measures whether the shell still reads as arms
    (deviation ≪ spacing), as rays (deviation ≪ spacing at the
    LARGER step), or as wash (deviation ~ π/2, the uniform
    mean). This is the audit's ruler for the caption's "close
    in" and "far out" — measured from the data, not the video.
    `shells` is a list of (lo, hi) radius pairs under `bound`."""
    _turns, residual = turn_residual(step)
    primes = primes_upto(bound)
    rows = []
    for lo, hi in shells:
        devs = []
        for p in primes:
            if lo <= p < hi:
                k = p % step
                if math.gcd(k, step) != 1:
                    continue
                m = (p - k) // step
                dev = (m * residual + math.pi) % TAU - math.pi
                devs.append(abs(dev))
        rows.append({
            'shell': (lo, hi),
            'n': len(devs),
            'mean_abs_dev_rad': (sum(devs) / len(devs)) if devs else None,
        })
    return rows


def prime_polar_checks():
    """Self-checks for the prime-polar instrument.
    Returns [(name, passed, got)] — the music.py pattern."""
    checks = []
    # 1. The sieve's first span, counted by hand: π(30) = 10.
    ps = primes_upto(30)
    checks.append(('primes_upto(30) == 10 primes, last 29',
                   len(ps) == 10 and ps[-1] == 29, (len(ps), ps[-1])))
    # 2. The exhibit's first coincidence, error printed not hidden.
    turns, res = turn_residual(44)
    checks.append(('44 rad closes 7 turns, residual +0.0177 rad',
                   turns == 7 and 0.017 < res < 0.018,
                   (turns, round(res, 6))))
    # 3. The second coincidence, two orders tighter.
    turns, res = turn_residual(710)
    checks.append(('710 rad closes 113 turns, residual +6.03e-05 rad',
                   turns == 113 and 5e-05 < res < 7e-05,
                   (turns, res)))
    # 4. The totients the caption spends: φ(44) = 20, φ(710) = 280.
    checks.append(('phi(44) == 20 and phi(710) == 280',
                   totient(44) == 20 and totient(710) == 280,
                   (totient(44), totient(710))))
    # 5. The ladder: 22/7 and 355/113 are convergents of π, and
    #    their steps are 44 and 710.
    convs = pi_convergents(5)
    steps = [s['step'] for s in convergent_steps(5)]
    checks.append(('convergents seat steps 6, 44, 666, 710, 207986',
                   Fraction(22, 7) in convs
                   and Fraction(355, 113) in convs
                   and steps == [6, 44, 666, 710, 207986],
                   steps))
    # 6. Confinement at a working bound: outside primes are the
    #    step's own divisors, exactly.
    exc = confinement_exceptions(100_000, 44)
    checks.append(('confinement mod 44 to 1e5: exceptions == [2, 11]',
                   exc == [2, 11], exc))
    exc = confinement_exceptions(100_000, 710)
    checks.append(('confinement mod 710 to 1e5: exceptions == [2, 5, 71]',
                   exc == [2, 5, 71], exc))
    # 7. Occupancy: every eligible class populated at 1e5.
    occ = occupancy(100_000, 44)
    checks.append(('all 20 eligible classes mod 44 populated at 1e5',
                   len(occ) == 20 and min(occ.values()) > 0,
                   (len(occ), min(occ.values()), max(occ.values()))))
    return checks


# =============================================================================
# Closing motto: "Live, Love, and let Love, Live."
# 93 — All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# =============================================================================
