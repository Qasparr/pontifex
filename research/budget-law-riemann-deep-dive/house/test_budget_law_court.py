#!/usr/bin/env python3
# 93 — Tests for the BUDGET LAW / RIEMANN court instrument (Slice A).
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
# MECHANISM: deterministic sweeps pin every identity the court marks
# VERIFIED, and pin the counterexamples behind every FAILS, so a verdict
# can never outlive the arithmetic that seated it.
# DOCTRINE: a test that only checks the happy path is a claim, not a
# proof; the off-line and disc<0 seats are tested with the same rigor
# as the on-line ones. Gates carry reasoning, proof, and lift.

import math
import random
import unittest

from budget_law_court import (
    FIRST_ZERO_ORDINATE,
    discriminant,
    exhibits,
    gamma_of_s,
    gamma_pair,
    gamma_pair_complex,
    lambda_of_s,
    offline_lambda,
    params_for_ordinate,
    params_for_pair,
    s_of_gamma,
    zeta_abs,
)

TOL = 1e-9


class TestIdentities(unittest.TestCase):
    """Seats A01/A03/A04/A05/A06/A07/A10: the algebra that holds."""

    def sweep(self):
        # Deterministic pseudo-random (Delta, A) with disc >= 0,
        # including negative A seats the summary's condition allows.
        rng = random.Random(93)
        for _ in range(500):
            delta = rng.uniform(-10, 10)
            a = rng.uniform(-(delta * delta) / 8.0, 50)  # disc >= 0 floor
            yield delta, a

    def test_quadratic_and_vieta(self):
        for delta, a in self.sweep():
            gm, gp = gamma_pair(delta, a)
            for g in (gm, gp):  # each root solves the quadratic
                self.assertAlmostEqual(g * g + delta * g - 2 * a, 0.0, delta=1e-7)
            self.assertAlmostEqual(gm + gp, -delta, delta=TOL)       # Vieta sum
            self.assertAlmostEqual(gm * gp, -2 * a, delta=1e-7)      # Vieta product
            # A01: P^2 = disc is the squared root separation.
            self.assertAlmostEqual((gp - gm) ** 2, discriminant(delta, a), delta=1e-7)

    def test_s_on_line_and_lambda(self):
        for delta, a in self.sweep():
            for g in gamma_pair(delta, a):
                s = s_of_gamma(g)
                self.assertAlmostEqual(s.real, 0.5, delta=TOL)       # A05 by construction
                lam = lambda_of_s(s)
                self.assertAlmostEqual(lam.imag, 0.0, delta=TOL)     # A06/A07
                self.assertAlmostEqual(lam.real, 0.25 + g * g, delta=1e-7)
                self.assertGreaterEqual(lam.real, 0.25)

    def test_reduced_delta_zero(self):
        # A10: Delta = 0, A >= 0  =>  gamma = +-sqrt(2A).
        for a in (0.0, 0.5, 2.0, 99.89522741619342):
            gm, gp = gamma_pair(0.0, a)
            self.assertAlmostEqual(gp, math.sqrt(2 * a), delta=TOL)
            self.assertAlmostEqual(gm, -math.sqrt(2 * a), delta=TOL)

    def test_disc_zero_double_root(self):
        gm, gp = gamma_pair(4.0, -2.0)  # disc = 16 - 16 = 0
        self.assertAlmostEqual(gm, -2.0, delta=TOL)
        self.assertAlmostEqual(gp, -2.0, delta=TOL)

    def test_negative_disc_refused_in_real_mode(self):
        # A15: reality of gamma is assumed (disc >= 0), never proved.
        with self.assertRaises(ValueError):
            gamma_pair(0.0, -1.0)
        gm, gp = gamma_pair_complex(0.0, -1.0)
        self.assertAlmostEqual(abs(gm.imag), math.sqrt(2), delta=TOL)
        # s leaves the critical line: Re(s) = 1/2 -+ sqrt(2), real s.
        self.assertAlmostEqual(s_of_gamma(gp).imag, 0.0, delta=TOL)
        self.assertNotAlmostEqual(s_of_gamma(gp).real, 0.5, delta=0.1)


class TestReflection(unittest.TestCase):
    """Seats A08/A09: which reflection is equivalent to Delta = 0."""

    def test_pair_reflection_iff_delta_zero(self):
        # A08: gamma_+ = -gamma_- (pair swaps under conjugation /
        # reflection through s = 1/2) iff Delta = 0, by Vieta sum.
        for delta, a in [(0.0, 2.0), (3.0, 2.0), (-5.0, 10.0), (0.0, 0.0)]:
            gm, gp = gamma_pair(delta, a)
            self.assertEqual(abs(gp + gm) < TOL, delta == 0.0)
            self.assertEqual(abs(s_of_gamma(gp).conjugate() - s_of_gamma(gm)) < TOL,
                             delta == 0.0)

    def test_critical_line_reflection_holds_for_all_delta(self):
        # A09 FAILS as an 'iff Delta = 0': 1 - conj(s) = s for every
        # on-line s, whatever Delta seated it.
        for delta, a in [(3.0, 2.0), (-7.0, 20.0)]:
            for g in gamma_pair(delta, a):
                s = s_of_gamma(g)
                self.assertAlmostEqual((1.0 - s.conjugate() - s).real, 0.0, delta=TOL)
                self.assertAlmostEqual((1.0 - s.conjugate() - s).imag, 0.0, delta=TOL)


