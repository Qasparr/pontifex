#!/usr/bin/env python3
# 93 — BUDGET LAW / RIEMANN court instrument (Slice A, math court).
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# XXIV day of December, Dies Iovis, Sol in Capricorn,
# Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism: Method of Science, Aim of Religion.
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# SPDX: LicenseRef-EE-ARR-FR-1.2
#
# MECHANISM: this instrument recomputes, from first principles, every
# algebraic identity in the Budget Law summary under court:
#   disc = Delta^2 + 8A,  gamma_pm = -Delta/2 +- sqrt(disc)/2,
#   gamma^2 + Delta*gamma - 2A = 0,  s_pm = 1/2 + i*gamma_pm,
#   lambda = s(1-s) = 1/4 + gamma^2.
# It then stress-tests the two places where algebra could be mistaken
# for a proof about the Riemann zeta function: (1) surjectivity — ANY
# pair of real ordinates fits some (Delta, A), so the parametrization
# selects nothing; (2) a concrete non-zero, gamma = 1 (A = 1/2,
# Delta = 0), whose s = 1/2 + i lies on the critical line yet is not
# a zeta zero. A hypothetical off-line zero is also mapped, to show
# exactly which reality assumption breaks.
#
# DOCTRINE: reasoning rides with every assignment; a value without its
# reasoning is not shippable. Constructed points on the line are never
# promoted to zeros of zeta. Gates carry reasoning, proof, and lift
# (see ../research/SLICE-A.md). Correspondence never promoted past
# evidence; the Riemann Hypothesis itself is neither proved nor
# disproved here — only the inference from this algebra to RH is courted.
#
# EDUCATIONAL NOTE: the whole court turns on quantifiers.
#   What the algebra shows:  for all real Delta, A with disc >= 0,
#                            the constructed s has Re(s) = 1/2.
#   What RH asserts:         for all nontrivial zeros rho of zeta,
#                            Re(rho) = 1/2.
# The first statement never mentions zeta, so it cannot, by itself,
# discharge the second. A bridge theorem — every nontrivial zero
# arises from independently-defined real (Delta, A) — would be needed,
# and proving that bridge without assuming Re(rho) = 1/2 is the entire
# difficulty of RH. Assuming real gamma IS assuming the conclusion,
# because gamma real is exactly Re(s) = 1/2 in disguise.

from __future__ import annotations

import cmath
import json
import math


# --- Core parametrization -------------------------------------------------
# MECHANISM: plain quadratic formula. Nothing zeta-shaped enters here;
# that absence is itself Exhibit 1 of the court.

def discriminant(delta: float, a: float) -> float:
    """disc = Delta^2 + 8A. The 'Budget Law' P^2 is this quantity."""
    return delta * delta + 8.0 * a


def gamma_pair(delta: float, a: float) -> tuple[float, float]:
    """Real roots gamma_-, gamma_+ of gamma^2 + Delta*gamma - 2A = 0.

    Raises ValueError when disc < 0: real gamma is an ASSUMPTION
    (disc >= 0), not a theorem about arbitrary real Delta, A.
    """
    disc = discriminant(delta, a)
    if disc < 0.0:
        raise ValueError(f"disc={disc} < 0: no real gamma pair")
    root = math.sqrt(disc)
    return (-delta - root) / 2.0, (-delta + root) / 2.0


def gamma_pair_complex(delta: complex, a: complex) -> tuple[complex, complex]:
    """Complex extension, used only to map hypothetical off-line zeros."""
    root = cmath.sqrt(delta * delta + 8.0 * a)
    return (-delta - root) / 2.0, (-delta + root) / 2.0


def s_of_gamma(gamma: complex) -> complex:
    """s = 1/2 + i*gamma. Re(s) = 1/2 iff gamma is real — by construction."""
    return 0.5 + 1j * gamma


def lambda_of_s(s: complex) -> complex:
    """lambda = s(1-s), the eigenvalue-shaped quantity of the summary."""
    return s * (1.0 - s)


def params_for_pair(gamma_minus: complex, gamma_plus: complex) -> tuple[complex, complex]:
    """Inverse map (Vieta): Delta = -(g- + g+), A = -(g- * g+)/2.

    MECHANISM: this inverse existing for EVERY pair is the surjectivity
    exhibit — the parametrization constrains no ordinate pair at all.
    """
    delta = -(gamma_minus + gamma_plus)
    a = -(gamma_minus * gamma_plus) / 2.0
    return delta, a


