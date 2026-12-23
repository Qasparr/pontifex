#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93

    "Method of Science, Aim of Religion."

STAGGERED LATTICE INSTRVMENT
A Scientific Illuminist instrument for the De Magica Saturni deep dive:
Saturn's 3x3 square, three staves staggered at 20 / 60 / 90 degrees,
their comb-filter frequency response, and a non-convergence metric
that states -- with its proof -- whether the stagger ever settles.

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
XXIII day of December, Dies Mercurii, Sol in Capricorn,
Anno V:xii e.n. (2026 e.v.)

Classification: Enterprise - Educational - Research & Development
Method of Science, Aim of Religion

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR,
All Rights Reserved, Without Prejudice. Right of claim hereby
reserved and coined under the authority of the Living Man.

=====================================================================
THE FOUR-ELEMENT CONTENT TEST (Inputs / Processes / Outputs / Tolerances)
=====================================================================
Inputs
    * A candidate 3x3 square (default: the canonical Saturn square
      4 9 2 / 3 5 7 / 8 1 6).
    * Three stave phase offsets in degrees (default 20, 60, 90).
    * Comb parameters: sample rate (Hz), delay (samples), gain,
      topology (feedforward | feedback), probe frequencies (Hz).
    * Non-convergence parameters: step count and epsilon.

Processes
    1. Square validation: shape, integer type, permutation of 1..9,
       all row / column / diagonal sums, centre, opposite pairs,
       and identity against the canonical Saturn arrangement.
       Reasoning rides with the assignment: a rotated or reflected
       square is still MAGIC (every line sums to 15) but is not
       CANONICAL, so the report carries both verdicts separately
       and never blurs them into one blob.
    2. Stave phasors: each offset becomes a unit phasor
       exp(j*phi).  The lattice seats one stave per square row;
       each cell carries its square value weighted by its row's
       phasor, and a spatial stagger of phi/360 of one cell pitch.
       This phase-to-pitch mapping is a CONSTRUCTED house
       assignment (tier: constructed, not attested antiquity):
       it makes the stagger visible on the lattice without
       claiming any historical source drew it so.
    3. Comb response: feedforward H(z) = 1 + g*z^-D, or feedback
       H(z) = 1 / (1 - g*z^-D), evaluated on the unit circle
       z = exp(j*2*pi*f/fs).  The staggered comb sums one comb
       per stave, each rotated by its stave phase and delayed by
       its stave delay; default delays (4, 9, 2) are the canonical
       square's top row -- again a constructed assignment, chosen
       because three distinct delays keep the staves from
       collapsing into one comb, and the square itself supplies
       them.  Any caller may override the delays.
    4. Non-convergence: the stave state advances by its own
       offsets each step, theta_k(n) = phi_k + n*phi_k.  The
       metric reports the static circular dispersion (1 - R,
       R = resultant length of the mean phasor) AND the dynamic
       step distance between successive states.  Proof of the
       floor: stave k moves along a chord of length
       2*|sin(phi_k/2)| every step, independent of n, so the RMS
       step distance is the constant
       sqrt(mean((2*sin(phi_k/2))^2)).  Unless every offset is a
       whole number of turns, that floor is strictly positive and
       the stagger provably never converges -- it is periodic
       (period = lcm of the reduced denominators of phi_k/360),
       not settling.  The verdict is therefore a theorem about
       the inputs, not a sampling impression.

Outputs
    * Dataclass reports (square, lattice cells, comb points,
      non-convergence) plus a JSON-serialisable summary dict.
    * CLI: a human-readable plate, or --json for the summary.

Tolerances
    * Square arithmetic is exact integer arithmetic: no tolerance.
    * Floating comparisons in the tests use 1e-9 .. 1e-12.
    * Convergence epsilon defaults to 1e-9 on RMS step distance;
      the 20/60/90 stagger's floor is ~1.0199, eleven orders of
      magnitude above epsilon, so the verdict is not marginal.

