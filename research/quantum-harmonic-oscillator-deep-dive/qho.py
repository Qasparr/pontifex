#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# =====================================================================
# 93
#
# QVANTVM HARMONIC OSCILLATOR — Slice C Instrument
# A Scientific Illuminist instrument of the one-dimensional quantum
# harmonic oscillator: ladder, Hermite wavefunction, uncertainty,
# coherent state, Mehler propagator, turning points, and the
# tritonal seat (432 Hz, 432*sqrt(2) Hz, 864 Hz).
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# dies mercurii, Moon 10 / Day 27 of 28, Anno V:xii e.n.
# (Sol/Luna ecliptical degrees NOT-SEATED at this strike: the DE421
#  road, skyfield, is absent from this host — measured, not guessed.
#  The count above is by civil dates from the 2026 equinox anchor,
#  278 days, 278 = 9*28 + 26, hence Moon 10, Day 27.)
# Classification: Enterprise - Educational - Research & Development
# Method of Science, Aim of Religion.
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# SPDX: LicenseRef-EE-ARR-FR-1.2
#
# Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
# Rights Reserved, Without Prejudice. Right of claim hereby reserved
# and coined under the authority of the Living Man.
#
# Epigraph — "Method of Science, Aim of Religion."
# The oscillator is the atom of vibration: every bound well, near its
# floor, forgets its shape and remembers only a curvature. That is
# why one instrument serves the molecule, the lattice, the field mode,
# and — at the tritonal seat below — a struck tone at 432 Hz. The
# same ladder climbs all of them; only the rung-spacing changes.
#
# INPUTS:     mass m [kg], angular frequency omega [rad/s], quantum
#             number n, position x [m], coherent amplitude alpha,
#             time t [s], temperature T [K], frequency f [Hz].
# PROCESSES:  closed forms where they exist (spectrum, ladder,
#             uncertainties, Poisson weights, Mehler kernel);
#             Hermite / normalised-psi recurrences for wavefunctions;
#             Simpson quadrature where the claim is an integral.
# OUTPUTS:    energies [J, eV], amplitudes, densities [1/m],
#             uncertainty products [J*s], propagator [1/m],
#             turning points [m], thermal occupations [dimensionless].
# TOLERANCES: analytic identities are exact to float round-off
#             (~1e-15 relative); Simpson integrals in the test suite
#             are asserted to 1e-8..1e-10 absolute on unit-normalised
#             quantities; the Mehler ground-state propagation check
#             is asserted to 1e-6 (quadrature-limited, stated so).
#
# Pure Python standard library only. numpy was checked on this host
# (present, 1.26.4) and deliberately NOT assumed: the instrument must
# run on a bare interpreter, on the phone, anywhere. Lists are the
# vectors; complex is native; math/cmath carry the rest.
# =====================================================================

"""
Quantum harmonic oscillator instrument (Slice C).

MECHANISM, in one paragraph: H = p^2/(2m) + (1/2) m omega^2 x^2.
Factorising H with a and a-dagger turns a differential equation into
arithmetic: the spectrum is a ladder of equally spaced rungs,
E_n = hbar*omega*(n + 1/2), the half being the zero-point energy no
cooling can remove. The wavefunctions are Hermite polynomials under a
Gaussian envelope; the ground state saturates Heisenberg's bound;
coherent states ride the ladder with Poisson weights and never
spread; the Mehler kernel carries any state forward in time and
refocuses, caustic by caustic, every half period.

DOCTRINE: nothing here is asserted on authority. Every function
either returns a closed form whose derivation is stated in its
comment, or a quadrature whose grid is stated. Validators fail
closed: a non-physical input raises, it never silently computes.
"""

from __future__ import annotations

import cmath
import math
from dataclasses import dataclass

# ---------------------------------------------------------------------
# I. CONSTANTS — the exact SI anchors.
# MECHANISM: since the 2019 SI redefinition h, k_B and e are exact
# defining constants, so every number this instrument prints in joules
# or electron-volts is exact up to float round-off, not up to a
# measured-constant uncertainty. hbar is derived, never typed twice:
# one source of truth, h, and hbar = h/(2*pi) by definition.
# DOCTRINE: a constant typed from memory in two places is two claims;
# derived once, it is one claim with one falsifier.
# ---------------------------------------------------------------------
PLANCK_H = 6.62607015e-34          # J*s, exact (SI defining constant)
HBAR = PLANCK_H / (2.0 * math.pi)  # J*s, reduced Planck constant
BOLTZMANN_K = 1.380649e-23         # J/K, exact (SI defining constant)
ELEMENTARY_CHARGE = 1.602176634e-19  # C, exact; 1 eV = this many joules
EV_IN_JOULES = ELEMENTARY_CHARGE   # J per eV, by the definition of eV

# The tritonal seat frequencies [Hz]: the founder's 432 Hz anchor, its
# tritone (x sqrt(2), the half-octave, ratio of the diagonal to the
# side of the square), and its octave (x 2). Ratios are exact by
# construction; the test suite measures them back out of the energies
# so the seat proves itself rather than being believed.
TRITONAL_FREQUENCIES_HZ = (432.0, 432.0 * math.sqrt(2.0), 864.0)

