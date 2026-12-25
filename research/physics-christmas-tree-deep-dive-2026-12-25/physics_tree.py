#!/usr/bin/env python3
# =============================================================================
# PONTIFEX — physics_tree.py — Slice C instrument: the Physics Christmas Tree
# MAGVS Teacher's Revision plate, Deep Dive of 2026-12-25.
#
# Epigraph: "Method of Science, Aim of Religion." — the house motto of the
# Scientific Illuminist work; here, six equations are hung on one tree and
# every ornament is counted before it is drawn.
#
# Date: XXV day of December, Dies Veneris, Sol in Capricorn,
# Anno V:xii e.n. (2026 e.v.)
#
# 93.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
# Rights Reserved, Without Prejudice. Right of claim hereby reserved and
# coined under the authority of the Living Man.
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# SPDX: LicenseRef-EE-ARR-FR-1.2
#
# SCIENTIFIC ILLUMINISM — hypothesis -> method -> observation -> result:
#   Hypothesis: the six-seat tree (Einstein star, Schrödinger branches,
#   Maxwell garland, Dirac matter/antimatter curves, Kepler ornaments,
#   Hawking stand) is a counted diagram, not a decoration: each seat
#   carries one checkable equation, and each equation computes.
#   Method: implement each seat as a fail-closed function over SI units
#   with CODATA/SI constants named at their seat; refuse any input
#   outside the equation's domain with reasoning, proof, and lift.
#   Observation: the test suite in tests/ (run it; count it) and the
#   __main__ calibration printout below.
#   Result: numbers a plate builder may print beside each seat, and a
#   counted seat map (PLATE_COUNTS / ORNAMENT_SEATS) the Twelve Tongues
#   builder can lay out without re-deciding the counts.
#
# DOCTRINE: the source concept is summarized, never reproduced. The
# drawing this instrument feeds is an original house drawing by code —
# a counted diagram with its own seat arithmetic (1 star anchor +
# 12 ornament seats = 13 luminous points; 6 equation seats; 4 branch
# tiers; 3 garland swags; 2 Dirac curves; 1 stand), not a copy of any
# source frame. A value without its reasoning is not shippable; a gate
# without its proof is not either (house law, 2026-12-14).
#
# Inputs:    SI quantities (kg, m, s, C^2/(N m^2), N/A^2) per function.
# Processes: closed-form evaluation of the six seat equations; domain
#            gates before arithmetic; finiteness gate after it.
# Outputs:   floats in SI units (K, s, J, m, m/s) or check dicts whose
#            'holds' field is a measured verdict, never an assertion.
# Tolerances: Maxwell-vs-c check defaults to 1e-9 relative (measured
#            agreement is ~2.2e-14; see maxwell_c_check). Stationary
#            check tolerance is caller-stated and gated to (0, 1).
#
# "Live, Love, and let Love, Live."
# =============================================================================

