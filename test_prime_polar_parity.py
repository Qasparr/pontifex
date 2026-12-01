#!/usr/bin/env python3
# ===========================================================================
# 93
# THE PRIME POLAR — PARITY OF THE INSTRUMENT AGAINST FIRST
# PRINCIPLES
# A Scientific Illuminist proving of the prime-polar build
# (pontifex/prime_polar.py): every number the Charthaus reel's
# caption spends — 44, 20, 710, 280, 22/7, 355/113 — is recomputed
# here by a road that does not pass through the module's own
# functions, and the module is then checked against the
# recomputation. The totient is counted by brute-force gcd, not
# by the factorisation formula. The convergents are taken from
# π's decimal expansion by exact rational arithmetic, not from
# the float recurrence. The confinement is re-sieved by an
# independent sieve written in this file. Negative controls then
# prove the battery can fail: a wrong eligibility rule mispredicts
# the primes, a corrupted convergent ruins its step, a
# non-convergent step washes out at once, and the composites —
# the control the caption's own framing demands — walk straight
# into the arms the primes are forbidden from.
#
# Built 2026-12-01 under the founder's order of 10:07 EST: the
# same routine as the morning's tritone dive, run in synergy —
# the exhibit (research/found-exhibits/EXHIBIT-prime-polar-reel.md)
# is the claim as delivered, this battery is the claim as
# runnable, and neither is dressed as the other.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Built I day of December, dies Martis, Sol in 9° 26' Sagittarius
# (249° 26' ecliptical), Luna in 14° 04' Virgo (164° 04'
# ecliptical), Moon 10 / Day 5 of 28, Anno V:xii e.n. (2026 e.v.)
# Method of Science, Aim of Religion.
#
# MECHANISM: every check appends (name, passed, got) to RESULTS
#   through check(); the summary line counts from RESULTS alone
#   and the process exits nonzero on any failure, so a green run
#   is a measurement, not a mood.
#
# DOCTRINE — THE TWO HALVES: the caption's sentence "Neither
#   pattern is really about primes" is itself under audit here.
#   The skeleton checks (residuals, totients, convergents) weigh
#   the integers and π. The flesh checks (confinement, occupancy,
#   the composite control) weigh the primes. The battery keeps
#   the two sets separate so the audit can print exactly where
#   the sentence holds and where it parts.
# ===========================================================================

import math
import sys
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))  # the pontifex package

from pontifex.prime_polar import (
    arm_structure, confinement_exceptions, convergent_steps,
    eligible_classes, occupancy, pi_convergents, polar_point,
    prime_polar_checks, primes_upto, shell_deviation, totient,
    turn_residual,
)

RESULTS = []


def check(name, passed, got=None):
    RESULTS.append((name, bool(passed), got))
    print(('PASS' if passed else 'FAIL'), '-', name,
          ('| got: %r' % (got,)) if got is not None else '')


TAU = 2.0 * math.pi

# ---------------------------------------------------------------------------
# FIRST-PRINCIPLES RECOMPUTATION (no module function is trusted here)
# ---------------------------------------------------------------------------

# An independent sieve, written for this battery alone.
def local_sieve(n):
    flags = [True] * (n + 1)
    flags[0] = flags[1] = False
    for i in range(2, int(n ** 0.5) + 1):
        if flags[i]:
            for j in range(i * i, n + 1, i):
                flags[j] = False
    return [i for i, v in enumerate(flags) if v]


# φ by the definition itself: count the integers coprime to n.
def local_phi(n):
    return sum(1 for k in range(1, n + 1) if math.gcd(k, n) == 1)


# Convergents from π's decimal expansion by exact rational
# arithmetic — a road that never touches the module's float path.
PI_DIGITS = '3.14159265358979323846264338327950288419716939937510'


def local_convergents(count):
    x = Fraction(PI_DIGITS)
    terms = []
    for _ in range(8):
        a = x.numerator // x.denominator
        terms.append(a)
        r = x - a
        if r == 0:
            break
        x = 1 / r
    convs, (p0, p1), (q0, q1) = [], (0, 1), (1, 0)
    for a in terms:
        p0, p1 = p1, a * p1 + p0
        q0, q1 = q1, a * q1 + q0
        convs.append(Fraction(p1, q1))
        if len(convs) >= count:
            break
    return convs


LOCAL_PRIMES = local_sieve(1_000_000)