# Optical comparison seat: 500 THz (~600 nm, orange light). Chosen as
# a round, stated reference, not a claim about any particular laser.
OPTICAL_REFERENCE_HZ = 5.0e14


# ---------------------------------------------------------------------
# II. VALIDATORS — fail closed.
# MECHANISM: every public function routes its inputs through these
# gates before touching arithmetic. bool is rejected as a number
# (True == 1 would otherwise smuggle a logic value into a quantum
# number), NaN/inf are rejected (they poison silently and compare
# False against everything, defeating downstream checks), and signs
# are enforced per quantity.
# DOCTRINE: a gate that cannot say why it closed is a claim, not a
# finding — so each raise names the quantity, the value, and the law.
# ---------------------------------------------------------------------
def _finite_number(value, name):
    """Return float(value) or raise. The root gate for all reals."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a real number, got {type(value).__name__}")
    out = float(value)
    if not math.isfinite(out):
        raise ValueError(f"{name} must be finite, got {out!r}")
    return out


def _positive(value, name):
    """Finite and strictly > 0: masses, frequencies, temperatures."""
    out = _finite_number(value, name)
    if out <= 0.0:
        raise ValueError(f"{name} must be > 0, got {out!r}")
    return out


def _quantum_number(n, name="n"):
    """A rung index: a true int, >= 0. Floats that happen to be whole
    (2.0) are refused — the caller must mean an integer, not arrive
    at one by accident. Upper guard: the normalised-psi recurrence is
    stable far beyond this, but Hermite values and factorials are
    not; 10000 keeps every path in this module honest."""
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError(f"{name} must be an int quantum number, got {type(n).__name__}")
    if n < 0:
        raise ValueError(f"{name} must be >= 0, got {n}")
    if n > 10000:
        raise ValueError(f"{name}={n} exceeds this instrument's seated range (<= 10000)")
    return n


def _dimension(dim):
    """Truncated-basis dimension: int >= 1."""
    if isinstance(dim, bool) or not isinstance(dim, int):
        raise TypeError(f"dim must be an int, got {type(dim).__name__}")
    if dim < 1:
        raise ValueError(f"dim must be >= 1, got {dim}")
    return dim


def _vector(vec, name="vector"):
    """A state vector: non-empty sequence of finite complex numbers,
    returned as a list of complex. Normalisation is NOT imposed here:
    ladder action is linear and meaningful on unnormalised vectors;
    where a claim needs a normalised state, the caller checks."""
    if isinstance(vec, (str, bytes)) or not hasattr(vec, "__iter__"):
        raise TypeError(f"{name} must be a sequence of numbers")
    out = []
    for i, c in enumerate(vec):
        if isinstance(c, bool) or not isinstance(c, (int, float, complex)):
            raise TypeError(f"{name}[{i}] must be a number, got {type(c).__name__}")
        z = complex(c)
        if not (math.isfinite(z.real) and math.isfinite(z.imag)):
            raise ValueError(f"{name}[{i}] must be finite, got {z!r}")
        out.append(z)
    if not out:
        raise ValueError(f"{name} must be non-empty")
    return out


def _oscillator(m, omega, hbar=HBAR):
    """Validate the (m, omega, hbar) triple every formula shares.
    hbar is a parameter, not a hard-wired constant, so the instrument
    can be run in natural units (hbar=1) for teaching and the tests
    can check scaling laws — but it must still be positive."""
    return (_positive(m, "mass m"), _positive(omega, "angular frequency omega"),
            _positive(hbar, "hbar"))


# ---------------------------------------------------------------------
# III. THE SPECTRUM — equal rungs, and the half that cannot be removed.
# MECHANISM: [a, a-dagger] = 1 forces H = hbar*omega*(N + 1/2) with
# N's eigenvalues the non-negative integers. Spacing is hbar*omega
# = h*f exactly, independent of n: the oscillator is the one system
# whose ladder never crowds. The n=0 rung sits at half a spacing —
# zero-point energy — because x and p cannot both be sharp at zero.
# ---------------------------------------------------------------------
def energy_level(n, omega, hbar=HBAR):
    """E_n = hbar*omega*(n + 1/2)  [J if SI inputs]."""
    n = _quantum_number(n)
    omega = _positive(omega, "angular frequency omega")
    hbar = _positive(hbar, "hbar")
    return hbar * omega * (n + 0.5)


def energy_levels(count, omega, hbar=HBAR):
    """The first `count` rungs, E_0 .. E_{count-1}."""
    count = _dimension(count)
    return [energy_level(n, omega, hbar) for n in range(count)]


def level_spacing(omega, hbar=HBAR):
    """Delta E = hbar*omega = h*f between adjacent rungs [J]."""
    return _positive(hbar, "hbar") * _positive(omega, "angular frequency omega")


def zero_point_energy(omega, hbar=HBAR):
    """E_0 = (1/2) hbar omega [J]: the floor of the well."""
    return 0.5 * level_spacing(omega, hbar)


def joules_to_ev(energy_j):
    """Convert joules to electron-volts (exact divisor, see §I)."""
    return _finite_number(energy_j, "energy") / EV_IN_JOULES


# ---------------------------------------------------------------------
# IV. LADDER OPERATORS — arithmetic in place of calculus.
# MECHANISM: a|n> = sqrt(n)|n-1> (a|0> = 0: the ladder has a floor),
# a-dagger|n> = sqrt(n+1)|n+1> (no ceiling). On a coefficient vector
# c = (c_0, c_1, ...) these are shifts with sqrt weights. Raising
# EXTENDS the vector by one component — truncating the top rung
# silently would break [a, a-dagger] = 1 and lie about norm; the
# honest move is to grow the basis and say so. The truncated
# commutator below shows exactly where a finite basis stops telling
# the truth: interior rungs give 1, the top rung gives -(dim-1).
# DOCTRINE: mark the boundary coordinate where agreement turns to
# disagreement; never average it away.
# ---------------------------------------------------------------------
def basis_vector(n, dim):
    """|n> in a dim-dimensional truncated basis."""
    n = _quantum_number(n)
    dim = _dimension(dim)
    if n >= dim:
        raise ValueError(f"n={n} outside truncated basis of dim={dim}")
    vec = [0j] * dim
    vec[n] = 1.0 + 0j
    return vec


def lowering_coefficient(n):
    """a|n> = sqrt(n) |n-1>; coefficient sqrt(n), zero at the floor."""
    return math.sqrt(_quantum_number(n))


def raising_coefficient(n):
    """a-dagger|n> = sqrt(n+1) |n+1>."""
    return math.sqrt(_quantum_number(n) + 1)


def apply_lowering(vec):
    """a applied to a coefficient vector; same length out.
    (a c)_k = sqrt(k+1) c_{k+1}; the top component maps to 0 because
    the truncated basis holds no c_dim to draw from — stated, and the
    commutator diagnostic below prices exactly this truncation."""
    c = _vector(vec)
    out = [0j] * len(c)
    for k in range(len(c) - 1):
        out[k] = math.sqrt(k + 1) * c[k + 1]
    return out


def apply_raising(vec):
    """a-dagger applied to a coefficient vector; length grows by one.
    (a-dagger c)_{k} = sqrt(k) c_{k-1}. Growing, not truncating, is
    what keeps norm and commutator honest (see section header)."""
    c = _vector(vec)
    out = [0j] * (len(c) + 1)
    for k in range(1, len(c) + 1):
        out[k] = math.sqrt(k) * c[k - 1]
    return out


def apply_number(vec):
    """N = a-dagger a: (N c)_k = k c_k. Eigenvalue = rung index."""
    c = _vector(vec)
    return [k * c[k] for k in range(len(c))]


def apply_hamiltonian(vec, omega, hbar=HBAR):
    """H c with H = hbar*omega*(N + 1/2), componentwise."""
    c = _vector(vec)
    hw = level_spacing(omega, hbar)
    return [hw * (k + 0.5) * c[k] for k in range(len(c))]


def truncated_commutator_diagonal(dim):
    """Diagonal of [a, a-dagger] in a dim-truncated basis.
    MECHANISM: interior rungs: (k+1) - k = 1. Top rung k=dim-1:
    a-dagger is cut off, so only -a-dagger a survives: -(dim-1).
    The trace is therefore 0, as it must be for any finite matrices
    ([A,B] is always traceless) — the infinite ladder escapes the
    paradox by having no top rung. This is the zero-point where the
    finite instrument and the true operator part company, printed."""
    dim = _dimension(dim)
    return [1.0] * (dim - 1) + [float(-(dim - 1))]


def position_matrix(dim, m, omega, hbar=HBAR):
    """Truncated x matrix: x = sqrt(hbar/(2 m omega)) (a + a-dagger).
    Only nearest-neighbour elements, sqrt(k) on the off-diagonals."""
    dim = _dimension(dim)
    m, omega, hbar = _oscillator(m, omega, hbar)
    scale = math.sqrt(hbar / (2.0 * m * omega))
    mat = [[0j] * dim for _ in range(dim)]
    for k in range(dim - 1):
        v = scale * math.sqrt(k + 1)
        mat[k][k + 1] = v
        mat[k + 1][k] = v
    return mat


def momentum_matrix(dim, m, omega, hbar=HBAR):
    """Truncated p matrix: p = i sqrt(hbar m omega/2) (a-dagger - a).
    Antisymmetric imaginary off-diagonals; Hermitian as required."""
    dim = _dimension(dim)
    m, omega, hbar = _oscillator(m, omega, hbar)
    scale = math.sqrt(hbar * m * omega / 2.0)
    mat = [[0j] * dim for _ in range(dim)]
    for k in range(dim - 1):
        v = 1j * scale * math.sqrt(k + 1)
        mat[k][k + 1] = -v
        mat[k + 1][k] = v
    return mat


def inner_product(a, b):
    """<a|b> = sum conj(a_k) b_k. Lengths must match — fail closed
    rather than zip-truncate a mismatched pair into a false overlap."""
    va, vb = _vector(a, "a"), _vector(b, "b")
    if len(va) != len(vb):
        raise ValueError(f"inner product length mismatch: {len(va)} vs {len(vb)}")
    return sum(x.conjugate() * y for x, y in zip(va, vb))


def norm(vec):
    """||c|| = sqrt(<c|c>)."""
    return math.sqrt(inner_product(vec, vec).real)


# ---------------------------------------------------------------------
# V. WAVEFUNCTIONS — Hermite polynomials under a Gaussian.
# MECHANISM: with xi = sqrt(m omega/hbar) x (dimensionless position,
# in units of the ground-state width), psi_n(x) = alpha^{1/4} phi_n(xi)
# where phi_n are orthonormal in xi and obey the three-term recurrence
#   phi_0 = pi^{-1/4} e^{-xi^2/2},  phi_1 = sqrt(2) xi phi_0,
#   phi_{n+1} = sqrt(2/(n+1)) xi phi_n - sqrt(n/(n+1)) phi_{n-1}.
# The normalised recurrence is used for psi because raw Hermite values
# overflow long before the physics does; the raw physicists' Hermite
# H_n is also provided (its own recurrence H_{n+1} = 2 xi H_n - 2n
# H_{n-1}) and the tests cross-check the two roads against each other
# — two honest banks, one bridge, agreement measured.
# Parity: psi_n(-x) = (-1)^n psi_n(x); n nodes; tails leak past the
# classical turning points (section VIII prices the leak).
# ---------------------------------------------------------------------
def hermite_physicists(n, xi):
    """Physicists' Hermite polynomial H_n(xi) by recurrence.
    H_0 = 1, H_1 = 2 xi, H_{n+1} = 2 xi H_n - 2n H_{n-1}."""
    n = _quantum_number(n)
    xi = _finite_number(xi, "xi")
    if n == 0:
        return 1.0
    h_prev, h_cur = 1.0, 2.0 * xi
    for k in range(1, n):
        h_prev, h_cur = h_cur, 2.0 * xi * h_cur - 2.0 * k * h_prev
    if not math.isfinite(h_cur):
        raise OverflowError(f"H_{n}({xi}) overflowed float range; use wavefunction()")
    return h_cur


def _phi(n, xi):
    """Dimensionless normalised eigenfunction phi_n(xi), recurrence
    as in the section header. Internal: callers validate."""
    phi_prev = math.pi ** -0.25 * math.exp(-0.5 * xi * xi)
    if n == 0:
        return phi_prev
    phi_cur = math.sqrt(2.0) * xi * phi_prev
    for k in range(1, n):
        phi_prev, phi_cur = phi_cur, (
            math.sqrt(2.0 / (k + 1)) * xi * phi_cur
            - math.sqrt(k / (k + 1)) * phi_prev
        )
    return phi_cur


def wavefunction(n, x, m, omega, hbar=HBAR):
    """psi_n(x) [m^-1/2], real-valued (phase convention: psi_n(0+)
    sign follows (-1)^{n/2} pattern of the recurrence; stated so a
    sign flip is never mistaken for an error)."""
    n = _quantum_number(n)
    x = _finite_number(x, "position x")
    m, omega, hbar = _oscillator(m, omega, hbar)
    alpha = m * omega / hbar            # 1/length^2
    xi = math.sqrt(alpha) * x
    out = alpha ** 0.25 * _phi(n, xi)
    if not math.isfinite(out):
        raise OverflowError(f"psi_{n}({x}) overflowed float range")
    return out


def probability_density(n, x, m, omega, hbar=HBAR):
    """|psi_n(x)|^2 [1/m]: Born density for position."""
    psi = wavefunction(n, x, m, omega, hbar)
    return psi * psi


# ---------------------------------------------------------------------
# VI. QUADRATURE — claims about integrals are measured, not recited.
# MECHANISM: composite Simpson's rule, error O(h^4), on a stated grid.
# Odd interval counts are refused (Simpson pairs intervals; silently
# degrading to trapezoid on the last panel would change the error
# order without saying so). Integration windows for densities are
# set in units of the oscillator length so the truncated tail is
# priced in the test tolerances, not hidden.
# ---------------------------------------------------------------------
def simpson_integrate(func, a, b, intervals):
    """Integral of func over [a, b] by composite Simpson's rule."""
    a = _finite_number(a, "lower bound a")
    b = _finite_number(b, "upper bound b")
    if b <= a:
        raise ValueError(f"need b > a, got a={a!r}, b={b!r}")
    if isinstance(intervals, bool) or not isinstance(intervals, int):
        raise TypeError("intervals must be an int")
    if intervals < 2 or intervals % 2 != 0:
        raise ValueError(f"Simpson needs an even interval count >= 2, got {intervals}")
    h = (b - a) / intervals
    total = func(a) + func(b)
    for i in range(1, intervals):
        total += (4.0 if i % 2 == 1 else 2.0) * func(a + i * h)
    return total * h / 3.0