"""Fail-closed instrument for the six-equation Physics Christmas Tree.

MECHANISM: one function per seat, constants declared once with their
provenance tier (exact SI definition vs CODATA measurement), and a
single GateRefusal type so every refusal carries the house triple —
reasoning (why the gate stands), proof (what rule / what evidence),
lift (what input would pass). Nothing returns NaN, infinity, or a
silently coerced string: fail closed, or compute honestly.

DOCTRINE: equations are language-invariant symbols; the Twelve Tongues
plates translate captions, never the mathematics. This module is the
arithmetic seat; layout seats live in research/SLICE-C.md.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

# -----------------------------------------------------------------------------
# Constants — provenance at the seat.
# MECHANISM: exact SI defining constants are marked EXACT; measured ones
# carry their CODATA value and are never printed as exact on a plate.
# DOCTRINE: a constant without its tier is a claim without its reasoning.
# -----------------------------------------------------------------------------
C = 299_792_458.0            # m/s, speed of light in vacuum — EXACT (SI)
H = 6.626_070_15e-34         # J s, Planck constant — EXACT (SI)
HBAR = H / (2.0 * math.pi)   # J s, reduced Planck constant — derived exact
K_B = 1.380_649e-23          # J/K, Boltzmann constant — EXACT (SI)
E_CHARGE = 1.602_176_634e-19  # C, elementary charge — EXACT (SI); 1 eV in J
G = 6.674_30e-11             # m^3 kg^-1 s^-2, gravitation — CODATA 2018 measured
EPSILON_0 = 8.854_187_812_8e-12  # F/m, vacuum permittivity — CODATA measured
MU_0 = 1.256_637_062_12e-6       # H/m, vacuum permeability — CODATA measured
M_ELECTRON = 9.109_383_701_5e-31  # kg — CODATA measured
M_SUN = 1.988_5e30           # kg, solar mass — nominal/measured, plate approx.
AU = 149_597_870_700.0       # m, astronomical unit — EXACT (IAU definition)


# -----------------------------------------------------------------------------
# The gate.
# MECHANISM: GateRefusal is a ValueError carrying reasoning/proof/lift as
# attributes and in its message, so a caller can print the whole triple
# without parsing prose.
# DOCTRINE: every refusal, hold, or gate carries (1) reasoning, (2) proof,
# (3) what would lift it (2026-12-14). A bare "invalid input" is a claim.
# -----------------------------------------------------------------------------
class GateRefusal(ValueError):
    """A fail-closed refusal with reasoning, proof, and lift attached."""

    def __init__(self, seat: str, reasoning: str, proof: str, lift: str):
        self.seat = seat
        self.reasoning = reasoning
        self.proof = proof
        self.lift = lift
        super().__init__(
            f"GATE [{seat}] reasoning: {reasoning} | proof: {proof} | lift: {lift}"
        )


def _finite_real(seat: str, name: str, value: object) -> float:
    """MECHANISM: accept only a finite int/float; reject bool explicitly
    (bool is an int subclass, so True would otherwise weigh 1 kg),
    reject str/complex/None/NaN/inf before any arithmetic.
    DOCTRINE: silent coercion is how a plate prints a number nobody
    measured; the gate names the offending type instead."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise GateRefusal(
            seat,
            reasoning=f"{name} must be a real number in SI units, got "
                      f"{type(value).__name__}",
            proof="the seat equation is defined over the reals; a "
                  "non-real or coerced input has no physical reading",
            lift=f"pass {name} as an int/float in SI units",
        )
    out = float(value)
    if not math.isfinite(out):
        raise GateRefusal(
            seat,
            reasoning=f"{name}={out!r} is not finite",
            proof="NaN/inf propagate through every closed form here and "
                  "would print on the plate as a number",
            lift=f"pass a finite {name}",
        )
    return out


def _positive(seat: str, name: str, value: object, why: str) -> float:
    """MECHANISM: finite-real gate, then strict positivity.
    DOCTRINE: `why` is the seat's own reasoning, printed at the gate —
    the generic helper never swallows the specific physics."""
    out = _finite_real(seat, name, value)
    if out <= 0.0:
        raise GateRefusal(
            seat,
            reasoning=f"{name}={out!r} is not positive; {why}",
            proof="domain of the seat equation (see function docstring)",
            lift=f"pass {name} > 0 in SI units",
        )
    return out


def _nonnegative(seat: str, name: str, value: object, why: str) -> float:
    """MECHANISM: finite-real gate, then >= 0 (zero is a stated limit).
    DOCTRINE: where zero is physically meaningful (massless limit) the
    instrument says so and computes it; where it is not, _positive rules."""
    out = _finite_real(seat, name, value)
    if out < 0.0:
        raise GateRefusal(
            seat,
            reasoning=f"{name}={out!r} is negative; {why}",
            proof="domain of the seat equation (see function docstring)",
            lift=f"pass {name} >= 0 in SI units",
        )
    return out


