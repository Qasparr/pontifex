#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# =====================================================================
# 93
#
# TESTS — QVANTVM HARMONIC OSCILLATOR, Slice C Instrument
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# dies mercurii, Moon 10 / Day 27 of 28, Anno V:xii e.n.
# (Sol/Luna degrees NOT-SEATED: DE421/skyfield absent on this host.)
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
# DOCTRINE OF THIS SUITE: tolerances are stated BEFORE the run, in
# each test's comment, with the reason for the number. Analytic
# identities: 1e-12..1e-15 relative (float round-off). Simpson
# quadrature on unit quantities: 1e-8..1e-10 (h^4 error on the stated
# grids, tails priced). Mehler propagation: 1e-6 (oscillatory kernel,
# quadrature-limited). A test that cannot name its killing evidence
# is not seated here.
# =====================================================================

"""Unit tests for qho.py — pure stdlib unittest, no numpy assumed."""

import cmath
import math
import unittest

import qho


class TestSpectrum(unittest.TestCase):
    # MECHANISM: E_n = hbar*omega*(n+1/2); equal spacing; ZPE = half.

    def test_ground_state_is_half_quantum(self):
        # Tolerance 1e-15 relative: one multiplication, exact form.
        self.assertAlmostEqual(qho.energy_level(0, 2.0, hbar=3.0), 3.0, places=14)

    def test_equal_spacing(self):
        levels = qho.energy_levels(8, 1.7, hbar=0.9)
        for a, b in zip(levels, levels[1:]):
            self.assertAlmostEqual(b - a, 0.9 * 1.7, places=14)

    def test_zero_point_is_half_spacing(self):
        self.assertAlmostEqual(qho.zero_point_energy(432.0 * 2 * math.pi),
                               0.5 * qho.PLANCK_H * 432.0, delta=1e-45)

    def test_ev_conversion_round_trip(self):
        self.assertAlmostEqual(qho.joules_to_ev(qho.EV_IN_JOULES), 1.0, places=15)


class TestLadder(unittest.TestCase):
    # MECHANISM: a|n>=sqrt(n)|n-1>, a-dagger|n>=sqrt(n+1)|n+1>, N, H,
    # truncated commutator interior 1 / top -(dim-1), trace 0.

    def test_lowering_basis(self):
        out = qho.apply_lowering(qho.basis_vector(3, 6))
        self.assertAlmostEqual(out[2], math.sqrt(3))
        self.assertAlmostEqual(qho.norm(out), math.sqrt(3))

    def test_lowering_ground_annihilates(self):
        out = qho.apply_lowering(qho.basis_vector(0, 4))
        self.assertTrue(all(c == 0 for c in out))

    def test_raising_basis_extends(self):
        out = qho.apply_raising(qho.basis_vector(2, 3))
        self.assertEqual(len(out), 4)  # grows, never truncates silently
        self.assertAlmostEqual(out[3], math.sqrt(3))

    def test_number_and_hamiltonian_eigenvalues(self):
        vec = qho.basis_vector(4, 7)
        self.assertAlmostEqual(qho.apply_number(vec)[4], 4)
        self.assertAlmostEqual(qho.apply_hamiltonian(vec, 2.0, hbar=1.0)[4], 9.0)

    def test_commutator_on_interior_state(self):
        # [a, a-dagger]|n> = |n> for n below the truncation top.
        for n in range(5):
            vec = qho.basis_vector(n, 8)
            lhs = qho.apply_lowering(qho.apply_raising(vec))[:8]
            rhs = qho.apply_raising(qho.apply_lowering(vec))
            diff = [a - b for a, b in zip(lhs, rhs)]
            self.assertAlmostEqual(diff[n], 1.0, places=14)
            self.assertAlmostEqual(qho.norm(diff), 1.0, places=14)

    def test_truncated_commutator_diagonal_and_trace(self):
        diag = qho.truncated_commutator_diagonal(6)
        self.assertEqual(diag, [1.0, 1.0, 1.0, 1.0, 1.0, -5.0])
        self.assertAlmostEqual(sum(diag), 0.0)  # finite [A,B] is traceless

    def test_position_momentum_matrix_elements(self):
        # Natural units: x_01 = 1/sqrt2, p_01 = -i/sqrt2, p_10 = +i/sqrt2.
        x = qho.position_matrix(4, 1.0, 1.0, hbar=1.0)
        p = qho.momentum_matrix(4, 1.0, 1.0, hbar=1.0)
        self.assertAlmostEqual(x[0][1], 1 / math.sqrt(2), places=14)
        self.assertAlmostEqual(p[0][1], -1j / math.sqrt(2), places=14)
        self.assertAlmostEqual(p[1][0], 1j / math.sqrt(2), places=14)
        self.assertTrue(all(x[k][k] == 0 and p[k][k] == 0 for k in range(4)))