def oscillator_length(m, omega, hbar=HBAR):
    """x_0 = sqrt(hbar/(m omega)) [m]: ground-state rms width x sqrt2,
    the natural ruler of the well."""
    m, omega, hbar = _oscillator(m, omega, hbar)
    return math.sqrt(hbar / (m * omega))


def density_integral(n, m, omega, hbar=HBAR, half_width_lengths=12.0,
                     intervals=4000):
    """Numeric integral of |psi_n|^2 over +/- half_width_lengths
    oscillator lengths. Should return 1 to quadrature accuracy for
    low n; for high n the caller widens the window (turning point
    grows as sqrt(2n+1) lengths) — the window is an argument, printed
    in the call, never a hidden constant."""
    n = _quantum_number(n)
    m, omega, hbar = _oscillator(m, omega, hbar)
    half = _positive(half_width_lengths, "half_width_lengths") * oscillator_length(m, omega, hbar)
    return simpson_integrate(
        lambda x: probability_density(n, x, m, omega, hbar),
        -half, half, intervals)


def overlap_integral(n, k, m, omega, hbar=HBAR, half_width_lengths=12.0,
                     intervals=4000):
    """Numeric <psi_n|psi_k>: 1 if n==k, 0 otherwise (orthonormality
    measured by quadrature, the Hermite bank audited by Simpson)."""
    n, k = _quantum_number(n), _quantum_number(k, "k")
    m, omega, hbar = _oscillator(m, omega, hbar)
    half = _positive(half_width_lengths, "half_width_lengths") * oscillator_length(m, omega, hbar)
    return simpson_integrate(
        lambda x: wavefunction(n, x, m, omega, hbar) * wavefunction(k, x, m, omega, hbar),
        -half, half, intervals)