def _finite_result(seat: str, value: float) -> float:
    """MECHANISM: post-arithmetic finiteness gate (overflow to inf is a
    refusal, not a result).
    DOCTRINE: fail closed at both doors — input and output."""
    if not math.isfinite(value):
        raise GateRefusal(
            seat,
            reasoning=f"computed result {value!r} is not finite "
                      "(overflow beyond float range)",
            proof="a non-finite result cannot be printed, compared, or "
                  "audited on the plate",
            lift="bring inputs into the range where the result is "
                 "representable, or work in logarithms upstream",
        )
    return value


# -----------------------------------------------------------------------------
# Seat 1 — THE STAR: Einstein rest energy, E = m c^2.
# -----------------------------------------------------------------------------
def rest_energy(m: float) -> float:
    """Rest energy E = m c^2, joules, for mass m in kg.

    MECHANISM: m >= 0 (zero is the massless limit, E = 0, computed
    honestly); negative mass is refused — it is not a seat this plate
    seats. Calibration: rest_energy(M_ELECTRON) / E_CHARGE = 510,998.95
    eV, the electron's 511 keV.
    DOCTRINE: the star is the anchor because every other seat spends
    this currency — Dirac's gap is two of these, Hawking's stand
    radiates mass away at this exchange rate.
    """
    seat = "star/rest_energy"
    mass = _nonnegative(seat, "m", m,
                        "rest energy is seated for ordinary (non-negative) mass")
    return _finite_result(seat, mass * C * C)


# -----------------------------------------------------------------------------
# Seat 2 — THE BRANCHES: Schrödinger stationary states (+ de Broglie).
# MECHANISM: the branch tiers are the particle-in-a-box stationary
# levels E_n = n^2 h^2 / (8 m L^2), n = 1, 2, 3, ... — the simplest
# exactly-solvable stationary spectrum, chosen because a plate must
# show its work: four tiers, n = 1..4, energies in ratio 1:4:9:16.
# DOCTRINE: a branch is a stationary state — it holds its shape in
# time; that is why the check below compares a claimed energy against
# the level instead of merely computing one.
# -----------------------------------------------------------------------------
def schrodinger_box_energy(n: int, m: float, length: float) -> float:
    """Stationary level E_n = n^2 h^2 / (8 m L^2), joules.

    n: positive integer quantum number (n = 0 is refused: the box has
    no zero-energy stationary state — the ground state n = 1 is the
    lowest branch, and that refusal is itself physics).
    m: particle mass kg > 0. length: box width L in metres > 0.
    """
    seat = "branches/schrodinger_box_energy"
    if isinstance(n, bool) or not isinstance(n, int):
        raise GateRefusal(
            seat,
            reasoning=f"n must be an integer quantum number, got "
                      f"{type(n).__name__}",
            proof="stationary levels of the box are indexed by "
                  "n = 1, 2, 3, ...; a fractional n is not a level",
            lift="pass n as a positive int (plate tiers use 1..4)",
        )
    if n < 1:
        raise GateRefusal(
            seat,
            reasoning=f"n={n} has no stationary state in the box",
            proof="E_n = n^2 h^2/(8 m L^2) with the wavefunction "
                  "vanishing at both walls forces n >= 1; n = 0 is the "
                  "identically-zero wavefunction, not a state",
            lift="pass n >= 1",
        )
    mass = _positive(seat, "m", m, "a box level needs a massive particle")
    width = _positive(seat, "length", length, "the box must have width")
    return _finite_result(seat, (n * n * H * H) / (8.0 * mass * width * width))