# ---------------------------------------------------------------------------
# THE SKELETON — the integers and π
# ---------------------------------------------------------------------------

check('SIEVE parity: the module sieve and the battery sieve agree '
      'to 10^6 (78,498 primes)',
      primes_upto(1_000_000) == LOCAL_PRIMES
      and len(LOCAL_PRIMES) == 78498, len(LOCAL_PRIMES))

_t, _r = turn_residual(44)
check('44 radians closes 7 turns; residual recomputed by hand: '
      '44 - 14π = +0.017703 rad',
      _t == 7 and abs(_r - (44 - 14 * math.pi)) < 1e-12
      and 0.017 < _r < 0.018, (_t, _r))

_t, _r = turn_residual(710)
check('710 radians closes 113 turns; residual recomputed by hand: '
      '710 - 226π = +0.0000603 rad',
      _t == 113 and abs(_r - (710 - 226 * math.pi)) < 1e-12
      and 5e-05 < _r < 7e-05, (_t, _r))

check('φ(44) = 20 by brute-force gcd count; the module formula '
      'agrees', local_phi(44) == 20 and totient(44) == 20,
      (local_phi(44), totient(44)))

check('φ(710) = 280 by brute-force gcd count; the module formula '
      'agrees', local_phi(710) == 280 and totient(710) == 280,
      (local_phi(710), totient(710)))

check('eligible_classes(44) is exactly the brute-force coprime '
      'set, 20 classes',
      eligible_classes(44)
      == [k for k in range(44) if math.gcd(k, 44) == 1]
      and len(eligible_classes(44)) == 20)

_lc = local_convergents(5)
_mc = pi_convergents(5)
check('convergents of π from the decimal expansion (exact '
      'rationals) match the module float path: 3/1, 22/7, '
      '333/106, 355/113, 103993/33102',
      _lc == _mc == [Fraction(3, 1), Fraction(22, 7),
                     Fraction(333, 106), Fraction(355, 113),
                     Fraction(103993, 33102)], _lc)

_ls = convergent_steps(5)
check('the convergent ladder seats steps 6, 44, 666, 710, 207986 '
      'with turns 1, 7, 106, 113, 33102',
      [s['step'] for s in _ls] == [6, 44, 666, 710, 207986]
      and [s['turns'] for s in _ls] == [1, 7, 106, 113, 33102],
      [(s['step'], s['turns']) for s in _ls])

_s44, _s666, _s710 = arm_structure(44), arm_structure(666), \
    arm_structure(710)
check('the skipped rung: step 666 (convergent 333/106) has '
      'φ = 216 and a blur radius a near-tie with 44 (356 vs 355) '
      '— it reigns nowhere, so the reel may pass 44 -> 710',
      _s666['eligible'] == 216
      and abs(_s666['blur_radius'] - 356.1) < 1.0
      and abs(_s44['blur_radius'] - 354.9) < 1.0
      and _s710['blur_radius'] > 100 * _s44['blur_radius'],
      (_s44['blur_radius'], _s666['blur_radius'],
       _s710['blur_radius']))

_r, _th, _x, _y = polar_point(7)
check('polar_point(7): r = 7, θ = 7 - 2π, x² + y² = 49',
      _r == 7 and abs(_th - (7 - TAU)) < 1e-12
      and abs(_x * _x + _y * _y - 49) < 1e-9, (_r, _th))

# ---------------------------------------------------------------------------
# THE FLESH — the primes
# ---------------------------------------------------------------------------

_elig44 = {k for k in range(44) if math.gcd(k, 44) == 1}
_outside = [p for p in LOCAL_PRIMES if (p % 44) not in _elig44]
check('confinement mod 44, re-sieved by hand to 10^6: the only '
      'primes outside the 20 eligible classes are 2 and 11 — '
      'the step\'s own prime divisors',
      _outside == [2, 11]
      and confinement_exceptions(1_000_000, 44) == [2, 11],
      _outside)

_elig710 = {k for k in range(710) if math.gcd(k, 710) == 1}
_outside = [p for p in LOCAL_PRIMES if (p % 710) not in _elig710]
check('confinement mod 710, re-sieved by hand to 10^6: the only '
      'primes outside the 280 eligible classes are 2, 5, 71',
      _outside == [2, 5, 71]
      and confinement_exceptions(1_000_000, 710) == [2, 5, 71],
      _outside)