# ---------------------------------------------------------------------
# VII. UNCERTAINTY — the ground state sits exactly on Heisenberg's floor.
# MECHANISM: <x> = <p> = 0 by parity; <x^2> = (hbar/(m omega))(n+1/2),
# <p^2> = hbar m omega (n+1/2) (virial theorem: kinetic and potential
# each carry half of E_n). Hence Delta x Delta p = hbar (n + 1/2)
# >= hbar/2, equality only at n=0. Mass and omega cancel in the
# product — squeeze x and p stretches, the area is invariant.
# ---------------------------------------------------------------------
@dataclass(frozen=True)
class Uncertainty:
    n: int
    delta_x: float        # m
    delta_p: float        # kg*m/s
    product: float        # J*s
    heisenberg_floor: float  # hbar/2, for the ratio to be read off

    @property
    def ratio_to_floor(self):
        """product / (hbar/2) = 2n+1 exactly."""
        return self.product / self.heisenberg_floor


def uncertainties(n, m, omega, hbar=HBAR):
    """Delta x, Delta p and their product in eigenstate n."""
    n = _quantum_number(n)
    m, omega, hbar = _oscillator(m, omega, hbar)
    factor = n + 0.5
    dx = math.sqrt(hbar / (m * omega) * factor)
    dp = math.sqrt(hbar * m * omega * factor)
    return Uncertainty(n=n, delta_x=dx, delta_p=dp,
                       product=dx * dp, heisenberg_floor=0.5 * hbar)


