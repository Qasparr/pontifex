#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93

    "Method of Science, Aim of Religion."

    GOLDEN-ANGLE TREE -- a measuring instrument for the Deep Dive
    =============================================================

    Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
    (Greek, -ARR, All Rights Reserved, Without Prejudice)
    All Rights Reserved without Prejudice.
    Under the Authority of the Living Man, standing in his Reservation.
    EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
    SPDX: LicenseRef-EE-ARR-FR-1.2

    Date of striking: 2026-12-23 (civil), Kalamazoo bench.
    Classification: Enterprise - Educational - Research & Development.

EPIGRAPH (the claim under audit, as summarized from the MathPulse reel)
----------------------------------------------------------------------
    A fractal tree whose branch turn is the golden angle
    137.5077640... degrees, whose branch length ratio is 1/phi, and
    whose branch counts per level are 1, 32, 224, 1120, 3360, 6720 --
    11,457 branches in all.

WHAT THIS INSTRUMENT DOES (Inputs / Processes / Outputs / Tolerances)
---------------------------------------------------------------------
Inputs:    the claim's own numbers -- golden angle, ratio 1/phi,
           branching factors 32, 7, 5, 3, 2 -- and three rational
           rival angles (137.5, 135, 144 degrees) for contrast.
Processes: (1) exact golden angle in closed form and 50-digit Decimal;
           (2) Vogel phyllotaxis points n = 1..2000 with angular-gap
               and nearest-neighbour packing statistics per angle;
           (3) a tree generator reproducing the claimed counts, with
               total-length sum and canopy-radius bound;
           (4) continued fractions of phi and of the golden turn,
               Fibonacci convergents, and a three-distance check;
           (5) an ABC-notation spiral melody: golden-angle step mapped
               to pitch.
Outputs:   a printed report (or JSON with --json) of exact numbers,
           and phyllotaxis_spiral.abc beside this file (--write-abc).
Tolerances: float64 arithmetic throughout except the Decimal angle;
           angular identity judged at 1e-9 degrees; every headline
           number is pinned by test_golden_angle_tree.py.

DOCTRINE NOTE -- why the golden angle cannot align (the proof, not
the picture): the golden turn as a fraction of a full circle is
    alpha / 360 = 1 / phi^2 = (3 - sqrt(5)) / 2,
which is irrational because sqrt(5) is irrational.  Hence n * alpha
is never a whole number of turns for any integer n > 0: no two
Vogel points ever share a direction, at any n, ever.  The finite
statistics below only *illustrate* that theorem at n = 2000; they
do not replace it.  A gate without its proof is a claim; this one
ships with both.

    93 -- Live, Love, and let Love, Live.