class TestWavefunction(unittest.TestCase):
    # MECHANISM: Hermite recurrence vs normalised-psi recurrence (two
    # roads), parity, nodes, normalisation and orthogonality by
    # Simpson quadrature (tolerance 1e-9: h=24/4000 lengths, h^4).

    def test_hermite_known_values(self):
        # H_0=1, H_1=2x, H_2=4x^2-2, H_3=8x^3-12x at x=0.7.
        x = 0.7
        self.assertAlmostEqual(qho.hermite_physicists(0, x), 1.0)
        self.assertAlmostEqual(qho.hermite_physicists(1, x), 2 * x)
        self.assertAlmostEqual(qho.hermite_physicists(2, x), 4 * x * x - 2)
        self.assertAlmostEqual(qho.hermite_physicists(3, x), 8 * x ** 3 - 12 * x)

    def test_wavefunction_matches_hermite_formula(self):
        # psi_n = alpha^1/4 pi^-1/4 (2^n n!)^-1/2 H_n(xi) e^{-xi^2/2},
        # natural units alpha=1. Two recurrences, one bridge, 1e-13.
        for n in range(7):
            for x in (-1.3, -0.2, 0.0, 0.55, 1.8):
                expected = (math.pi ** -0.25 / math.sqrt(2 ** n * math.factorial(n))
                            * qho.hermite_physicists(n, x) * math.exp(-x * x / 2))
                self.assertAlmostEqual(qho.wavefunction(n, x, 1.0, 1.0, hbar=1.0),
                                       expected, places=13)

    def test_parity(self):
        for n in range(6):
            for x in (0.3, 1.1):
                self.assertAlmostEqual(
                    qho.wavefunction(n, -x, 1.0, 1.0, hbar=1.0),
                    (-1) ** n * qho.wavefunction(n, x, 1.0, 1.0, hbar=1.0),
                    places=14)

    def test_nodes(self):
        # psi_1 node at 0; psi_2 nodes at xi = +/- 1/sqrt2.
        self.assertAlmostEqual(qho.wavefunction(1, 0.0, 1.0, 1.0, hbar=1.0), 0.0, places=15)
        for s in (-1, 1):
            self.assertAlmostEqual(
                qho.wavefunction(2, s / math.sqrt(2), 1.0, 1.0, hbar=1.0),
                0.0, places=14)

    def test_normalisation_by_quadrature(self):
        for n in range(6):
            self.assertAlmostEqual(
                qho.density_integral(n, 1.0, 1.0, hbar=1.0), 1.0, delta=1e-9)

    def test_orthogonality_by_quadrature(self):
        for n, k in ((0, 1), (0, 2), (1, 3), (2, 5)):
            self.assertAlmostEqual(
                qho.overlap_integral(n, k, 1.0, 1.0, hbar=1.0), 0.0, delta=1e-9)
        self.assertAlmostEqual(
            qho.overlap_integral(3, 3, 1.0, 1.0, hbar=1.0), 1.0, delta=1e-9)

    def test_si_scaling_ground_density_peak(self):
        # |psi_0(0)|^2 = sqrt(m omega/(pi hbar)); electron-mass-scale
        # numbers, checked in SI so units are exercised, not assumed.
        m, omega = 9.1093837015e-31, 1.0e15
        expected = math.sqrt(m * omega / (math.pi * qho.HBAR))
        self.assertAlmostEqual(qho.probability_density(0, 0.0, m, omega),
                               expected, delta=expected * 1e-13)