# ---------------------------------------------------------------------
# VIII. CLASSICAL TURNING POINTS — where the classical particle stops
# and the wavefunction, politely, does not.
# MECHANISM: (1/2) m omega^2 x_tp^2 = E_n gives
# x_tp = sqrt(2 hbar (n+1/2)/(m omega)) = sqrt(2n+1) oscillator
# lengths. Beyond it the density decays but never vanishes: for n=0
# the leaked probability is erfc(1) = 0.157299..., measured by
# quadrature in the tests against math.erfc — two roads again.
# ---------------------------------------------------------------------
def turning_points(n, m, omega, hbar=HBAR):
    """(+x_tp, -x_tp) [m] for eigenstate n (positive first)."""
    n = _quantum_number(n)
    m, omega, hbar = _oscillator(m, omega, hbar)
    x_tp = math.sqrt(2.0 * hbar * (n + 0.5) / (m * omega))
    return (x_tp, -x_tp)


def forbidden_region_probability(n, m, omega, hbar=HBAR,
                                 half_width_lengths=14.0, intervals=6000):
    """P(|x| > x_tp) by quadrature: the tunnelling leak past the
    classical wall. Window stated; tail beyond it is < 1e-40 for
    the seated n range and inside the test tolerance."""
    n = _quantum_number(n)
    m, omega, hbar = _oscillator(m, omega, hbar)
    x_tp, _ = turning_points(n, m, omega, hbar)
    half = _positive(half_width_lengths, "half_width_lengths") * oscillator_length(m, omega, hbar)
    if half <= x_tp:
        raise ValueError("integration window must extend past the turning point")
    tail = simpson_integrate(
        lambda x: probability_density(n, x, m, omega, hbar),
        x_tp, half, intervals)
    return 2.0 * tail  # symmetric density: both walls leak equally