"""

from __future__ import annotations

import argparse
import json
import math
from dataclasses import dataclass
from decimal import Decimal, getcontext
from fractions import Fraction
from pathlib import Path

# ----------------------------------------------------------------------
# I.  THE CONSTANTS -- phi, the golden angle, the claimed tree shape
# ----------------------------------------------------------------------
# MECHANISM: phi is defined by phi^2 = phi + 1, phi > 0, whose closed
# form is (1 + sqrt(5)) / 2.  The golden angle is the smaller arc that
# divides a circle in golden ratio: 360 / phi^2 degrees, equivalently
# 180 * (3 - sqrt(5)).  Both forms are kept: the first shows the
# geometry, the second is the one fed to Decimal for exact digits.
PHI: float = (1.0 + math.sqrt(5.0)) / 2.0
GOLDEN_ANGLE_DEG: float = 360.0 / PHI**2
GOLDEN_TURN: float = 1.0 / PHI**2  # golden angle as a fraction of a turn

# The reel's branching factors, level by level.  Cumulative products
# give the claimed counts: 1, 32, 224, 1120, 3360, 6720.
BRANCHING_FACTORS: tuple[int, ...] = (32, 7, 5, 3, 2)
LENGTH_RATIO: float = 1.0 / PHI

# Rational rivals.  DOCTRINE: these are not straw men -- as fractions
# of a turn they are 55/144, 3/8 and 2/5, which are *convergents* of
# the golden turn's continued fraction (see section IV).  Each rival
# is the golden spiral frozen at one Fibonacci denominator, and each
# therefore collapses into exactly that many spokes.
RIVAL_ANGLES_DEG: tuple[float, ...] = (137.5, 135.0, 144.0)


def golden_angle_decimal(prec: int = 50) -> Decimal:
    """Golden angle in degrees to ``prec`` significant digits.

    MECHANISM: Decimal's sqrt is correctly rounded at the working
    precision, so 180 * (3 - sqrt(5)) yields trustworthy digits far
    beyond float64 -- the reel's "137.5077640..." made exact:
    137.507764050037854646348739628370...
    """
    getcontext().prec = prec
    return Decimal(180) * (Decimal(3) - Decimal(5).sqrt())


# ----------------------------------------------------------------------
# II.  VOGEL PHYLLOTAXIS -- points, angular gaps, packing quality
# ----------------------------------------------------------------------
# MECHANISM: Vogel's model places seed n at polar coordinates
# (r, theta) = (c * sqrt(n), n * alpha).  The sqrt(n) radius makes
# every seed own the same area (pi * c^2), so packing quality is
# decided entirely by the angle alpha.  We fix c = 1.

def vogel_points(alpha_deg: float, n_max: int = 2000, c: float = 1.0):
    """Return [(x, y), ...] for seeds n = 1..n_max at turn ``alpha_deg``."""
    return [
        (
            c * math.sqrt(n) * math.cos(math.radians(n * alpha_deg)),
            c * math.sqrt(n) * math.sin(math.radians(n * alpha_deg)),
        )
        for n in range(1, n_max + 1)
    ]


def angular_gaps_deg(alpha_deg: float, n_max: int = 2000) -> list[float]:
    """Sorted-direction gaps (degrees) between the n_max seed headings.

    MECHANISM: headings n*alpha mod 360 are sorted on the circle; the
    gaps between consecutive headings (wrapping past 360) sum to 360.
    A zero gap is an exact alignment -- two seeds on one spoke.
    """
    headings = sorted((n * alpha_deg) % 360.0 for n in range(1, n_max + 1))
    gaps = [headings[i + 1] - headings[i] for i in range(len(headings) - 1)]
    gaps.append(headings[0] + 360.0 - headings[-1])
    return gaps


def _mean_sd(values: list[float]) -> tuple[float, float]:
    mean = sum(values) / len(values)
    var = sum((v - mean) ** 2 for v in values) / len(values)
    return mean, math.sqrt(var)


def nearest_neighbour_distances(points: list[tuple[float, float]]) -> list[float]:
    """Exact Euclidean nearest-neighbour distance for every point.

    MECHANISM: a uniform grid hash (cell 2.0, wider than any Vogel
    neighbour distance at c = 1) with expanding-ring search.  The
    ring search stops only when every unsearched cell is provably
    farther than the best candidate found, so results are exact --
    verified against brute force in the tests -- while staying fast
    at n = 2000 in pure stdlib Python.
    """
    cell = 2.0
    grid: dict[tuple[int, int], list[int]] = {}
    for idx, (x, y) in enumerate(points):
        grid.setdefault((math.floor(x / cell), math.floor(y / cell)), []).append(idx)

    distances: list[float] = []
    for idx, (x, y) in enumerate(points):
        cx, cy = math.floor(x / cell), math.floor(y / cell)
        best_sq = math.inf
        ring = 0
        while True:
            for gx in range(cx - ring, cx + ring + 1):
                for gy in range(cy - ring, cy + ring + 1):
                    if max(abs(gx - cx), abs(gy - cy)) != ring:
                        continue  # interior already searched in prior rings
                    for j in grid.get((gx, gy), ()):
                        if j == idx:
                            continue
                        dx = points[j][0] - x
                        dy = points[j][1] - y
                        d_sq = dx * dx + dy * dy
                        if d_sq < best_sq:
                            best_sq = d_sq
            # Any point in a farther ring is at least ring*cell away
            # (the point sits inside its own cell, so ring r cells are
            # >= (r-1)*cell from it; using ring*cell after searching
            # ring `ring` is the safe, conservative bound).
            if best_sq < (ring * cell) ** 2 and ring >= 1:
                break
            ring += 1
        distances.append(math.sqrt(best_sq))
    return distances


@dataclass(frozen=True)
class PackingStats:
    """Packing quality of one divergence angle at a fixed seed count."""

    alpha_deg: float
    n: int
    distinct_directions: int  # headings distinct at 1e-9 degrees
    zero_gaps: int  # exact alignments (spokes shared)
    gap_min_deg: float
    gap_max_deg: float
    gap_mean_deg: float
    gap_sd_deg: float
    gap_cv: float  # sd / mean: 0 = perfectly even angular spacing
    nn_min: float
    nn_max: float
    nn_mean: float
    nn_sd: float
    nn_cv: float  # sd / mean of nearest-neighbour distance


def packing_stats(alpha_deg: float, n_max: int = 2000) -> PackingStats:
    """Angular-gap and nearest-neighbour statistics for one angle."""
    gaps = angular_gaps_deg(alpha_deg, n_max)
    gap_mean, gap_sd = _mean_sd(gaps)
    headings = [(n * alpha_deg) % 360.0 for n in range(1, n_max + 1)]
    distinct = len({round(h, 9) for h in headings})
    nn = nearest_neighbour_distances(vogel_points(alpha_deg, n_max))
    nn_mean, nn_sd = _mean_sd(nn)
    return PackingStats(
        alpha_deg=alpha_deg,
        n=n_max,
        distinct_directions=distinct,
        zero_gaps=sum(1 for g in gaps if g < 1e-9),
        gap_min_deg=min(gaps),
        gap_max_deg=max(gaps),
        gap_mean_deg=gap_mean,
        gap_sd_deg=gap_sd,
        gap_cv=gap_sd / gap_mean,
        nn_min=min(nn),
        nn_max=max(nn),
        nn_mean=nn_mean,
        nn_sd=nn_sd,
        nn_cv=nn_sd / nn_mean,
    )


def rational_period(alpha_deg: Fraction) -> int:
    """Spoke count of a rational angle: denominator of alpha/360 reduced.

    MECHANISM: if alpha/360 = p/q in lowest terms, heading n+q repeats
    heading n exactly, so the spiral has exactly q distinct directions
    forever.  137.5 deg -> 55/144 -> 144 spokes; 135 -> 3/8 -> 8;
    144 -> 2/5 -> 5.  The golden angle has no such q (irrational).
    """
    return (alpha_deg / 360).denominator


# ----------------------------------------------------------------------
# III.  THE TREE -- counts, lengths, canopy bound
# ----------------------------------------------------------------------
# MECHANISM: level 0 is the trunk (1 segment, length L0).  Each segment
# at level k bears BRANCHING_FACTORS[k] children of length
# L0 * (1/phi)^(k+1).  Embedding convention (stated, not smuggled):
# children fan around the parent heading, successive siblings separated
# by exactly the golden angle, the fan centred on the parent heading:
# heading_child = heading_parent + (j - (m-1)/2) * alpha.
# Counts, lengths and the canopy bound do not depend on this choice;
# only the realised tip positions do.

@dataclass(frozen=True)
class Segment:
    level: int
    start: tuple[float, float]
    end: tuple[float, float]
    heading_deg: float
    length: float
    parent_index: int  # -1 for the trunk
    child_index: int  # sibling position j; 0 for the trunk


def generate_tree(trunk_length: float = 1.0) -> list[Segment]:
    """Generate all 11,457 segments of the claimed tree (trunk up)."""
    trunk = Segment(
        level=0,
        start=(0.0, 0.0),
        end=(0.0, trunk_length),
        heading_deg=90.0,
        length=trunk_length,
        parent_index=-1,
        child_index=0,
    )
    segments: list[Segment] = [trunk]
    frontier: list[int] = [0]  # indices into `segments`
    for level, factor in enumerate(BRANCHING_FACTORS, start=1):
        length = trunk_length * LENGTH_RATIO**level
        next_frontier: list[int] = []
        for parent_index in frontier:
            parent = segments[parent_index]
            for j in range(factor):
                heading = parent.heading_deg + (j - (factor - 1) / 2.0) * GOLDEN_ANGLE_DEG
                end = (
                    parent.end[0] + length * math.cos(math.radians(heading)),
                    parent.end[1] + length * math.sin(math.radians(heading)),
                )
                segments.append(
                    Segment(level, parent.end, end, heading, length, parent_index, j)
                )
                next_frontier.append(len(segments) - 1)
        frontier = next_frontier
    return segments


def level_counts() -> list[int]:
    """Branch counts per level from the factors alone: [1,32,224,...]."""
    counts = [1]
    for factor in BRANCHING_FACTORS:
        counts.append(counts[-1] * factor)
    return counts


def tree_totals(trunk_length: float = 1.0) -> dict:
    """Counts, per-level total length, grand total, canopy bound.

    MECHANISM: total length is sum over levels of
    count_k * L0 * (1/phi)^k.  Every level's total *grows* (each
    factor/phi > 1: 19.78, 4.33, 3.09, 1.85, 1.24), so the finest
    twigs carry the most wood: level 5 alone is ~41% of all length.
    The canopy radius bound is the straight-line path sum
    L0 * sum_{k=0..5} (1/phi)^k = 2.4721359550 * L0 by the triangle
    inequality -- no tip can lie farther from the base, whatever the
    headings.  Extended to infinitely many levels the bound is
    L0 / (1 - 1/phi) = phi^2 * L0 = 2.6180339887 * L0 exactly.
    """
    counts = level_counts()
    per_level_length = [
        count * trunk_length * LENGTH_RATIO**level
        for level, count in enumerate(counts)
    ]
    segments = generate_tree(trunk_length)
    tip_radii = [math.hypot(*seg.end) for seg in segments if seg.level == len(BRANCHING_FACTORS)]
    return {
        "counts_per_level": counts,
        "total_branches": sum(counts),
        "segment_length_per_level": [
            trunk_length * LENGTH_RATIO**level for level in range(len(counts))
        ],
        "total_length_per_level": per_level_length,
        "total_length": sum(per_level_length),
        "canopy_radius_bound": trunk_length
        * sum(LENGTH_RATIO**k for k in range(len(counts))),
        "canopy_radius_bound_infinite_levels": trunk_length * PHI**2,
        "realised_max_tip_radius": max(tip_radii),
        "realised_mean_tip_radius": sum(tip_radii) / len(tip_radii),
    }


# ----------------------------------------------------------------------
# IV.  CONTINUED FRACTIONS, FIBONACCI CONVERGENTS, THREE DISTANCES
# ----------------------------------------------------------------------
# MECHANISM: phi = [1; 1, 1, 1, ...] -- every partial quotient is 1,
# the smallest possible, which is the precise sense in which phi is
# the hardest irrational to approximate by rationals (Hurwitz:
# |phi - p/q| > 1/(sqrt(5) q^2) for all p/q, and sqrt(5) is best
# possible, attained in the limit by phi's convergents).
# The golden turn 1/phi^2 = [0; 2, 1, 1, 1, ...]; its convergents are
# Fibonacci ratios 1/2, 1/3, 2/5, 3/8, 5/13, ..., 55/144, ... -- the
# three rival angles are three of them, frozen.

def fibonacci(count: int) -> list[int]:
    """First ``count`` Fibonacci numbers F_1=1, F_2=1, F_3=2, ..."""
    fibs = [1, 1]
    while len(fibs) < count:
        fibs.append(fibs[-1] + fibs[-2])
    return fibs[:count]


def phi_convergents(count: int = 10) -> list[dict]:
    """Convergents F_{k+1}/F_k of phi with signed error and q^2*|error|.

    The scaled error q^2 * |phi - p/q| tends to 1/sqrt(5) =
    0.4472135955 from alternating sides -- the Hurwitz constant made
    visible.  No irrational admits a smaller limiting constant.
    """
    fibs = fibonacci(count + 1)
    rows = []
    for k in range(count):
        p, q = fibs[k + 1], fibs[k]
        err = p / q - PHI
        rows.append(
            {
                "p": p,
                "q": q,
                "value": p / q,
                "signed_error": err,
                "q_squared_abs_error": q * q * abs(err),
            }
        )
    return rows


def golden_turn_convergents(count: int = 10) -> list[Fraction]:
    """Convergents of the golden turn [0; 2, 1, 1, ...] as Fractions.

    MECHANISM: standard recurrence p_k = a_k p_{k-1} + p_{k-2} with
    partial quotients [0, 2, 1, 1, 1, ...].  Yields 0/1, 1/2, 1/3,
    2/5, 3/8, 5/13, 8/21, 13/34, 21/55, 34/89, 55/144, ... -- note
    2/5 = 144 deg, 3/8 = 135 deg, 55/144 = 137.5 deg exactly: the
    rivals of section II, seated in their true family.
    """
    partials = [0, 2] + [1] * (count - 2)
    p_prev, p_cur = 0, 1  # p_{-2}, p_{-1} seeds for the recurrence
    q_prev, q_cur = 1, 0
    convergents: list[Fraction] = []
    for a in partials[:count]:
        p_prev, p_cur = p_cur, a * p_cur + p_prev
        q_prev, q_cur = q_cur, a * q_cur + q_prev
        convergents.append(Fraction(p_cur, q_cur))
    return convergents


def three_distance_gaps(n_points: int, turn: float = GOLDEN_TURN) -> list[float]:
    """Distinct gap lengths (in turns) among {k*turn mod 1}, k=0..n-1.

    MECHANISM: the three-distance theorem (Steinhaus conjecture,
    proved by Slater) says points of an irrational rotation cut the
    circle into arcs of at most three distinct lengths, the largest
    being the sum of the other two.  For the golden turn the three
    lengths stand in golden ratio to one another.  Returned sorted,
    clustered at 1e-9 turns.
    """
    points = sorted((k * turn) % 1.0 for k in range(n_points))
    gaps = sorted(
        [points[i + 1] - points[i] for i in range(len(points) - 1)]
        + [points[0] + 1.0 - points[-1]]
    )
    distinct: list[float] = []
    for gap in gaps:
        if not distinct or abs(gap - distinct[-1]) > 1e-9:
            distinct.append(gap)
    return distinct


# ----------------------------------------------------------------------
# V.  THE SPIRAL MELODY -- golden-angle step mapped to pitch (ABC)
# ----------------------------------------------------------------------
# MECHANISM: one golden turn is 0.381966... of a circle; read as a
# fraction of an octave it is 12 / phi^2 = 4.5835921350 semitones
# (458.36 cents -- between a major third and a perfect fourth, and
# irrational, so the pitch spiral never exactly repeats a pitch
# class).  Note n sounds at base + n * step semitones, quantized to
# the nearest semitone (error <= 50 cents against the ideal) and
# reflected into a two-octave band so a human voice can sing what
# the sunflower grows.  Reflection is disclosed here and in the ABC
# header; the unquantized spiral itself is unbounded and unrepeating.

SEMITONE_STEP: float = 12.0 / PHI**2
MELODY_BASE_MIDI: int = 60  # middle C
MELODY_BAND_SEMITONES: int = 24  # two octaves, reflected


def _reflect_into_band(semitones: int, band: int = MELODY_BAND_SEMITONES) -> int:
    """Triangle-wave fold of an integer semitone offset into [0, band]."""
    period = 2 * band
    folded = semitones % period
    return folded if folded <= band else period - folded


def spiral_melody_midi(note_count: int = 56) -> list[int]:
    """MIDI notes of the golden spiral: 56 eighth-notes = 7 bars of 4/4."""
    return [
        MELODY_BASE_MIDI + _reflect_into_band(round(n * SEMITONE_STEP))
        for n in range(note_count)
    ]


_ABC_PITCH_CLASSES = ["C", "^C", "D", "^D", "E", "F", "^F", "G", "^G", "A", "^A", "B"]


def midi_to_abc(midi: int) -> str:
    """ABC token for a MIDI note (60 = C, 72 = c, 84 = c')."""
    name = _ABC_PITCH_CLASSES[midi % 12]
    octave = midi // 12 - 1  # MIDI 60 -> octave 4
    if octave == 4:
        return name
    if octave == 5:
        return name.lower()
    if octave == 6:
        return name.lower() + "'"
    if octave == 3:
        return name + ","
    raise ValueError(f"MIDI {midi} outside the melody band")


def spiral_melody_abc(note_count: int = 56) -> str:
    """The spiral melody as an ABC-notation text (see header comments)."""
    notes = [midi_to_abc(m) for m in spiral_melody_midi(note_count)]
    bars = [" ".join(notes[i : i + 8]) for i in range(0, len(notes), 8)]
    body = " | ".join(bars) + " |]"
    lines = [
        "% Phyllotaxis Spiral -- golden-angle step mapped to pitch",
        "% Authorship attributed exclusively to Johnathan 'Qasparr' Monroe",
        "% (Greek, -ARR, All Rights Reserved, Without Prejudice)",
        "% All Rights Reserved without Prejudice.",
        "% Under the Authority of the Living Man, standing in his Reservation.",
        "% EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause",
        "% Mapping: note n = middle C + round(n * 12/phi^2) semitones,",
        "% 12/phi^2 = 4.5835921350 semitones (458.36 cents) per golden turn,",
        "% quantized to the nearest semitone (<= 50 cents from ideal) and",
        "% reflected into a two-octave band (C4..C6) for a singable line.",
        "% The unquantized spiral never repeats a pitch class: the step",
        "% is irrational, as the golden angle itself never aligns.",
        "X:1",
        "T:Phyllotaxis Spiral (Golden-Angle Melody)",
        "C:Johnathan 'Qasparr' Monroe",
        "M:4/4",
        "L:1/8",
        "Q:1/4=93",
        "K:C",
        body,
        "% 93 -- Live, Love, and let Love, Live.",
        "",
    ]
    return "\n".join(lines)


# ----------------------------------------------------------------------
# VI.  REPORT -- every number the Deep Dive needs, from the instrument
# ----------------------------------------------------------------------

def build_report(n_max: int = 2000) -> dict:
    """Assemble the full numeric report as plain data (JSON-ready)."""
    angles = [GOLDEN_ANGLE_DEG, *RIVAL_ANGLES_DEG]
    packing = [packing_stats(alpha, n_max).__dict__ for alpha in angles]
    return {
        "phi": PHI,
        "golden_angle_deg_float": GOLDEN_ANGLE_DEG,
        "golden_angle_deg_decimal_50": str(golden_angle_decimal(50)),
        "golden_turn_fraction": GOLDEN_TURN,
        "rival_periods_spokes": {
            "137.5": rational_period(Fraction(275, 2)),
            "135": rational_period(Fraction(135)),
            "144": rational_period(Fraction(144)),
        },
        "packing_n": n_max,
        "packing": packing,
        "tree": tree_totals(1.0),
        "phi_convergents": phi_convergents(10),
        "golden_turn_convergents": [str(f) for f in golden_turn_convergents(12)],
        "three_distance": {
            str(n): three_distance_gaps(n) for n in (10, 100, 500, 2000)
        },
        "melody_semitone_step": SEMITONE_STEP,
        "melody_midi": spiral_melody_midi(),
    }


def print_report(report: dict) -> None:
    """Human-readable rendering of build_report()."""
    print("93")
    print("GOLDEN-ANGLE TREE -- instrument report")
    print(f"  phi                    = {report['phi']:.15f}")
    print(f"  golden angle (float)   = {report['golden_angle_deg_float']:.13f} deg")
    print(f"  golden angle (Decimal) = {report['golden_angle_deg_decimal_50']} deg")
    print(f"  golden turn            = {report['golden_turn_fraction']:.15f} of a circle")
    print()
    print(f"Vogel phyllotaxis, n = 1..{report['packing_n']}, c = 1")
    header = (
        f"  {'angle':>12} {'distinct':>8} {'zero':>6} {'gap min':>9} "
        f"{'gap max':>9} {'gap CV':>8} {'NN mean':>8} {'NN CV':>8}"
    )
    print(header)
    for row in report["packing"]:
        print(
            f"  {row['alpha_deg']:12.7f} {row['distinct_directions']:8d} "
            f"{row['zero_gaps']:6d} {row['gap_min_deg']:9.6f} "
            f"{row['gap_max_deg']:9.6f} {row['gap_cv']:8.4f} "
            f"{row['nn_mean']:8.6f} {row['nn_cv']:8.4f}"
        )
    print(f"  rival spoke counts (periods): {report['rival_periods_spokes']}")
    print()
    tree = report["tree"]
    print("Tree (trunk length L0 = 1)")
    print(f"  counts per level       = {tree['counts_per_level']}")
    print(f"  total branches         = {tree['total_branches']}")
    print(f"  segment lengths        = {[round(x, 10) for x in tree['segment_length_per_level']]}")
    print(f"  total length per level = {[round(x, 6) for x in tree['total_length_per_level']]}")
    print(f"  total length           = {tree['total_length']:.10f} x L0")
    print(f"  canopy radius bound    = {tree['canopy_radius_bound']:.10f} x L0"
          f"  (infinite levels: phi^2 = {tree['canopy_radius_bound_infinite_levels']:.10f})")
    print(f"  realised max tip radius= {tree['realised_max_tip_radius']:.10f} x L0"
          f"  (mean tip radius {tree['realised_mean_tip_radius']:.10f})")
    print()
    print("Continued fraction phi = [1; 1, 1, 1, ...], convergents F(k+1)/F(k)")
    for row in report["phi_convergents"]:
        print(
            f"  {row['p']:>4}/{row['q']:<4} = {row['value']:.12f}  "
            f"error {row['signed_error']:+.3e}  q^2|error| {row['q_squared_abs_error']:.6f}"
        )
    print(f"  golden turn convergents: {report['golden_turn_convergents']}")
    print()
    print("Three-distance check (distinct gaps in turns; largest = sum of other two)")
    for n, gaps in report["three_distance"].items():
        print(f"  N = {n:>5}: {len(gaps)} gaps {[round(g, 9) for g in gaps]}")
    print()
    print(f"Spiral melody: step {report['melody_semitone_step']:.10f} semitones")
    print(f"  MIDI: {report['melody_midi']}")
    print()
    print("93 -- Live, Love, and let Love, Live.")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[5])
    parser.add_argument("--json", action="store_true", help="emit the report as JSON")
    parser.add_argument(
        "--write-abc",
        action="store_true",
        help="write phyllotaxis_spiral.abc beside this file",
    )
    parser.add_argument("--n", type=int, default=2000, help="Vogel seed count")
    args = parser.parse_args()
    if args.write_abc:
        out = Path(__file__).with_name("phyllotaxis_spiral.abc")
        out.write_text(spiral_melody_abc(), encoding="utf-8")
        print(f"wrote {out}")
    report = build_report(args.n)
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print_report(report)


if __name__ == "__main__":
    main()