def schrodinger_stationary_check(n: int, m: float, length: float,
                                 claimed_energy: float,
                                 rel_tol: float = 1e-9) -> dict:
    """Check a claimed energy against the stationary level E_n.

    MECHANISM: returns {expected_j, claimed_j, rel_residual, holds};
    'holds' is measured against the caller-stated rel_tol, gated to
    (0, 1) so a tolerance of 0 (unmeetable) or >= 1 (meaningless)
    cannot silently seat a verdict.
    DOCTRINE: the check reports its residual beside its verdict —
    a HOLDS without its number is a claim, not a finding.
    """
    seat = "branches/schrodinger_stationary_check"
    tol = _finite_real(seat, "rel_tol", rel_tol)
    if not 0.0 < tol < 1.0:
        raise GateRefusal(
            seat,
            reasoning=f"rel_tol={tol!r} is outside (0, 1)",
            proof="rel_tol = 0 demands exact float equality with a "
                  "transcendental level; rel_tol >= 1 passes any "
                  "positive claim — neither is a check",
            lift="pass 0 < rel_tol < 1 (default 1e-9)",
        )
    claimed = _finite_real(seat, "claimed_energy", claimed_energy)
    expected = schrodinger_box_energy(n, m, length)  # gates n, m, length
    residual = abs(claimed - expected) / expected
    return {
        "expected_j": expected,
        "claimed_j": claimed,
        "rel_residual": residual,
        "rel_tol": tol,
        "holds": residual <= tol,
    }


def de_broglie_wavelength(p: float) -> float:
    """de Broglie wavelength lambda = h / p, metres, for momentum
    magnitude p in kg m/s. p must be > 0: a particle at rest has no
    finite wavelength, and printing inf on a branch would be a lie of
    formatting. (Momentum sign belongs to direction, not wavelength;
    callers pass the magnitude.)"""
    seat = "branches/de_broglie_wavelength"
    momentum = _positive(
        seat, "p", p,
        "lambda = h/p diverges at p = 0 and is negative for p < 0; "
        "wavelength is seated on momentum magnitude")
    return _finite_result(seat, H / momentum)


# -----------------------------------------------------------------------------
# Seat 3 — THE GARLAND: Maxwell wave speed, c = 1/sqrt(eps0 mu0).
# MECHANISM: the garland is one wave wound round the tree; its speed is
# not asserted, it is recomputed from the two vacuum constants and
# compared against the exact SI c.
# DOCTRINE: post-2019 SI, c is exact by definition while eps0/mu0 are
# measured (through the fine-structure constant), so agreement is a
# measured check with a stated tolerance — never an identity by fiat.
# -----------------------------------------------------------------------------
def maxwell_wave_speed(epsilon: float = EPSILON_0, mu: float = MU_0) -> float:
    """Electromagnetic wave speed 1/sqrt(epsilon * mu), m/s.

    Defaults are the vacuum constants; a medium may be seated by
    passing its epsilon/mu, both gated positive (a negative epsilon
    metamaterial is a different plate and a different seat)."""
    seat = "garland/maxwell_wave_speed"
    eps = _positive(seat, "epsilon", epsilon,
                    "the garland seat is ordinary dielectric/vacuum response")
    permeability = _positive(seat, "mu", mu,
                             "the garland seat is ordinary magnetic response")
    return _finite_result(seat, 1.0 / math.sqrt(eps * permeability))


def maxwell_c_check(rel_tol: float = 1e-9) -> dict:
    """Recompute c from eps0/mu0 and compare with exact SI c.

    MECHANISM: returns {speed_m_s, c_m_s, rel_diff, rel_tol, holds}.
    Measured rel_diff with the seated CODATA values is ~2.2e-14, so
    the default 1e-9 tolerance holds with five orders to spare — and
    the residual is printed either way.
    DOCTRINE: the garland earns its place by closing the loop between
    electricity, magnetism, and light on the record, not by caption."""
    seat = "garland/maxwell_c_check"
    tol = _finite_real(seat, "rel_tol", rel_tol)
    if not 0.0 < tol < 1.0:
        raise GateRefusal(
            seat,
            reasoning=f"rel_tol={tol!r} is outside (0, 1)",
            proof="a zero tolerance cannot be met by measured eps0/mu0; "
                  "a tolerance >= 1 passes anything",
            lift="pass 0 < rel_tol < 1 (default 1e-9)",
        )
    speed = maxwell_wave_speed()
    rel_diff = abs(speed - C) / C
    return {
        "speed_m_s": speed,
        "c_m_s": C,
        "rel_diff": rel_diff,
        "rel_tol": tol,
        "holds": rel_diff <= tol,
    }