# ---------------------------------------------------------------------
# IX. COHERENT STATES — the ladder ridden like a classical wave.
# MECHANISM: |alpha> is the eigenstate of a with eigenvalue alpha
# (complex); expanded on rungs, c_n = e^{-|alpha|^2/2} alpha^n/sqrt(n!),
# so the rung probabilities are Poisson with mean |alpha|^2:
# P(n) = e^{-mu} mu^n/n!, mu = |alpha|^2. Mean rung = variance = mu;
# mean energy = hbar omega (mu + 1/2); Delta x Delta p = hbar/2 at
# all times — the packet breathes not at all, it only orbits. This
# is the closest quantum mechanics comes to a struck pure tone.
# Log-space evaluation (lgamma) keeps large n/mu finite where n!
# would overflow; that is mechanism, not decoration.
# ---------------------------------------------------------------------
def _alpha(alpha):
    if isinstance(alpha, bool) or not isinstance(alpha, (int, float, complex)):
        raise TypeError(f"alpha must be a number, got {type(alpha).__name__}")
    z = complex(alpha)
    if not (math.isfinite(z.real) and math.isfinite(z.imag)):
        raise ValueError(f"alpha must be finite, got {z!r}")
    return z


def coherent_coefficient(alpha, n):
    """c_n = e^{-|alpha|^2/2} alpha^n / sqrt(n!) (complex)."""
    z = _alpha(alpha)
    n = _quantum_number(n)
    if z == 0:
        return 1.0 + 0j if n == 0 else 0j
    log_mag = -0.5 * abs(z) ** 2 + n * math.log(abs(z)) - 0.5 * math.lgamma(n + 1)
    return cmath.exp(log_mag + 1j * n * cmath.phase(z))


def coherent_state_vector(alpha, dim):
    """Truncated |alpha> coefficients, c_0 .. c_{dim-1}. Truncation
    is the caller's stated choice; poisson_tail() prices what was cut."""
    dim = _dimension(dim)
    return [coherent_coefficient(alpha, n) for n in range(dim)]


def poisson_probability(mu, n):
    """P(n) = e^{-mu} mu^n / n! for mean mu >= 0, via lgamma."""
    mu = _finite_number(mu, "Poisson mean mu")
    if mu < 0.0:
        raise ValueError(f"mu must be >= 0, got {mu!r}")
    n = _quantum_number(n)
    if mu == 0.0:
        return 1.0 if n == 0 else 0.0
    return math.exp(-mu + n * math.log(mu) - math.lgamma(n + 1))


def coherent_probability(alpha, n):
    """P(n) for coherent state alpha: Poisson with mu = |alpha|^2."""
    z = _alpha(alpha)
    return poisson_probability(abs(z) ** 2, n)


def poisson_moments_truncated(mu, dim):
    """(total, mean, variance) of Poisson(mu) summed over n<dim.
    Returns the captured total alongside, so a truncation that lost
    probability cannot masquerade as a moment — fail-visible."""
    dim = _dimension(dim)
    probs = [poisson_probability(mu, n) for n in range(dim)]
    total = sum(probs)
    mean = sum(n * p for n, p in enumerate(probs))
    var = sum((n - mean) ** 2 * p for n, p in enumerate(probs))
    return (total, mean, var)


def coherent_mean_energy(alpha, omega, hbar=HBAR):
    """<H> = hbar omega (|alpha|^2 + 1/2) [J]."""
    z = _alpha(alpha)
    return level_spacing(omega, hbar) * (abs(z) ** 2 + 0.5)


def coherent_uncertainties(m, omega, hbar=HBAR):
    """Delta x, Delta p for ANY coherent state: the ground state's
    widths, saturating Heisenberg, independent of alpha."""
    m, omega, hbar = _oscillator(m, omega, hbar)
    dx = math.sqrt(hbar / (2.0 * m * omega))
    dp = math.sqrt(hbar * m * omega / 2.0)
    return (dx, dp, dx * dp)


# ---------------------------------------------------------------------
# X. MEHLER PROPAGATOR — the kernel that carries states through time.
# MECHANISM: K(x_f, t; x_i, 0) =
#   sqrt(m omega / (2 pi i hbar sin(omega t)))
#   * exp( i m omega/(2 hbar sin(omega t))
#          * ((x_f^2 + x_i^2) cos(omega t) - 2 x_f x_i) )
# (Mehler's formula summed over rungs). Checks seated in the tests:
#  (a) t -> 0: K approaches the free-particle kernel / delta limit;
#      at small stated t the phase and modulus match the free kernel
#      to a stated tolerance (the limit itself is a distribution and
#      is never evaluated AT t=0 — the validator refuses caustics).
#  (b) Ground state propagates to itself times e^{-i omega t/2}:
#      integral K psi_0 = phase * psi_0, measured by quadrature.
#  (c) Quarter period (omega t = pi/2): K is the scaled Fourier
#      kernel, K = sqrt(m omega/(2 pi i hbar)) e^{-i m omega x_f x_i/hbar}
#      — position becomes momentum, the oscillator as lens.
#  (d) Caustics at sin(omega t) = 0 (half-period refocusing): the
#      kernel collapses to a (phased) delta; evaluating the formula
#      there divides by zero, so the gate refuses |sin| < 1e-12 and
#      names the caustic. Fail closed at the exact coordinate where
#      the closed form parts from the distribution it represents.
# ---------------------------------------------------------------------
CAUSTIC_SIN_TOLERANCE = 1e-12