class TestUncertainty(unittest.TestCase):
    # MECHANISM: product = hbar(n+1/2) >= hbar/2, ground saturates,
    # ratio 2n+1; mass/omega cancel in the product.

    def test_products_n0_to_n5(self):
        for n in range(6):
            u = qho.uncertainties(n, 2.0, 3.0, hbar=1.0)
            self.assertAlmostEqual(u.product, n + 0.5, places=13)
            self.assertGreaterEqual(u.product, 0.5 - 1e-15)  # float floor
            self.assertAlmostEqual(u.ratio_to_floor, 2 * n + 1, places=12)

    def test_ground_saturates(self):
        u = qho.uncertainties(0, 1.0, 1.0)  # SI hbar
        self.assertAlmostEqual(u.product, qho.HBAR / 2, delta=qho.HBAR * 1e-14)

    def test_product_invariant_under_squeeze(self):
        a = qho.uncertainties(2, 1.0, 1.0, hbar=1.0)
        b = qho.uncertainties(2, 100.0, 1.0, hbar=1.0)  # m*omega x100: dx /10, dp x10
        self.assertAlmostEqual(a.product, b.product, places=13)
        self.assertNotAlmostEqual(a.delta_x, b.delta_x, places=3)


class TestTurningPoints(unittest.TestCase):
    def test_turning_point_values(self):
        for n in range(6):
            x_tp, x_neg = qho.turning_points(n, 1.0, 1.0, hbar=1.0)
            self.assertAlmostEqual(x_tp, math.sqrt(2 * n + 1), places=13)
            self.assertAlmostEqual(x_neg, -x_tp, places=15)

    def test_potential_at_turning_point_equals_energy(self):
        m, omega = 2.5, 0.7
        for n in range(4):
            x_tp, _ = qho.turning_points(n, m, omega, hbar=1.0)
            self.assertAlmostEqual(0.5 * m * omega ** 2 * x_tp ** 2,
                                   qho.energy_level(n, omega, hbar=1.0), places=13)

    def test_forbidden_leak_ground_is_erfc1(self):
        # Quadrature vs math.erfc: two roads, tolerance 1e-9.
        self.assertAlmostEqual(
            qho.forbidden_region_probability(0, 1.0, 1.0, hbar=1.0),
            math.erfc(1.0), delta=1e-9)

    def test_forbidden_leak_decreases_with_n(self):
        leaks = [qho.forbidden_region_probability(n, 1.0, 1.0, hbar=1.0)
                 for n in range(4)]
        self.assertTrue(all(a > b for a, b in zip(leaks, leaks[1:])))
        self.assertTrue(all(0.0 < leak < 0.5 for leak in leaks))


class TestCoherent(unittest.TestCase):
    # MECHANISM: Poisson(mu=|alpha|^2); mean=variance=mu; a|alpha> =
    # alpha|alpha> on interior components; <H>=hbar omega(mu+1/2).

    def test_poisson_normalisation_mean_variance(self):
        total, mean, var = qho.poisson_moments_truncated(3.0, 60)
        self.assertAlmostEqual(total, 1.0, delta=1e-12)
        self.assertAlmostEqual(mean, 3.0, delta=1e-10)
        self.assertAlmostEqual(var, 3.0, delta=1e-9)

    def test_coherent_probabilities_are_poisson(self):
        alpha = 1.2 - 0.5j
        mu = abs(alpha) ** 2
        for n in range(10):
            self.assertAlmostEqual(qho.coherent_probability(alpha, n),
                                   qho.poisson_probability(mu, n), places=14)
            self.assertAlmostEqual(abs(qho.coherent_coefficient(alpha, n)) ** 2,
                                   qho.poisson_probability(mu, n), places=13)

    def test_alpha_zero_is_ground_state(self):
        vec = qho.coherent_state_vector(0.0, 5)
        self.assertEqual(vec[0], 1.0 + 0j)
        self.assertTrue(all(c == 0 for c in vec[1:]))

    def test_lowering_eigenstate_property(self):
        alpha = 0.8 + 0.6j  # |alpha| = 1
        vec = qho.coherent_state_vector(alpha, 40)
        lowered = qho.apply_lowering(vec)
        # Interior components (away from truncation top): a|alpha>=alpha|alpha>.
        for k in range(20):
            self.assertAlmostEqual(lowered[k], alpha * vec[k], places=13)

    def test_mean_energy_and_saturated_uncertainty(self):
        alpha = 2.0
        self.assertAlmostEqual(qho.coherent_mean_energy(alpha, 3.0, hbar=1.0),
                               3.0 * (4.0 + 0.5), places=13)
        dx, dp, product = qho.coherent_uncertainties(2.0, 5.0, hbar=1.0)
        self.assertAlmostEqual(product, 0.5, places=14)