_occ = occupancy(1_000_000, 44)
check('occupancy mod 44 at 10^6: all 20 eligible classes '
      'populated, spread 3874..3964 (no favour, Dirichlet '
      'measured not recited)',
      len(_occ) == 20 and min(_occ.values()) == 3874
      and max(_occ.values()) == 3964,
      (min(_occ.values()), max(_occ.values())))

_occ = occupancy(1_000_000, 710)
check('occupancy mod 710 at 10^6: all 280 eligible classes '
      'populated, spread 257..305',
      len(_occ) == 280 and min(_occ.values()) == 257
      and max(_occ.values()) == 305,
      (min(_occ.values()), max(_occ.values())))

_rows = shell_deviation(44, [(3, 500), (5000, 50000)], 500_000)
check('shell ruler, step 44: close in the arms cohere (mean dev '
      '0.085 rad < spacing 0.143); by 5000..50000 the 44-arm '
      'description has washed out (mean dev ~1.59 rad)',
      _rows[0]['mean_abs_dev_rad'] < arm_structure(44)[
          'arm_spacing_rad']
      and _rows[1]['mean_abs_dev_rad'] > 1.5,
      [round(r['mean_abs_dev_rad'], 4) for r in _rows])

_rows = shell_deviation(710, [(5000, 50000)], 500_000)
check('shell ruler, step 710: at 5000..50000 the primes hold '
      'their rays (mean dev 0.0022 rad, a quarter of the 710 '
      'spacing)',
      _rows[0]['mean_abs_dev_rad'] < 0.003,
      round(_rows[0]['mean_abs_dev_rad'], 5))

# ---------------------------------------------------------------------------
# NEGATIVE CONTROLS — a battery that cannot fail proves nothing
# ---------------------------------------------------------------------------

# (a) A wrong eligibility rule (coprime to 45, spent mod 44)
#     forbids classes the primes demonstrably occupy.
_wrong = {k for k in range(44) if math.gcd(k, 45) == 1}
_violations = [p for p in LOCAL_PRIMES[:2000] if (p % 44) not in _wrong]
check('CONTROL (a): the wrong rule (coprime to 45 spent mod 44) '
      'is violated by real primes — eligibility is the step\'s '
      'own totient or it is nothing',
      len(_violations) > 0, _violations[:5])

# (b) A corrupted convergent (354/113) ruins its step: the
#     residual grows by orders of magnitude.
_bad = arm_structure(2 * 354)
check('CONTROL (b): corrupt the numerator 355 -> 354 and the '
      'step\'s residual explodes (|res| > 1 rad vs 6.03e-05) — '
      'the structure belongs to the true convergent',
      abs(_bad['residual_rad']) > 1.0, _bad['residual_rad'])

# (c) A non-convergent step (100) washes out almost at once.
_s100 = arm_structure(100)
check('CONTROL (c): step 100 is no coincidence at all — blur '
      'radius under 12, against 104,218 for step 710',
      _s100['blur_radius'] < 12
      and abs(_s100['residual_rad']) > 0.5,
      (_s100['residual_rad'], _s100['blur_radius']))

# (d) The composite control — the caption's framing, tested:
#     composites occupy the forbidden arms freely, so the empty
#     arms are the primes' own doing.
_prime_set = set(LOCAL_PRIMES)
_comps = [n for n in range(4, 5001) if n not in _prime_set]
_comp_classes = {n % 44 for n in _comps}
check('CONTROL (d): composites ≤ 5000 occupy all 44 classes mod '
      '44, including the 24 non-coprime classes closed to '
      'primes — the skeleton is the integers\', the emptiness '
      'is the primes\'',
      _comp_classes == set(range(44))
      and len([k for k in _comp_classes
               if math.gcd(k, 44) > 1]) == 24)

# (e) The module's own self-checks all stand.
_self = prime_polar_checks()
check('the module self-checks (prime_polar_checks) pass entire: '
      '%d/%d' % (len(_self), len(_self)),
      all(p for _n, p, _g in _self),
      [n for n, p, _g in _self if not p])

print()
failed = [n for n, p, _ in RESULTS if not p]
print('PRIME POLAR PARITY — %d/%d checks PASS%s'
      % (len(RESULTS) - len(failed), len(RESULTS),
         ('; FAILING: ' + '; '.join(failed)) if failed else ''))
sys.exit(1 if failed else 0)

# ===========================================================================
# 93 — Live, Love, and let Love, Live.
# ===========================================================================