def mehler_propagator(x_final, x_initial, t, m, omega, hbar=HBAR):
    """K(x_f, t; x_i, 0) [1/m], complex. Refuses caustic times."""
    xf = _finite_number(x_final, "x_final")
    xi = _finite_number(x_initial, "x_initial")
    t = _finite_number(t, "time t")
    m, omega, hbar = _oscillator(m, omega, hbar)
    s = math.sin(omega * t)
    if abs(s) < CAUSTIC_SIN_TOLERANCE:
        raise ValueError(
            f"caustic at omega*t={omega * t!r}: sin(omega t)={s:.3e}; "
            "the Mehler kernel is a phased delta there, not a number — "
            "step off the half-period coordinate to evaluate")
    c = math.cos(omega * t)
    prefactor = cmath.sqrt(m * omega / (2.0 * math.pi * 1j * hbar * s))
    phase = (1j * m * omega / (2.0 * hbar * s)
             * ((xf * xf + xi * xi) * c - 2.0 * xf * xi))
    return prefactor * cmath.exp(phase)


def free_particle_propagator(x_final, x_initial, t, m, hbar=HBAR):
    """K_free = sqrt(m/(2 pi i hbar t)) exp(i m (x_f-x_i)^2/(2 hbar t)).
    Seated as the t->0 court for the Mehler kernel: for omega t << 1
    the well has not yet acted and the two kernels must agree."""
    xf = _finite_number(x_final, "x_final")
    xi = _finite_number(x_initial, "x_initial")
    t = _finite_number(t, "time t")
    m = _positive(m, "mass m")
    hbar = _positive(hbar, "hbar")
    if t == 0.0:
        raise ValueError("free propagator at t=0 is a delta distribution, not a number")
    prefactor = cmath.sqrt(m / (2.0 * math.pi * 1j * hbar * t))
    return prefactor * cmath.exp(1j * m * (xf - xi) ** 2 / (2.0 * hbar * t))


def propagate_ground_state(x_final, t, m, omega, hbar=HBAR,
                           half_width_lengths=10.0, intervals=4000):
    """Numeric integral of K(x_f,t;x') psi_0(x') dx' over a stated
    window. Court: must equal e^{-i omega t/2} psi_0(x_f). Simpson
    on the real and imaginary parts separately (the quadrature gate
    is real; complex honesty is kept by splitting, not by casting)."""
    xf = _finite_number(x_final, "x_final")
    m, omega, hbar = _oscillator(m, omega, hbar)
    half = _positive(half_width_lengths, "half_width_lengths") * oscillator_length(m, omega, hbar)

    def integrand(xp):
        return mehler_propagator(xf, xp, t, m, omega, hbar) * wavefunction(0, xp, m, omega, hbar)

    re = simpson_integrate(lambda xp: integrand(xp).real, -half, half, intervals)
    im = simpson_integrate(lambda xp: integrand(xp).imag, -half, half, intervals)
    return complex(re, im)


# ---------------------------------------------------------------------
# XI. THERMAL OCCUPATION — how many rungs heat alone will climb.
# MECHANISM: Bose occupation nbar = 1/(exp(h f/(k_B T)) - 1).
# Two regimes, one formula: h f << k_B T (audio, radio) gives
# nbar ~= k_B T/(h f) >> 1 — the classical equipartition limit, the
# quantum ladder drowned in thermal rungs; h f >> k_B T (optical)
# gives nbar ~= exp(-h f/(k_B T)) ~ 0 — the mode frozen in its
# ground state. expm1 is used so the small-argument regime keeps
# full precision instead of cancelling 1 against 1; the large-
# argument regime is guarded so exp() overflow becomes the honest
# answer 0.0, stated, not an exception leaking as a crash.
# ---------------------------------------------------------------------
def thermal_occupation(frequency_hz, temperature_k):
    """Mean thermal rung occupation nbar(f, T), dimensionless."""
    f = _positive(frequency_hz, "frequency f")
    temp = _positive(temperature_k, "temperature T")
    exponent = PLANCK_H * f / (BOLTZMANN_K * temp)
    if exponent > 700.0:
        # exp(700) nears float ceiling; occupation is below 1e-304,
        # zero at any stated tolerance. Returned, not raised: this
        # is a true physical answer (frozen mode), not bad input.
        return 0.0
    return 1.0 / math.expm1(exponent)


def characteristic_temperature(frequency_hz):
    """T* = h f / k_B [K]: the temperature at which one rung costs
    one thermal unit. T >> T* classical, T << T* frozen."""
    f = _positive(frequency_hz, "frequency f")
    return PLANCK_H * f / BOLTZMANN_K