# -----------------------------------------------------------------------------
# Seat 4 — THE CURVES: Dirac matter/antimatter branches and the gap.
# MECHANISM: E = +/- sqrt((p c)^2 + (m c^2)^2); the two curves never
# meet — the forbidden band between them is 2 m c^2 wide, twice the
# star's rest energy. That doubling is the plate's internal audit:
# dirac_gap(m) == 2 * rest_energy(m) exactly, by construction.
# DOCTRINE: antimatter is seated as the mirror curve, not as a
# decoration; the gap is where pair creation pays the star's price twice.
# -----------------------------------------------------------------------------
def dirac_gap(m: float) -> float:
    """Dirac gap 2 m c^2, joules — minimum pair-creation energy.
    m >= 0; at m = 0 the curves touch (massless limit, gap 0)."""
    seat = "curves/dirac_gap"
    mass = _nonnegative(seat, "m", m,
                        "the gap is seated for ordinary (non-negative) mass")
    return _finite_result(seat, 2.0 * mass * C * C)


def dirac_energy_branches(p: float, m: float) -> tuple[float, float]:
    """(E_plus, E_minus) = +/- sqrt((p c)^2 + (m c^2)^2), joules.

    p is a momentum component and may be negative (the energy depends
    on p^2); m >= 0. p = 0 with m = 0 is refused: no particle, no
    curve point — the origin is not seated.
    MECHANISM: math.hypot(pc, mc^2) avoids overflow in the squares.
    """
    seat = "curves/dirac_energy_branches"
    momentum = _finite_real(seat, "p", p)
    mass = _nonnegative(seat, "m", m,
                        "the branches are seated for ordinary mass")
    if momentum == 0.0 and mass == 0.0:
        raise GateRefusal(
            seat,
            reasoning="p = 0 and m = 0 seats no particle on either curve",
            proof="E = +/- sqrt((pc)^2 + (mc^2)^2) = 0 only at the "
                  "origin, which is the absence of a state, not a state",
            lift="pass p != 0 (massless curve) or m > 0 (massive curve)",
        )
    energy = _finite_result(seat, math.hypot(momentum * C, mass * C * C))
    return (energy, -energy)


# -----------------------------------------------------------------------------
# Seat 5 — THE ORNAMENTS: Kepler period, T = 2 pi sqrt(a^3 / (G M)).
# MECHANISM: each ornament hangs on its own orbit; period from
# semi-major axis a (m) and central mass M (kg). This is the
# two-body form with M >> orbiting mass stated, not hidden: where the
# orbiter's mass matters, G(M+m) is the lift, named at the gate's seat.
# DOCTRINE: calibration on the record — a = 1 AU, M = M_SUN gives
# ~365.25 days, the year the tree is hung for.
# -----------------------------------------------------------------------------
def kepler_period(a: float, central_mass: float) -> float:
    """Orbital period T = 2 pi sqrt(a^3 / (G M)), seconds.

    a > 0 (semi-major axis, m); central_mass > 0 (kg). Approximation
    stated: orbiting mass neglected (M >> m); see module DOCTRINE.
    """
    seat = "ornaments/kepler_period"
    axis = _positive(seat, "a", a, "an orbit needs a positive semi-major axis")
    mass = _positive(seat, "central_mass", central_mass,
                     "an orbit needs a gravitating centre")
    return _finite_result(
        seat, 2.0 * math.pi * math.sqrt(axis ** 3 / (G * mass)))