def params_for_ordinate(gamma: float) -> tuple[float, float]:
    """Delta = 0 seating of a single ordinate: A = gamma^2 / 2."""
    return 0.0, gamma * gamma / 2.0


def gamma_of_s(s: complex) -> complex:
    """gamma = -i(s - 1/2). For s = sigma + it: gamma = t - i(sigma - 1/2).

    DOCTRINE: read this line slowly — gamma is real EXACTLY when
    sigma = 1/2. Any 'proof' that begins by taking gamma real has
    seated the conclusion in its premises.
    """
    return -1j * (s - 0.5)


def offline_lambda(sigma: float, t: float) -> complex:
    """lambda for a hypothetical zero rho = sigma + it.

    lambda = sigma(1-sigma) + t^2 + i*t*(1 - 2*sigma): real iff
    sigma = 1/2 (for t != 0). The constructed lambda = 1/4 + gamma^2
    is real because sigma was fixed at 1/2 before lambda was computed.
    """
    return lambda_of_s(complex(sigma, t))


def zeta_abs(s: complex) -> float:
    """|zeta(s)| via mpmath (lazy import; only the exhibits need it)."""
    from mpmath import mp, zeta

    mp.dps = 30
    return float(abs(zeta(mp.mpc(s.real, s.imag))))


# --- Exhibits -------------------------------------------------------------
# MECHANISM: each exhibit is a number the court report cites; tests pin
# them so prose and instrument can never drift apart silently.

FIRST_ZERO_ORDINATE = 14.134725141734693  # known ordinate, used as INPUT only


def exhibits() -> dict:
    """All numeric exhibits cited in SLICE-A.md, recomputed live."""
    # Counterexample: gamma = 1 sits on the line, is not a zeta zero.
    d0, a0 = params_for_ordinate(1.0)
    s_counter = s_of_gamma(1.0)

    # Fitting the first zero: A is derived FROM the known ordinate,
    # so this describes the zero; it does not predict it.
    _, a_first = params_for_ordinate(FIRST_ZERO_ORDINATE)
    s_first = s_of_gamma(FIRST_ZERO_ORDINATE)

    # Hypothetical off-line zero and its functional-equation partner.
    sigma, t = 0.6, FIRST_ZERO_ORDINATE
    rho = complex(sigma, t)
    partner = 1.0 - rho  # FE pairing rho <-> 1 - rho
    d_pair, a_pair = params_for_pair(gamma_of_s(rho), gamma_of_s(partner))
    d_conj, a_conj = params_for_pair(gamma_of_s(rho), gamma_of_s(rho.conjugate()))

    # disc < 0: gamma goes complex and s leaves the line entirely.
    g_neg = gamma_pair_complex(0.0, -1.0)

    return {
        "counterexample": {
            "delta": d0, "A": a0, "gamma": 1.0,
            "s": [s_counter.real, s_counter.imag],
            "lambda": lambda_of_s(s_counter).real,
            "abs_zeta_s": zeta_abs(s_counter),
        },
        "first_zero_fit": {
            "gamma_input": FIRST_ZERO_ORDINATE, "A_derived": a_first,
            "abs_zeta_s": zeta_abs(s_first),
        },
        "offline_hypothetical": {
            "rho": [rho.real, rho.imag],
            "lambda": [offline_lambda(sigma, t).real,
                       offline_lambda(sigma, t).imag],
            "gamma_rho": [gamma_of_s(rho).real, gamma_of_s(rho).imag],
            "fe_pair_params": {"Delta": [d_pair.real, d_pair.imag],
                               "A": [a_pair.real, a_pair.imag]},
            "conjugate_pair_params": {"Delta": [d_conj.real, d_conj.imag],
                                      "A": [a_conj.real, a_conj.imag]},
        },
        "negative_disc": {
            "delta": 0.0, "A": -1.0,
            "gamma": [[g.real, g.imag] for g in g_neg],
            "s": [[s_of_gamma(g).real, s_of_gamma(g).imag] for g in g_neg],
        },
    }


if __name__ == "__main__":
    # MECHANISM: print exhibits as JSON so any reader can re-run the court.
    print(json.dumps(exhibits(), indent=2))

# 93 — Live, Love, and let Love, Live.