# ---------------------------------------------------------------------
# XII. THE TRITONAL SEAT — 432, 432*sqrt(2), 864 Hz, weighed.
# MECHANISM: for a tone treated as one harmonic mode, spacing = h f,
# zero-point = h f/2. Ratios follow the frequency ratios exactly
# (1 : sqrt(2) : 2) because h is a common factor — the seat's whole
# content is that the quantum of a 432 Hz mode is ~1.8e-12 eV, some
# ten orders below k_B T at 300 K (0.02585 eV), so at room
# temperature the mode holds ~1.45e10 thermal rungs: utterly classical, its quantum
# grain invisible to any thermal measurement. The optical seat
# (500 THz, spacing ~2.07 eV, T* ~ 24000 K) is the opposite pole:
# frozen at 300 K. Same ladder, opposite ends of the thermal world.
# DOCTRINE: the seat claims arithmetic, not metaphysics. What 432 Hz
# means is the founder's pen; what h*432 weighs is measured here.
# ---------------------------------------------------------------------
@dataclass(frozen=True)
class TritonalSeat:
    frequency_hz: float
    ratio_to_432: float
    level_spacing_j: float
    level_spacing_ev: float
    zero_point_j: float
    zero_point_ev: float
    characteristic_temperature_k: float
    thermal_occupation_300k: float


def tritonal_seat(temperature_k=300.0):
    """The three tritonal modes weighed at a stated temperature."""
    temp = _positive(temperature_k, "temperature T")
    seats = []
    for f in TRITONAL_FREQUENCIES_HZ:
        spacing_j = PLANCK_H * f
        seats.append(TritonalSeat(
            frequency_hz=f,
            ratio_to_432=f / TRITONAL_FREQUENCIES_HZ[0],
            level_spacing_j=spacing_j,
            level_spacing_ev=joules_to_ev(spacing_j),
            zero_point_j=0.5 * spacing_j,
            zero_point_ev=joules_to_ev(0.5 * spacing_j),
            characteristic_temperature_k=characteristic_temperature(f),
            thermal_occupation_300k=thermal_occupation(f, temp),
        ))
    return seats


def optical_reference_seat(temperature_k=300.0):
    """The 500 THz comparison mode, same weighing, opposite regime."""
    temp = _positive(temperature_k, "temperature T")
    f = OPTICAL_REFERENCE_HZ
    spacing_j = PLANCK_H * f
    return TritonalSeat(
        frequency_hz=f,
        ratio_to_432=f / TRITONAL_FREQUENCIES_HZ[0],
        level_spacing_j=spacing_j,
        level_spacing_ev=joules_to_ev(spacing_j),
        zero_point_j=0.5 * spacing_j,
        zero_point_ev=joules_to_ev(0.5 * spacing_j),
        characteristic_temperature_k=characteristic_temperature(f),
        thermal_occupation_300k=thermal_occupation(f, temp),
    )


# ---------------------------------------------------------------------
# XIII. DEMONSTRATION — the instrument played once, numbers printed.
# A reference oscillator (m = omega = hbar = 1, natural units) for
# the ladder/uncertainty tables, then the tritonal seat in SI.
# ---------------------------------------------------------------------
def main():
    print("93 — Quantum Harmonic Oscillator, Slice C instrument")
    print("Natural units m = omega = hbar = 1 for the ladder tables.\n")
    print(" n   E_n      Delta x  Delta p  product  product/(hbar/2)  x_tp")
    for n in range(6):
        u = uncertainties(n, 1.0, 1.0, hbar=1.0)
        x_tp, _ = turning_points(n, 1.0, 1.0, hbar=1.0)
        print(f" {n}   {energy_level(n, 1.0, hbar=1.0):.3f}    "
              f"{u.delta_x:.4f}   {u.delta_p:.4f}   {u.product:.4f}   "
              f"{u.ratio_to_floor:.1f}              {x_tp:.4f}")
    print("\nDensity integrals (Simpson, +/-12 oscillator lengths):")
    for n in range(4):
        print(f"  n={n}: integral |psi_n|^2 = "
              f"{density_integral(n, 1.0, 1.0, hbar=1.0):.12f}")
    print(f"\nForbidden-region leak n=0: "
          f"{forbidden_region_probability(0, 1.0, 1.0, hbar=1.0):.12f}"
          f"  (erfc(1) = {math.erfc(1.0):.12f})")
    print("\nTritonal seat at 300 K (SI):")
    print(" f [Hz]        spacing [J]     spacing [eV]    ZPE [J]         "
          "T* [K]      nbar(300K)")
    for seat in tritonal_seat(300.0) + [optical_reference_seat(300.0)]:
        print(f" {seat.frequency_hz:<13.6g} {seat.level_spacing_j:.6e}  "
              f"{seat.level_spacing_ev:.6e}  {seat.zero_point_j:.6e}  "
              f"{seat.characteristic_temperature_k:.6e}  "
              f"{seat.thermal_occupation_300k:.6e}")
    print("\n93 — Live, Love, and let Love, Live.")


if __name__ == "__main__":
    main()

# =====================================================================
# Closing: the ladder is climbed by arithmetic, the wavefunction by
# recurrence, the integral by quadrature, and every gate states its
# law. What is NOT-SEATED is printed in research/SLICE-C.md, never
# vanished. Method of Science. Aim of Religion.
# 93 — Live, Love, and let Love, Live.
# =====================================================================