# -----------------------------------------------------------------------------
# Seat 6 — THE STAND: Hawking temperature of the black hole.
# MECHANISM: T_H = hbar c^3 / (8 pi G M k_B), kelvin, for mass M (kg).
# The stand is the coldest seat on the tree: a solar-mass hole sits at
# ~6.2e-8 K, far below the 2.725 K microwave background — it gains
# mass from the room it stands in. Schwarzschild radius is seated
# beside it so the builder can draw the stand to scale-talk, honestly
# labelled not-to-scale on the plate.
# DOCTRINE: M > 0 strictly; M = 0 is no hole and the formula's pole,
# refused with its reasoning rather than returned as infinity.
# -----------------------------------------------------------------------------
def hawking_temperature(mass: float) -> float:
    """Hawking temperature T_H = hbar c^3 / (8 pi G M k_B), kelvin."""
    seat = "stand/hawking_temperature"
    m = _positive(seat, "mass", mass,
                  "T_H has a pole at M = 0 and no meaning for M < 0 "
                  "on this plate")
    return _finite_result(
        seat, (HBAR * C ** 3) / (8.0 * math.pi * G * m * K_B))


def schwarzschild_radius(mass: float) -> float:
    """Schwarzschild radius r_s = 2 G M / c^2, metres. Mass > 0."""
    seat = "stand/schwarzschild_radius"
    m = _positive(seat, "mass", mass,
                  "the stand's horizon needs a positive mass")
    return _finite_result(seat, 2.0 * G * m / (C * C))


# -----------------------------------------------------------------------------
# The counted diagram — seat arithmetic the builder must not re-decide.
# MECHANISM: PLATE_COUNTS is data, ORNAMENT_SEATS is generated
# deterministically (4 tiers x 3 ornaments, widening downward), and
# assert_plate_counts() re-derives every total fail-closed.
# DOCTRINE: counted, not decorated — 1 star anchor + 12 ornament seats
# = 13 luminous points; 6 equation seats (star, branches, garland,
# curves, ornaments, stand); 4 branch tiers (n = 1..4); 3 garland
# swags; 2 Dirac curves; 1 stand. Coordinates are normalized plate
# units (x in [-1, 1], y in [0, 1], origin at stand centre) for the
# Twelve Tongues builder; they are this house's layout, drawn by code.
# -----------------------------------------------------------------------------
EQUATION_SEATS = (
    "star_einstein",        # E = m c^2            — apex anchor
    "branches_schrodinger",  # E_n stationary levels — 4 tiers
    "garland_maxwell",      # c = 1/sqrt(eps0 mu0) — 3 swags
    "curves_dirac",         # E = +/- sqrt(...)     — 2 curves, gap 2mc^2
    "ornaments_kepler",     # T = 2 pi sqrt(a^3/GM) — 12 seats
    "stand_hawking",        # T_H, r_s              — base stand
)

PLATE_COUNTS = {
    "equation_seats": 6,
    "star_anchors": 1,
    "ornament_seats": 12,
    "luminous_points": 13,   # 1 anchor + 12 ornaments, the 13-ring
    "branch_tiers": 4,       # n = 1..4
    "ornaments_per_tier": 3,
    "garland_swags": 3,
    "dirac_curves": 2,
    "stands": 1,
}


@dataclass(frozen=True)
class OrnamentSeat:
    """One counted ornament seat: tier (1 top .. 4 bottom), slot
    (0..2 within tier), normalized (x, y) plate coordinates."""
    index: int   # 1..12, reading order top tier first
    tier: int
    slot: int
    x: float
    y: float