class TestMehler(unittest.TestCase):
    # MECHANISM: ground-state propagation phase, quarter-period
    # Fourier kernel, short-time free-particle limit, caustic refusal.

    def test_ground_state_propagates_with_phase(self):
        # Integral K psi_0 = e^{-i omega t/2} psi_0; quadrature tol 1e-6.
        t = 0.7
        for xf in (-0.8, 0.0, 0.45):
            got = qho.propagate_ground_state(xf, t, 1.0, 1.0, hbar=1.0)
            expected = cmath.exp(-0.5j * t) * qho.wavefunction(0, xf, 1.0, 1.0, hbar=1.0)
            self.assertAlmostEqual(got, expected, delta=1e-6)

    def test_quarter_period_is_fourier_kernel(self):
        # omega t = pi/2: K = sqrt(1/(2 pi i)) e^{-i xf xi} (natural units).
        xf, xi = 0.4, -0.9
        got = qho.mehler_propagator(xf, xi, math.pi / 2, 1.0, 1.0, hbar=1.0)
        expected = cmath.sqrt(1.0 / (2 * math.pi * 1j)) * cmath.exp(-1j * xf * xi)
        self.assertAlmostEqual(got, expected, places=13)

    def test_short_time_matches_free_particle(self):
        # omega t = 0.01: well barely acted; relative agreement 1e-3
        # stated (correction is O((omega t)^2) in the exponent scale).
        t = 0.01
        got = qho.mehler_propagator(0.3, -0.2, t, 1.0, 1.0, hbar=1.0)
        free = qho.free_particle_propagator(0.3, -0.2, t, 1.0, hbar=1.0)
        self.assertLess(abs(got - free) / abs(free), 1e-3)

    def test_caustic_refused(self):
        for t in (0.0, math.pi, 2 * math.pi):
            with self.assertRaises(ValueError):
                qho.mehler_propagator(0.0, 0.0, t, 1.0, 1.0, hbar=1.0)

    def test_propagator_symmetry(self):
        # K(xf, xi) = K(xi, xf): reciprocity of the kernel.
        a = qho.mehler_propagator(0.5, -1.1, 0.9, 1.0, 1.0, hbar=1.0)
        b = qho.mehler_propagator(-1.1, 0.5, 0.9, 1.0, 1.0, hbar=1.0)
        self.assertAlmostEqual(a, b, places=14)