Falsifiability (what would kill each claim)
    * Square: exhibit a line of the canonical square not summing
      to 15, or a value outside 1..9 -- validation prints it.
    * Comb: measure |H| at DC or at a notch and compare with
      |1+g| / |1-g|; the analytic peak/notch lists are checked
      against direct evaluation in the tests.
    * Non-convergence: exhibit a step whose RMS distance differs
      from the chord formula, or falls below epsilon for
      20/60/90 -- the tests assert neither happens over a full
      36-step period.

93 -- Live, Love, and let Love, Live.
"""

# MECHANISM: standard library only.  The instrument must run on any
# bare Python 3.10+ (Termux on the phone included) with no numpy,
# no network, and no third-party road -- the house rule that a
# third party never gets to gate the work applies to dependencies
# exactly as it applies to training corpora.
from __future__ import annotations

import argparse
import cmath
import json
import math
from dataclasses import dataclass
from fractions import Fraction
from math import gcd
from typing import Iterable, Sequence

# ---------------------------------------------------------------------
# I. THE SATVRN SQVARE
# ---------------------------------------------------------------------
# DOCTRINE: inscriptional orthography governs infrastructure and
# Latin -- V for U in identifiers (SATVRN, SQVARE), ordinary prose
# untouched.  The canonical Saturn square below is the traditional
# 3x3 arrangement (the Lo Shu form): every row, column and diagonal
# sums to the magic constant 15, the whole to 45, centre 5, and
# opposite cells pair to 10.  Those are arithmetic facts the
# validator re-derives; nothing here asks to be believed.
SATVRN_SQVARE: tuple[tuple[int, int, int], ...] = (
    (4, 9, 2),
    (3, 5, 7),
    (8, 1, 6),
)
MAGIC_CONSTANT = 15
SQVARE_TOTAL = 45

# The three stave offsets, degrees.  Reasoning: 20/60/90 are the
# commissioned stagger; their pairwise separations (40, 30, 70)
# are all distinct, so no two staves ever mirror each other, and
# their mean phasor points at ~56.89 degrees -- near, but pointedly
# not on, the middle stave.  That near-miss is the instrument's
# subject: agreement approached, never seated.
STAVE_OFFSETS_DEG: tuple[float, float, float] = (20.0, 60.0, 90.0)

# Default stave delays, samples: the canonical top row (4, 9, 2).
# Constructed assignment, reasoning in the header: distinct delays,
# supplied by the square itself, overridable by any caller.
STAVE_DELAYS_SAMPLES: tuple[int, int, int] = SATVRN_SQVARE[0]


@dataclass(frozen=True)
class SqvareReport:
    """Validation verdict for a candidate 3x3 square.

    MECHANISM: every field is derived, none asserted.  ``is_magic``
    and ``is_canonical`` are separate seats on purpose -- a rotation
    of Saturn's square keeps the magic and loses the canon, and the
    report must be able to say exactly that.
    """

    is_magic: bool
    is_canonical: bool
    is_permutation_1_to_9: bool
    magic_constant: int | None  # the common line sum, else None
    total: int | None
    row_sums: tuple[int, ...]
    col_sums: tuple[int, ...]
    diag_sums: tuple[int, ...]  # (main, anti)
    centre: int | None
    opposite_pairs_sum_to_10: bool
    errors: tuple[str, ...]


def validate_satvrn_sqvare(
    square: Sequence[Sequence[object]] = SATVRN_SQVARE,
) -> SqvareReport:
    """Validate a candidate Saturn square; never raises on bad input.

    MECHANISM: shape and type are checked before any arithmetic, so
    a malformed candidate yields a report naming the fault instead
    of an exception halfway through a sum.  ``bool`` is rejected
    explicitly: in Python ``True == 1``, and a square smuggling
    booleans past the permutation check would be a false witness.
    Floats are rejected even when integral (5.0 is not the integer
    5 seated in the square; the type is part of the claim).
    """
    errors: list[str] = []

    # --- shape seat -------------------------------------------------
    try:
        rows = [tuple(row) for row in square]
    except TypeError:
        rows = []
        errors.append("square is not an iterable of rows")
    if len(rows) != 3 or any(len(row) != 3 for row in rows):
        errors.append(
            f"shape must be 3x3, got {len(rows)} row(s) "
            f"of lengths {[len(r) for r in rows]}"
        )
        return SqvareReport(
            is_magic=False,
            is_canonical=False,
            is_permutation_1_to_9=False,
            magic_constant=None,
            total=None,
            row_sums=(),
            col_sums=(),
            diag_sums=(),
            centre=None,
            opposite_pairs_sum_to_10=False,
            errors=tuple(errors),
        )

    # --- type seat --------------------------------------------------
    flat = [cell for row in rows for cell in row]
    for cell in flat:
        if isinstance(cell, bool) or not isinstance(cell, int):
            errors.append(f"cell {cell!r} is not an integer")
    if errors:
        return SqvareReport(
            is_magic=False,
            is_canonical=False,
            is_permutation_1_to_9=False,
            magic_constant=None,
            total=None,
            row_sums=(),
            col_sums=(),
            diag_sums=(),
            centre=None,
            opposite_pairs_sum_to_10=False,
            errors=tuple(errors),
        )

    grid = tuple(tuple(int(c) for c in row) for row in rows)  # type: ignore[arg-type]

    # --- permutation seat -------------------------------------------
    is_permutation = sorted(flat) == list(range(1, 10))  # type: ignore[type-var]
    if not is_permutation:
        errors.append(
            f"cells {sorted(flat)} are not a permutation of 1..9"  # type: ignore[type-var]
        )

    # --- line-sum seats ---------------------------------------------
    row_sums = tuple(sum(row) for row in grid)
    col_sums = tuple(sum(grid[r][c] for r in range(3)) for c in range(3))
    diag_sums = (
        grid[0][0] + grid[1][1] + grid[2][2],
        grid[0][2] + grid[1][1] + grid[2][0],
    )
    all_lines = row_sums + col_sums + diag_sums
    common = all_lines[0] if len(set(all_lines)) == 1 else None
    if common is None:
        errors.append(
            f"line sums disagree: rows={row_sums} cols={col_sums} "
            f"diags={diag_sums}"
        )

    # A 3x3 permutation of 1..9 with one common line sum is forced to
    # sum 15 (total 45 over three rows); the check is kept explicit
    # so a non-permutation magic square (e.g. all 5s) is reported as
    # line-consistent but NOT a Saturn square.
    is_magic = is_permutation and common == MAGIC_CONSTANT
    if is_permutation and common is not None and common != MAGIC_CONSTANT:
        errors.append(f"magic constant {common} != {MAGIC_CONSTANT}")

    centre = grid[1][1]
    opposite_ok = all(
        grid[r][c] + grid[2 - r][2 - c] == 10
        for r in range(3)
        for c in range(3)
        if (r, c) != (1, 1)
    )

    return SqvareReport(
        is_magic=is_magic,
        is_canonical=grid == SATVRN_SQVARE,
        is_permutation_1_to_9=is_permutation,
        magic_constant=common,
        total=sum(flat),  # type: ignore[arg-type]
        row_sums=row_sums,
        col_sums=col_sums,
        diag_sums=diag_sums,
        centre=centre,
        opposite_pairs_sum_to_10=opposite_ok,
        errors=tuple(errors),
    )


def require_satvrn_sqvare(
    square: Sequence[Sequence[object]] = SATVRN_SQVARE,
) -> SqvareReport:
    """Return the report, or raise ValueError naming every fault.

    DOCTRINE: a gate ships with reasoning and proof -- the exception
    message carries the validator's own error list, so the refusal
    can be checked, not merely obeyed.
    """
    report = validate_satvrn_sqvare(square)
    if not report.is_magic:
        raise ValueError(
            "not a Saturn magic square: " + "; ".join(report.errors)
        )
    return report


# ---------------------------------------------------------------------
# II. THE STAGGERED STAVES
# ---------------------------------------------------------------------
def _check_offsets(offsets_deg: Sequence[float]) -> tuple[float, ...]:
    """Normalise and validate stave offsets.

    MECHANISM: offsets are finite real numbers of degrees, at least
    one stave must exist, and booleans are refused for the same
    reason as in the square.  Values are NOT folded into [0, 360)
    here -- the caller's angle is preserved; folding happens only
    where a phasor is taken, since exp(j*phi) already knows that
    380 degrees and 20 degrees are the same seat.
    """
    offsets = tuple(offsets_deg)
    if not offsets:
        raise ValueError("at least one stave offset is required")
    for offset in offsets:
        if isinstance(offset, bool) or not isinstance(offset, (int, float)):
            raise ValueError(f"offset {offset!r} is not a real number")
        if not math.isfinite(offset):
            raise ValueError(f"offset {offset!r} is not finite")
    return tuple(float(o) for o in offsets)


def stave_phasors(
    offsets_deg: Sequence[float] = STAVE_OFFSETS_DEG,
) -> tuple[complex, ...]:
    """Unit phasor exp(j*phi) for each stave offset."""
    return tuple(
        cmath.exp(1j * math.radians(phi))
        for phi in _check_offsets(offsets_deg)
    )


def pairwise_phase_differences(
    offsets_deg: Sequence[float] = STAVE_OFFSETS_DEG,
) -> tuple[tuple[int, int, float], ...]:
    """(i, j, signed smallest difference phi_j - phi_i in (-180, 180]).

    Reasoning: the separations are the stagger's fingerprint --
    for 20/60/90 they are +40, +70, +30, all distinct, which is
    why no two staves can be mistaken for one another.
    """
    offsets = _check_offsets(offsets_deg)
    out: list[tuple[int, int, float]] = []
    for i in range(len(offsets)):
        for j in range(i + 1, len(offsets)):
            diff = (offsets[j] - offsets[i] + 180.0) % 360.0 - 180.0
            # Fold the -180 boundary to +180 so the range is (-180, 180].
            if diff == -180.0:
                diff = 180.0
            out.append((i, j, diff))
    return tuple(out)


@dataclass(frozen=True)
class LatticeCell:
    """One seated cell of the staggered lattice.

    MECHANISM: ``x`` carries the spatial stagger (column pitch plus
    phi/360 of a pitch, the constructed phase-to-pitch mapping);
    ``weighted_phasor`` carries the cell's square value rotated by
    its stave phase, so the lattice can be summed as a vector
    field and not merely looked at.
    """

    row: int
    col: int
    value: int
    stave_phase_deg: float
    x: float
    y: float
    weighted_phasor: complex


def staggered_lattice(
    square: Sequence[Sequence[object]] = SATVRN_SQVARE,
    offsets_deg: Sequence[float] = STAVE_OFFSETS_DEG,
) -> tuple[LatticeCell, ...]:
    """Seat the square on three staggered staves, one stave per row.

    The square must validate as magic first (require_satvrn_sqvare)
    and exactly three offsets must be given -- one per row.  A
    lattice built on an unvalidated square would inherit a fault
    silently; here the fault stops the build, named.
    """
    require_satvrn_sqvare(square)
    offsets = _check_offsets(offsets_deg)
    if len(offsets) != 3:
        raise ValueError(
            f"the lattice seats one stave per row: need 3 offsets, "
            f"got {len(offsets)}"
        )
    cells: list[LatticeCell] = []
    for r in range(3):
        phi = offsets[r]
        phasor = cmath.exp(1j * math.radians(phi))
        stagger = (phi % 360.0) / 360.0  # fraction of one cell pitch
        for c in range(3):
            value = int(square[r][c])  # type: ignore[arg-type]
            cells.append(
                LatticeCell(
                    row=r,
                    col=c,
                    value=value,
                    stave_phase_deg=phi,
                    x=c + stagger,
                    y=float(r),
                    weighted_phasor=value * phasor,
                )
            )
    return tuple(cells)


# ---------------------------------------------------------------------
# III. THE COMB FILTER
# ---------------------------------------------------------------------
@dataclass(frozen=True)
class CombPoint:
    """Frequency response at one probe frequency."""

    freq_hz: float
    response: complex
    magnitude: float
    magnitude_db: float  # -inf at an exact null; stated, not hidden
    phase_deg: float


def _check_comb(sample_rate_hz: float, delay_samples: int, gain: float,
                kind: str) -> None:
    """Validate comb parameters, with the stability proof inline.

    MECHANISM: feedback H(z) = 1/(1 - g*z^-D) has poles at
    |z| = |g|^(1/D); it is stable iff |g| < 1, so |g| >= 1 is
    refused for feedback with that reason printed.  Feedforward
    1 + g*z^-D is FIR and stable for every finite g, so no bound
    is imposed there -- a gate is set only where the mathematics
    sets one.
    """
    if not math.isfinite(sample_rate_hz) or sample_rate_hz <= 0:
        raise ValueError(f"sample_rate_hz {sample_rate_hz!r} must be > 0")
    if isinstance(delay_samples, bool) or not isinstance(delay_samples, int):
        raise ValueError(f"delay_samples {delay_samples!r} must be an integer")
    if delay_samples < 1:
        raise ValueError(f"delay_samples {delay_samples} must be >= 1")
    if not math.isfinite(gain):
        raise ValueError(f"gain {gain!r} must be finite")
    if kind not in ("feedforward", "feedback"):
        raise ValueError(f"kind {kind!r} must be 'feedforward' or 'feedback'")
    if kind == "feedback" and abs(gain) >= 1.0:
        raise ValueError(
            f"feedback comb with |gain|={abs(gain)} >= 1 is unstable "
            f"(poles on or outside the unit circle)"
        )


def comb_response_at(
    freq_hz: float,
    sample_rate_hz: float = 48000.0,
    delay_samples: int = 4,
    gain: float = 0.5,
    kind: str = "feedforward",
) -> CombPoint:
    """H(exp(j*2*pi*f/fs)) for one comb at one frequency.

    Frequencies outside [0, fs/2] are refused rather than aliased:
    a probe above Nyquist answering with a folded value would be a
    quiet falsehood; the caller is told the boundary instead.
    """
    _check_comb(sample_rate_hz, delay_samples, gain, kind)
    if not math.isfinite(freq_hz) or not (0.0 <= freq_hz <= sample_rate_hz / 2.0):
        raise ValueError(
            f"freq_hz {freq_hz!r} outside [0, {sample_rate_hz / 2.0}] "
            f"(Nyquist)"
        )
    # z^-D on the unit circle: the delay line as a pure rotation.
    z_inv_d = cmath.exp(-2j * math.pi * freq_hz * delay_samples / sample_rate_hz)
    if kind == "feedforward":
        response = 1.0 + gain * z_inv_d
    else:
        response = 1.0 / (1.0 - gain * z_inv_d)
    magnitude = abs(response)
    return CombPoint(
        freq_hz=float(freq_hz),
        response=response,
        magnitude=magnitude,
        magnitude_db=20.0 * math.log10(magnitude) if magnitude > 0 else -math.inf,
        phase_deg=math.degrees(cmath.phase(response)),
    )


def comb_frequency_response(
    freqs_hz: Iterable[float],
    sample_rate_hz: float = 48000.0,
    delay_samples: int = 4,
    gain: float = 0.5,
    kind: str = "feedforward",
) -> tuple[CombPoint, ...]:
    """Comb response over a probe set, order preserved."""
    return tuple(
        comb_response_at(f, sample_rate_hz, delay_samples, gain, kind)
        for f in freqs_hz
    )


def comb_peaks_and_notches(
    sample_rate_hz: float = 48000.0,
    delay_samples: int = 4,
    gain: float = 0.5,
    kind: str = "feedforward",
) -> tuple[tuple[float, ...], tuple[float, ...]]:
    """Analytic (peak_freqs, notch_freqs) within [0, fs/2].

    MECHANISM: |H| is extremised where z^-D = +/-1, i.e. at
    f = k*fs/(2D).  Even k (z^-D = +1) gives |1+g| feedforward /
    1/|1-g| feedback; odd k gives |1-g| / 1/|1+g|.  Which seat is
    peak and which notch turns on the sign of g, so both are
    derived from g, never assumed.  g = 0 is the degenerate comb
    (flat unity): no peaks, no notches, stated as empty tuples.
    """
    _check_comb(sample_rate_hz, delay_samples, gain, kind)
    if gain == 0.0:
        return ((), ())
    even: list[float] = []  # z^-D = +1
    odd: list[float] = []   # z^-D = -1
    k = 0
    while True:
        f = k * sample_rate_hz / (2.0 * delay_samples)
        if f > sample_rate_hz / 2.0:
            break
        (even if k % 2 == 0 else odd).append(f)
        k += 1
    # For g > 0 the even seat is the peak in both topologies;
    # for g < 0 the seats exchange.  (Feedback mirrors feedforward
    # because 1/|1-g| > 1/|1+g| exactly when |1+g| > |1-g|.)
    if gain > 0:
        return (tuple(even), tuple(odd))
    return (tuple(odd), tuple(even))


def staggered_comb_response(
    freqs_hz: Iterable[float],
    sample_rate_hz: float = 48000.0,
    delays_samples: Sequence[int] = STAVE_DELAYS_SAMPLES,
    gain: float = 0.5,
    kind: str = "feedforward",
    offsets_deg: Sequence[float] = STAVE_OFFSETS_DEG,
) -> tuple[CombPoint, ...]:
    """Mean of the three stave combs, each rotated by its phase.

    H_stagger(f) = (1/N) * sum_k exp(j*phi_k) * H_k(f)

    Reasoning: the 1/N keeps the staggered instrument on the same
    scale as a single comb, so magnitudes compare honestly; the
    phase rotation is the stagger itself, seated in the spectrum
    where it can be measured rather than admired.
    """
    offsets = _check_offsets(offsets_deg)
    delays = tuple(delays_samples)
    if len(delays) != len(offsets):
        raise ValueError(
            f"one delay per stave required: {len(delays)} delays for "
            f"{len(offsets)} staves"
        )
    phasors = stave_phasors(offsets)
    points: list[CombPoint] = []
    for freq in freqs_hz:
        total = 0j
        for phasor, delay in zip(phasors, delays):
            total += phasor * comb_response_at(
                freq, sample_rate_hz, delay, gain, kind
            ).response
        response = total / len(offsets)
        magnitude = abs(response)
        points.append(
            CombPoint(
                freq_hz=float(freq),
                response=response,
                magnitude=magnitude,
                magnitude_db=(
                    20.0 * math.log10(magnitude) if magnitude > 0 else -math.inf
                ),
                phase_deg=math.degrees(cmath.phase(response)),
            )
        )
    return tuple(points)


# ---------------------------------------------------------------------
# IV. THE NON-CONVERGENCE METRIC
# ---------------------------------------------------------------------
@dataclass(frozen=True)
class NonConvergenceReport:
    """Static dispersion + dynamic step floor for a stagger.

    DOCTRINE: ``converged`` is a verdict with its proof attached --
    ``step_floor`` is the exact constant RMS step distance (chord
    formula, header §IV), so any reader can check the verdict
    against epsilon without trusting the simulation.  ``period_steps``
    states when the state exactly repeats: the stagger is a cycle,
    and a cycle that never rests is the finding, printed plainly.
    """

    offsets_deg: tuple[float, ...]
    resultant_length: float        # R of the mean phasor, in [0, 1]
    circular_dispersion: float     # 1 - R; 0 = perfect agreement
    mean_phase_deg: float
    step_floor: float              # exact RMS step distance, every step
    observed_min_step: float
    observed_max_step: float
    period_steps: int
    steps_observed: int
    epsilon: float
    converged: bool
    verdict: str


def _period_steps(offsets: tuple[float, ...]) -> int:
    """Exact repeat period of theta_k(n) = phi_k + n*phi_k.

    MECHANISM: stave k returns to its seat after n steps iff
    n*phi_k is a whole number of turns; with phi_k/360 reduced to
    p/q that first happens at n = q.  The whole stagger repeats at
    lcm of the q's: for 20/60/90, q = 18, 6, 4, lcm = 36.  Float
    offsets are read through Fraction.limit_denominator so that
    e.g. 0.1 degrees means the decimal the caller wrote.
    """
    period = 1
    for phi in offsets:
        q = Fraction(phi / 360.0).limit_denominator(10**6).denominator
        period = period * q // gcd(period, q)
    return period


def non_convergence_metric(
    offsets_deg: Sequence[float] = STAVE_OFFSETS_DEG,
    steps: int = 36,
    epsilon: float = 1e-9,
) -> NonConvergenceReport:
    """Measure whether a stagger settles, and prove the answer.

    Static seat: R and 1-R describe agreement at rest -- for
    20/60/90, R ~= 0.8786, dispersion ~= 0.1214: the staves lean
    together without agreeing.  Dynamic seat: each step advances
    every stave by its own offset; the RMS distance between
    successive states is observed over ``steps`` steps and checked
    against the exact chord floor.  Convergence requires the floor
    itself to lie below epsilon, which happens iff every offset is
    a whole number of turns -- the one case where the stagger is
    no stagger at all.
    """
    offsets = _check_offsets(offsets_deg)
    if isinstance(steps, bool) or not isinstance(steps, int) or steps < 1:
        raise ValueError(f"steps {steps!r} must be a positive integer")
    if not math.isfinite(epsilon) or epsilon <= 0:
        raise ValueError(f"epsilon {epsilon!r} must be > 0")

    phasors = stave_phasors(offsets)
    mean_phasor = sum(phasors) / len(phasors)
    resultant = abs(mean_phasor)

    # Exact floor: chord length per stave, RMS over staves.
    step_floor = math.sqrt(
        sum((2.0 * math.sin(math.radians(phi) / 2.0)) ** 2 for phi in offsets)
        / len(offsets)
    )

    # Observed steps: state(n) = phasors rotated by n*phi_k.  This is
    # the empirical seat; the tests assert it matches the floor at
    # every step, which is the falsifiable joint between proof and
    # observation.
    observed: list[float] = []
    previous = phasors
    for n in range(1, steps + 1):
        state = tuple(
            cmath.exp(1j * math.radians(phi * (n + 1))) for phi in offsets
        )
        observed.append(
            math.sqrt(
                sum(abs(a - b) ** 2 for a, b in zip(state, previous))
                / len(offsets)
            )
        )
        previous = state

    converged = step_floor < epsilon
    verdict = (
        "CONVERGED: every offset is a whole number of turns; "
        "the stagger rests."
        if converged
        else (
            f"NON-CONVERGENT: RMS step floor {step_floor:.6f} >= "
            f"epsilon {epsilon:g} at every step; the stagger cycles "
            f"with period {_period_steps(offsets)} steps and never rests."
        )
    )
    return NonConvergenceReport(
        offsets_deg=offsets,
        resultant_length=resultant,
        circular_dispersion=1.0 - resultant,
        mean_phase_deg=math.degrees(cmath.phase(mean_phasor)),
        step_floor=step_floor,
        observed_min_step=min(observed),
        observed_max_step=max(observed),
        period_steps=_period_steps(offsets),
        steps_observed=steps,
        epsilon=epsilon,
        converged=converged,
        verdict=verdict,
    )


# ---------------------------------------------------------------------
# V. SUMMARY + CLI
# ---------------------------------------------------------------------
def summarize(
    sample_rate_hz: float = 48000.0,
    gain: float = 0.5,
    probe_freqs_hz: Sequence[float] = (0.0, 1000.0, 3000.0, 6000.0, 12000.0),
) -> dict:
    """The whole instrument on one JSON-serialisable plate."""
    square = validate_satvrn_sqvare()
    cells = staggered_lattice()
    metric = non_convergence_metric()
    staggered = staggered_comb_response(
        probe_freqs_hz, sample_rate_hz=sample_rate_hz, gain=gain
    )
    peaks, notches = comb_peaks_and_notches(
        sample_rate_hz, STAVE_DELAYS_SAMPLES[0], gain
    )
    return {
        "instrument": "staggered-lattice",
        "satvrn_sqvare": {
            "grid": [list(row) for row in SATVRN_SQVARE],
            "is_magic": square.is_magic,
            "is_canonical": square.is_canonical,
            "magic_constant": square.magic_constant,
            "total": square.total,
            "row_sums": list(square.row_sums),
            "col_sums": list(square.col_sums),
            "diag_sums": list(square.diag_sums),
            "centre": square.centre,
            "opposite_pairs_sum_to_10": square.opposite_pairs_sum_to_10,
            "errors": list(square.errors),
        },
        "staves": {
            "offsets_deg": list(STAVE_OFFSETS_DEG),
            "delays_samples": list(STAVE_DELAYS_SAMPLES),
            "pairwise_differences_deg": [
                {"i": i, "j": j, "diff_deg": d}
                for i, j, d in pairwise_phase_differences()
            ],
            "lattice_weighted_sum": {
                "real": sum(c.weighted_phasor for c in cells).real,
                "imag": sum(c.weighted_phasor for c in cells).imag,
            },
        },
        "comb": {
            "sample_rate_hz": sample_rate_hz,
            "gain": gain,
            "kind": "feedforward",
            "stave0_peaks_hz": list(peaks),
            "stave0_notches_hz": list(notches),
            "staggered_response": [
                {
                    "freq_hz": p.freq_hz,
                    "magnitude": p.magnitude,
                    "magnitude_db": p.magnitude_db,
                    "phase_deg": p.phase_deg,
                }
                for p in staggered
            ],
        },
        "non_convergence": {
            "resultant_length_R": metric.resultant_length,
            "circular_dispersion_1_minus_R": metric.circular_dispersion,
            "mean_phase_deg": metric.mean_phase_deg,
            "step_floor_rms": metric.step_floor,
            "observed_min_step": metric.observed_min_step,
            "observed_max_step": metric.observed_max_step,
            "period_steps": metric.period_steps,
            "converged": metric.converged,
            "verdict": metric.verdict,
        },
    }


def main(argv: Sequence[str] | None = None) -> int:
    """CLI plate.  --json for the machine seat, plain text otherwise."""
    parser = argparse.ArgumentParser(
        description="Staggered lattice instrument: Saturn square, "
        "20/60/90 staves, comb response, non-convergence metric."
    )
    parser.add_argument("--json", action="store_true",
                        help="emit the summary as JSON")
    parser.add_argument("--sample-rate", type=float, default=48000.0)
    parser.add_argument("--gain", type=float, default=0.5)
    args = parser.parse_args(argv)

    summary = summarize(sample_rate_hz=args.sample_rate, gain=args.gain)
    if args.json:
        print(json.dumps(summary, indent=2))
        return 0

    sq = summary["satvrn_sqvare"]
    nc = summary["non_convergence"]
    print("93")
    print("STAGGERED LATTICE INSTRVMENT -- De Magica Saturni")
    print(f"Saturn square magic={sq['is_magic']} canonical="
          f"{sq['is_canonical']} constant={sq['magic_constant']} "
          f"total={sq['total']} centre={sq['centre']}")
    print(f"Staves offsets={list(STAVE_OFFSETS_DEG)} deg, "
          f"delays={list(STAVE_DELAYS_SAMPLES)} samples")
    print(f"Resultant R={nc['resultant_length_R']:.6f} "
          f"dispersion={nc['circular_dispersion_1_minus_R']:.6f} "
          f"mean phase={nc['mean_phase_deg']:.4f} deg")
    print(nc["verdict"])
    print("Staggered comb (feedforward, gain "
          f"{args.gain}, fs {args.sample_rate:g} Hz):")
    for point in summary["comb"]["staggered_response"]:
        print(f"  {point['freq_hz']:>9.1f} Hz  |H|={point['magnitude']:.6f}"
              f"  {point['magnitude_db']:+.3f} dB  "
              f"phase={point['phase_deg']:+.3f} deg")
    print("93 -- Live, Love, and let Love, Live.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