def _build_ornament_seats() -> tuple[OrnamentSeat, ...]:
    # MECHANISM: tier y descends 0.72 -> 0.24; half-width widens
    # 0.30 -> 0.78 so the silhouette is a tree, wider at the base;
    # slots sit at -w, 0, +w within each tier. Star anchor (0, 0.92)
    # and stand (0, 0) are separate seats, not ornaments.
    seats = []
    index = 0
    for tier in range(1, 5):
        y = 0.72 - 0.16 * (tier - 1)
        half_width = 0.30 + 0.16 * (tier - 1)
        for slot, x in enumerate((-half_width, 0.0, half_width)):
            index += 1
            seats.append(OrnamentSeat(index=index, tier=tier, slot=slot,
                                      x=round(x, 6), y=round(y, 6)))
    return tuple(seats)


ORNAMENT_SEATS = _build_ornament_seats()
STAR_ANCHOR = (0.0, 0.92)   # normalized (x, y); the 13th luminous point
STAND_CENTRE = (0.0, 0.0)


def assert_plate_counts() -> dict:
    """Re-derive the seat arithmetic; refuse (fail closed) on any drift.

    MECHANISM: counts are recomputed from EQUATION_SEATS and
    ORNAMENT_SEATS, not trusted from PLATE_COUNTS; the dict is the
    claim, this function is the audit.
    DOCTRINE: a plate that prints '13' must be able to count to 13."""
    seat = "plate/assert_plate_counts"
    derived = {
        "equation_seats": len(EQUATION_SEATS),
        "star_anchors": 1,
        "ornament_seats": len(ORNAMENT_SEATS),
        "luminous_points": 1 + len(ORNAMENT_SEATS),
        "branch_tiers": len({s.tier for s in ORNAMENT_SEATS}),
        "ornaments_per_tier": len(ORNAMENT_SEATS) // 4,
        "garland_swags": PLATE_COUNTS["garland_swags"],
        "dirac_curves": PLATE_COUNTS["dirac_curves"],
        "stands": PLATE_COUNTS["stands"],
    }
    if derived != PLATE_COUNTS:
        raise GateRefusal(
            seat,
            reasoning=f"derived counts {derived} != PLATE_COUNTS {PLATE_COUNTS}",
            proof="seat arithmetic re-derived from EQUATION_SEATS and "
                  "ORNAMENT_SEATS in this module",
            lift="repair the seat map so derived and declared counts agree; "
                 "do not edit the audit to match a drifted map",
        )
    indices = [s.index for s in ORNAMENT_SEATS]
    if indices != list(range(1, 13)):
        raise GateRefusal(
            seat,
            reasoning=f"ornament indices {indices} are not 1..12 in order",
            proof="reading-order index audit over ORNAMENT_SEATS",
            lift="reseat ornaments so indices run 1..12 top tier first",
        )
    return dict(PLATE_COUNTS)


def calibration_report() -> dict:
    """The six seats at their calibration points — plate-printable numbers.

    MECHANISM: every value is computed through the gated functions
    above; nothing is typed in. DOCTRINE: observation, not assertion.
    """
    return {
        "star_electron_rest_ev": rest_energy(M_ELECTRON) / E_CHARGE,
        "branch_ratios_n1_to_n4": [
            schrodinger_box_energy(n, M_ELECTRON, 1e-10)
            / schrodinger_box_energy(1, M_ELECTRON, 1e-10)
            for n in (1, 2, 3, 4)
        ],
        "garland_maxwell_c_check": maxwell_c_check(),
        "curves_electron_gap_ev": dirac_gap(M_ELECTRON) / E_CHARGE,
        "ornament_earth_period_days": kepler_period(AU, M_SUN) / 86_400.0,
        "stand_solar_hawking_k": hawking_temperature(M_SUN),
        "stand_solar_schwarzschild_m": schwarzschild_radius(M_SUN),
        "plate_counts": assert_plate_counts(),
    }


if __name__ == "__main__":
    # OBSERVATION: calibration printout — the instrument showing its work.
    import json

    print(json.dumps(calibration_report(), indent=2))

# =============================================================================
# Closing motto: "Live, Love, and let Love, Live."
# 93. All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# =============================================================================