class TestTritonalSeat(unittest.TestCase):
    # MECHANISM: spacing = h f, ZPE = h f/2, ratios 1:sqrt2:2,
    # nbar(300K) ~ kT/(h f) >> 1 classical; optical frozen.

    def test_frequencies_and_ratios(self):
        seats = qho.tritonal_seat(300.0)
        self.assertEqual(len(seats), 3)
        self.assertAlmostEqual(seats[0].frequency_hz, 432.0)
        self.assertAlmostEqual(seats[1].frequency_hz, 432.0 * math.sqrt(2), places=12)
        self.assertAlmostEqual(seats[2].frequency_hz, 864.0)
        ratios = [s.level_spacing_j / seats[0].level_spacing_j for s in seats]
        self.assertAlmostEqual(ratios[0], 1.0, places=14)
        self.assertAlmostEqual(ratios[1], math.sqrt(2), places=14)
        self.assertAlmostEqual(ratios[2], 2.0, places=14)

    def test_spacing_and_zpe_values_432(self):
        seat = qho.tritonal_seat(300.0)[0]
        self.assertAlmostEqual(seat.level_spacing_j, qho.PLANCK_H * 432.0,
                               delta=1e-46)
        self.assertAlmostEqual(seat.zero_point_j, 0.5 * qho.PLANCK_H * 432.0,
                               delta=1e-46)
        # Order-of-magnitude seat: ~1.79e-12 eV spacing (stated range,
        # the exact value is printed by the instrument, not rounded here).
        self.assertTrue(1.7e-12 < seat.level_spacing_ev < 1.9e-12)

    def test_thermal_occupation_classical_at_audio(self):
        for seat in qho.tritonal_seat(300.0):
            classical = qho.BOLTZMANN_K * 300.0 / (qho.PLANCK_H * seat.frequency_hz)
            # nbar = kT/(hf) - 1/2 + ... : relative agreement 1e-9,
            # absolute occupation > 1e9 at all three seats (utterly classical).
            self.assertGreater(seat.thermal_occupation_300k, 1e9)
            self.assertAlmostEqual(seat.thermal_occupation_300k / classical,
                                   1.0, delta=1e-9)

    def test_optical_seat_frozen(self):
        seat = qho.optical_reference_seat(300.0)
        self.assertTrue(2.0 < seat.level_spacing_ev < 2.1)       # ~2.07 eV
        self.assertTrue(2.3e4 < seat.characteristic_temperature_k < 2.5e4)
        self.assertLess(seat.thermal_occupation_300k, 1e-30)     # frozen
        self.assertGreater(seat.thermal_occupation_300k, 0.0)    # but nonzero

    def test_characteristic_temperature_audio(self):
        # T* = h f/k_B for 432 Hz ~ 2.07e-8 K: nanokelvin scale.
        t_star = qho.characteristic_temperature(432.0)
        self.assertTrue(2.0e-8 < t_star < 2.2e-8)

    def test_thermal_occupation_limits(self):
        # Frozen limit returns honest 0.0 past float range, not a crash.
        self.assertEqual(qho.thermal_occupation(1e18, 1.0), 0.0)
        # Hot limit: nbar grows ~linearly in T.
        a = qho.thermal_occupation(432.0, 300.0)
        b = qho.thermal_occupation(432.0, 600.0)
        self.assertAlmostEqual(b / a, 2.0, delta=1e-9)


class TestValidatorsFailClosed(unittest.TestCase):
    # DOCTRINE: every gate names its law; bad input raises, never computes.

    def test_negative_and_zero_physics_refused(self):
        with self.assertRaises(ValueError):
            qho.energy_level(0, -1.0)
        with self.assertRaises(ValueError):
            qho.wavefunction(0, 0.0, 0.0, 1.0)
        with self.assertRaises(ValueError):
            qho.thermal_occupation(432.0, 0.0)
        with self.assertRaises(ValueError):
            qho.poisson_probability(-1.0, 0)

    def test_quantum_number_type_gate(self):
        for bad in (-1, 2.0, True, "3"):
            with self.assertRaises((TypeError, ValueError)):
                qho.energy_level(bad, 1.0)

    def test_nan_and_inf_refused(self):
        with self.assertRaises(ValueError):
            qho.wavefunction(0, math.nan, 1.0, 1.0)
        with self.assertRaises(ValueError):
            qho.energy_level(0, math.inf)

    def test_basis_and_vector_gates(self):
        with self.assertRaises(ValueError):
            qho.basis_vector(5, 5)
        with self.assertRaises(ValueError):
            qho.apply_lowering([])
        with self.assertRaises(ValueError):
            qho.inner_product([1, 0], [1, 0, 0])

    def test_simpson_gates(self):
        with self.assertRaises(ValueError):
            qho.simpson_integrate(lambda x: x, 0.0, 1.0, 3)   # odd panels
        with self.assertRaises(ValueError):
            qho.simpson_integrate(lambda x: x, 1.0, 0.0, 10)  # reversed bounds

    def test_simpson_exact_on_cubic(self):
        # Simpson integrates cubics exactly: int_0^1 x^3 = 1/4.
        self.assertAlmostEqual(
            qho.simpson_integrate(lambda x: x ** 3, 0.0, 1.0, 2), 0.25, places=15)


if __name__ == "__main__":
    unittest.main(verbosity=2)

# =====================================================================
# Closing: tolerances stated before the run, killing evidence named
# in every seat. Method of Science. Aim of Religion.
# 93 — Live, Love, and let Love, Live.
# =====================================================================