class TestNoBridgeToZeta(unittest.TestCase):
    """Seats A11/A12/A13/A14/A16: where the RH inference parts."""

    def test_surjectivity_any_pair_fits(self):
        # A12: arbitrary ordinate pairs — including nonsense ones —
        # fit some real (Delta, A). The parametrization selects nothing.
        rng = random.Random(51)
        for _ in range(200):
            gm, gp = sorted((rng.uniform(-100, 100), rng.uniform(-100, 100)))
            delta, a = params_for_pair(gm, gp)
            back = gamma_pair(delta.real, a.real)
            self.assertAlmostEqual(back[0], gm, delta=1e-7)
            self.assertAlmostEqual(back[1], gp, delta=1e-7)

    def test_delta_is_not_offline_displacement(self):
        # A11: Delta moves the ordinate midpoint (-Delta/2); Re(s)
        # never moves. Delta = 6 still seats both s exactly on-line.
        gm, gp = gamma_pair(6.0, 2.0)
        self.assertAlmostEqual((gm + gp) / 2.0, -3.0, delta=TOL)
        for g in (gm, gp):
            self.assertAlmostEqual(s_of_gamma(g).real, 0.5, delta=TOL)

    def test_counterexample_gamma_one_not_a_zero(self):
        # A12/A13: gamma = 1 (Delta = 0, A = 1/2) is on the line and
        # |zeta(1/2 + i)| ~ 0.736, decisively not a zero.
        delta, a = params_for_ordinate(1.0)
        self.assertEqual((delta, a), (0.0, 0.5))
        self.assertGreater(zeta_abs(s_of_gamma(1.0)), 0.7)

    def test_first_zero_fit_is_description_not_prediction(self):
        # A16: A is computed FROM the known ordinate; zeta vanishes
        # there because the ordinate was fed in, not derived.
        _, a = params_for_ordinate(FIRST_ZERO_ORDINATE)
        self.assertAlmostEqual(a, 99.89522741619342, delta=1e-9)
        self.assertLess(zeta_abs(s_of_gamma(FIRST_ZERO_ORDINATE)), 1e-12)

    def test_offline_hypothetical_breaks_reality(self):
        # A14: rho = 0.6 + it. gamma_rho = t - 0.1i is not real;
        # lambda is not real; neither the FE pair (rho, 1-rho) nor
        # the conjugate pair fits real (Delta, A). Reality of the
        # parameters is equivalent to sigma = 1/2 — the conclusion.
        rho = complex(0.6, FIRST_ZERO_ORDINATE)
        g = gamma_of_s(rho)
        self.assertAlmostEqual(g.real, FIRST_ZERO_ORDINATE, delta=TOL)
        self.assertAlmostEqual(g.imag, -0.1, delta=TOL)
        lam = offline_lambda(0.6, FIRST_ZERO_ORDINATE)
        self.assertAlmostEqual(lam.imag, FIRST_ZERO_ORDINATE * (1 - 1.2), delta=TOL)
        self.assertNotAlmostEqual(lam.imag, 0.0, delta=0.1)
        _, a_fe = params_for_pair(g, gamma_of_s(1.0 - rho))
        self.assertNotAlmostEqual(a_fe.imag, 0.0, delta=0.1)   # A complex
        d_conj, _ = params_for_pair(g, gamma_of_s(rho.conjugate()))
        self.assertNotAlmostEqual(d_conj.imag, 0.0, delta=0.01)  # Delta complex
        # On-line control: sigma = 1/2 restores reality everywhere.
        self.assertAlmostEqual(offline_lambda(0.5, FIRST_ZERO_ORDINATE).imag,
                               0.0, delta=TOL)

    def test_exhibits_recompute(self):
        ex = exhibits()
        self.assertGreater(ex["counterexample"]["abs_zeta_s"], 0.7)
        self.assertLess(ex["first_zero_fit"]["abs_zeta_s"], 1e-12)
        self.assertNotAlmostEqual(
            ex["offline_hypothetical"]["lambda"][1], 0.0, delta=0.1)


if __name__ == "__main__":
    unittest.main(verbosity=2)

# 93 — Live, Love, and let Love, Live.
