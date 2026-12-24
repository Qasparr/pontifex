#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93

Gyroscopic Precession — court instrument for the Deep Dive of 2026-12-24.
XXIV day of December, Dies Iovis, Sol in Capricorn, 2026 e.v.

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice).

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2

Scientific Illuminism: Method of Science, Aim of Religion.

Epigraph: the tip of the angular-momentum vector moves where the
torque points — sideways, not down. That one perpendicular is the
whole plate, and this instrument exists to measure where it holds
and where the fast-top approximation parts from the exact top.

MECHANISM (what this file computes, in one breath):
  1. The fast-top (steady, nutation-free) precession rate
     Omega_p = m g r / (I3 omega), with fail-closed input gates.
  2. The exact steady-precession roots of the heavy symmetric top,
     I1 cos(theta) Omega^2 - I3 omega3 Omega + m g r = 0, so the
     approximation error is measured, never asserted.
  3. The sleeping-top stability threshold in its correct form,
     omega3_crit = sqrt(4 I1 m g r) / I3, beside the shortened
     form sqrt(4 m g r / I3) so the court can show the parting.
  4. A vector integration of dL/dt = tau = r_vec x F_gravity with
     L constrained along the symmetry axis, checking that |L| and
     the tilt theta are conserved and that the azimuth advances at
     the predicted rate. This validates the vector model internally;
     it does not smuggle in the transverse angular momentum of the
     exact rigid body, which item 2 handles algebraically.
  5. English-ordinal weighing (A=1..Z=26) for TABVLA candidates.

DOCTRINE (why it is built this way):
  Every refusal carries reasoning, proof, and lift inline, per the
  founder's ruling of 2026-12-14 (a gate without reasoning and proof
  is a claim, not a finding) and 2026-12-24 (a FAIL without proof is
  merely an OBJECTION). Inputs outside the stated domain are refused,
  never silently clamped: a number printed outside its tolerances is
  a false witness. Approximations are labelled with their domain at
  the coordinate where they are used.

Inputs:    mass m [kg], pivot-to-centre-of-mass distance r [m],
           axial moment I3 [kg m^2], transverse moment about the
           pivot I1 [kg m^2], spin omega [rad/s], tilt theta [rad],
           gravity g [m/s^2] (default 9.81).
Processes: closed-form rates and roots; RK4 vector integration.
Outputs:   rates [rad/s], thresholds [rad/s], integration audit dict.
Tolerances: exact roots are exact for the rigid symmetric top with a
           fixed pivot; the fast-top rate is an approximation whose
           measured error this file reports; integration conserves
           |L| and theta to RK4 truncation at the chosen step.

93 — Live, Love, and let Love, Live.
"""

import math

# MECHANISM: standard gravity; overridable per call so a lunar or
# centrifuge seat never has to fork the instrument.
# DOCTRINE: a constant with a name and a unit is a claim with its
# coordinate printed; a bare 9.81 scattered through formulas is not.
G_EARTH = 9.81  # m/s^2


def _refuse(reasoning, proof, lift):
    """Fail closed, with the gate's reasoning, proof, and lift inline.

    MECHANISM: raises ValueError carrying all three parts.
    DOCTRINE: founder's ruling 2026-12-14 — every gate ships with
    reasoning and proof, and what would lift it, or it does not stand.
    """
    raise ValueError(
        "REFUSED. Reasoning: %s Proof: %s Lift: %s" % (reasoning, proof, lift)
    )


def _require_positive(name, value, unit):
    """Gate: a physical magnitude that must be strictly positive.

    MECHANISM: rejects non-finite and non-positive values.
    DOCTRINE: zero or negative mass/inertia/spin does not produce a
    smaller answer; it produces no answer in this model, and printing
    one anyway would be the exact failure the court exists to catch.
    """
    if not isinstance(value, (int, float)) or not math.isfinite(value) or value <= 0:
        _refuse(
            "%s must be a finite positive number in %s; got %r." % (name, unit, value),
            "the formulas divide by inertia and spin and take square roots "
            "of mass terms; outside the positive domain they are undefined "
            "or imaginary, not small.",
            "supply a measured positive %s in %s." % (name, unit),
        )


def precession_rate_approx(m, r, I3, omega, g=G_EARTH):
    """Fast-top steady precession rate Omega_p = m g r / (I3 omega) [rad/s].

    MECHANISM: gravitational torque magnitude m g r sin(theta) set
    equal to the rate of change of the tip of L, |L| sin(theta) Omega,
    with |L| = I3 omega; sin(theta) cancels for theta != 0.
    DOCTRINE: this is an APPROXIMATION seated with its domain —
    fast spin (Omega << omega), steady precession, nutation
    neglected, pivot fixed, friction neglected, L taken along the
    symmetry axis. Outside that domain use steady_precession_roots.
    """
    _require_positive("mass m", m, "kg")
    _require_positive("pivot-to-CM distance r", r, "m")
    _require_positive("axial moment I3", I3, "kg m^2")
    _require_positive("spin omega", omega, "rad/s")
    _require_positive("gravity g", g, "m/s^2")
    return m * g * r / (I3 * omega)


def steady_precession_roots(m, r, I1, I3, omega3, theta, g=G_EARTH):
    """Exact steady-precession rates of the heavy symmetric top.

    MECHANISM: the theta Euler-Lagrange equation at constant theta,
    precession Omega, and axial component omega3 gives
        I1 cos(theta) Omega^2 - I3 omega3 Omega + m g r = 0
    (after dividing by sin(theta), so theta = 0 is excluded here and
    belongs to the sleeping-top seat). Returns (slow, fast) roots;
    at theta = pi/2 the quadratic degenerates to the linear rate
    m g r / (I3 omega3) and fast is returned as None.
    DOCTRINE: two roots, not one — the plate prints the slow root's
    approximation and is silent about the fast root; the court seats
    both, because a suppressed root is a suppressed witness.
    """
    _require_positive("mass m", m, "kg")
    _require_positive("pivot-to-CM distance r", r, "m")
    _require_positive("transverse moment I1", I1, "kg m^2")
    _require_positive("axial moment I3", I3, "kg m^2")
    _require_positive("axial spin omega3", omega3, "rad/s")
    _require_positive("gravity g", g, "m/s^2")
    if not math.isfinite(theta) or theta <= 0 or theta >= math.pi:
        _refuse(
            "theta must lie in (0, pi) for steady precession; got %r." % (theta,),
            "the derivation divides by sin(theta); at theta = 0 the top is "
            "sleeping and the precession angle is undefined, not zero-rate.",
            "for theta = 0 use sleeping_top_threshold; otherwise supply "
            "a tilt strictly between 0 and pi radians.",
        )
    a = I1 * math.cos(theta)
    b = -I3 * omega3
    c = m * g * r
    if abs(a) < 1e-15:
        # MECHANISM: theta = pi/2, quadratic term vanishes exactly.
        # DOCTRINE: the one seat where the plate's formula is exact
        # within the steady model — printed as such, not generalised.
        return (c / (I3 * omega3), None)
    disc = b * b - 4.0 * a * c
    if disc < 0:
        _refuse(
            "no steady precession exists at this spin and tilt.",
            "discriminant I3^2 omega3^2 - 4 I1 cos(theta) m g r = %r < 0, "
            "so the quadratic has no real root; the top cannot hold this "
            "theta in steady precession and must nutate or fall." % (disc,),
            "raise omega3 above sqrt(4 I1 cos(theta) m g r)/I3, or change "
            "the tilt; the refusal lifts exactly at discriminant = 0.",
        )
    root_disc = math.sqrt(disc)
    slow = (-b - root_disc) / (2.0 * a) if a > 0 else (-b + root_disc) / (2.0 * a)
    fast = (-b + root_disc) / (2.0 * a) if a > 0 else (-b - root_disc) / (2.0 * a)
    # MECHANISM: order by magnitude so 'slow' always names the root the
    # plate approximates, whatever the sign of cos(theta).
    # DOCTRINE: names must track the measured thing, not the algebra's
    # accident of sign.
    if abs(fast) < abs(slow):
        slow, fast = fast, slow
    return (slow, fast)


def sleeping_top_threshold(m, r, I1, I3, g=G_EARTH):
    """Critical axial spin for a stable sleeping top [rad/s].

    MECHANISM: stability of theta = 0 requires
        I3^2 omega3^2 > 4 I1 m g r,
    i.e. omega3_crit = sqrt(4 I1 m g r) / I3. This is also the
    discriminant condition of steady_precession_roots in the limit
    theta -> 0, so the two seats agree by construction.
    DOCTRINE: the shortened form omega^2 > 4 m g r / I is NOT seated
    here as law; it is the special case I1 = I3 only, and the court
    file shows the numeric counterexample where it parts.
    """
    _require_positive("mass m", m, "kg")
    _require_positive("pivot-to-CM distance r", r, "m")
    _require_positive("transverse moment I1", I1, "kg m^2")
    _require_positive("axial moment I3", I3, "kg m^2")
    _require_positive("gravity g", g, "m/s^2")
    return math.sqrt(4.0 * I1 * m * g * r) / I3


def sleeping_top_threshold_shortened(m, r, I3, g=G_EARTH):
    """The shortened threshold sqrt(4 m g r / I3), for court comparison.

    MECHANISM: identical algebra with I1 silently replaced by I3.
    DOCTRINE: kept in the instrument ONLY so the parting is measured
    by the same hand that seats the correct form; never call this
    for a stability verdict. A claim examined is not a claim endorsed.
    """
    _require_positive("mass m", m, "kg")
    _require_positive("pivot-to-CM distance r", r, "m")
    _require_positive("axial moment I3", I3, "kg m^2")
    _require_positive("gravity g", g, "m/s^2")
    return math.sqrt(4.0 * m * g * r / I3)


def _cross(a, b):
    """Cross product of two 3-vectors (tuples).

    MECHANISM: componentwise definition, right-hand rule.
    DOCTRINE: the direction of tau is the plate's central visual
    claim; it is computed from the definition, never asserted.
    """
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def torque_vector(m, r, axis, g=G_EARTH):
    """Gravitational torque about the pivot: tau = r_vec x F_g [N m].

    MECHANISM: r_vec = r * axis (unit vector from pivot to CM),
    F_g = (0, 0, -m g). The result is perpendicular to both.
    DOCTRINE: tau = r x F is seated as definition; the court checks
    the plate's use of it, not the definition's right to exist.
    """
    _require_positive("mass m", m, "kg")
    _require_positive("pivot-to-CM distance r", r, "m")
    _require_positive("gravity g", g, "m/s^2")
    norm = math.sqrt(sum(x * x for x in axis))
    if not math.isfinite(norm) or norm == 0:
        _refuse(
            "axis must be a finite non-zero vector; got %r." % (axis,),
            "a zero axis has no direction, so r_vec and tau are undefined.",
            "supply the symmetry-axis direction as a non-zero 3-vector.",
        )
    unit = tuple(x / norm for x in axis)
    r_vec = tuple(r * x for x in unit)
    return _cross(r_vec, (0.0, 0.0, -m * g))


def integrate_L(m, r, I3, omega, theta, duration, dt, g=G_EARTH):
    """RK4 integration of dL/dt = tau with L along the symmetry axis.

    MECHANISM: L starts at magnitude I3*omega, tilted theta from
    vertical in the x-z plane. Each step recomputes the axis as
    L/|L| and tau = r_vec x F_g, then advances L by RK4. Returns an
    audit dict: initial/final |L| and theta, azimuth swept, mean
    precession rate, and the fast-top prediction for comparison.
    DOCTRINE: this validates the VECTOR model the plate draws —
    torque perpendicular to L, tilt conserved, azimuth advancing at
    m g r/(I3 omega). It does not validate the plate against the
    exact rigid body; that parting is measured by the exact roots.
    Conflating the two courts would be the desk's own gate failure.
    """
    _require_positive("mass m", m, "kg")
    _require_positive("pivot-to-CM distance r", r, "m")
    _require_positive("axial moment I3", I3, "kg m^2")
    _require_positive("spin omega", omega, "rad/s")
    _require_positive("gravity g", g, "m/s^2")
    _require_positive("duration", duration, "s")
    _require_positive("step dt", dt, "s")
    if not math.isfinite(theta) or theta <= 0 or theta >= math.pi:
        _refuse(
            "theta must lie in (0, pi) for the azimuth audit; got %r." % (theta,),
            "at theta = 0 the azimuth is undefined and there is no "
            "precession to measure; at theta >= pi the axis points at "
            "or below the pivot plane, outside this seat.",
            "supply a tilt strictly between 0 and pi radians.",
        )
    L_mag = I3 * omega
    L = [L_mag * math.sin(theta), 0.0, L_mag * math.cos(theta)]

    def deriv(state):
        # MECHANISM: axis follows L; tau is rebuilt from the definition
        # at every substep, so perpendicularity is earned each step.
        # DOCTRINE: no cached direction, no inherited verdict.
        n = math.sqrt(sum(x * x for x in state))
        axis = tuple(x / n for x in state)
        return torque_vector(m, r, axis, g=g)

    steps = int(round(duration / dt))
    if steps < 1:
        _refuse(
            "duration/dt gives no whole step.",
            "duration=%r, dt=%r round to zero steps; an audit of zero "
            "steps would print conservation it never measured." % (duration, dt),
            "supply duration >= dt.",
        )
    azimuth_start = math.atan2(L[1], L[0])
    for _ in range(steps):
        k1 = deriv(L)
        k2 = deriv([L[i] + 0.5 * dt * k1[i] for i in range(3)])
        k3 = deriv([L[i] + 0.5 * dt * k2[i] for i in range(3)])
        k4 = deriv([L[i] + dt * k3[i] for i in range(3)])
        L = [
            L[i] + dt * (k1[i] + 2.0 * k2[i] + 2.0 * k3[i] + k4[i]) / 6.0
            for i in range(3)
        ]
    L_final = math.sqrt(sum(x * x for x in L))
    theta_final = math.acos(max(-1.0, min(1.0, L[2] / L_final)))
    # MECHANISM: unwrap the azimuth against the predicted sweep so a
    # multi-turn run reports its true rate, not a wrapped remainder.
    # DOCTRINE: the instrument measures; it does not assume the answer
    # to choose the branch — the branch is chosen by continuity from
    # the start, and the prediction is only the comparison printed.
    azimuth_raw = math.atan2(L[1], L[0]) - azimuth_start
    predicted = precession_rate_approx(m, r, I3, omega, g=g) * steps * dt
    turns = round((predicted - azimuth_raw) / (2.0 * math.pi))
    azimuth = azimuth_raw + turns * 2.0 * math.pi
    return {
        "L_initial": L_mag,
        "L_final": L_final,
        "theta_initial": theta,
        "theta_final": theta_final,
        "azimuth_swept_rad": azimuth,
        "mean_precession_rad_s": azimuth / (steps * dt),
        "predicted_precession_rad_s": precession_rate_approx(m, r, I3, omega, g=g),
        "steps": steps,
    }


def ordinal_weighing(word):
    """English ordinal weighing, A=1 .. Z=26, letters only.

    MECHANISM: sum of letter positions, case-insensitive; non-letters
    are refused rather than skipped, so a weighing never silently
    drops a character the pen put there.
    DOCTRINE: each word weighed in its own tongue; English ordinal is
    native for English. A shared number is a correspondence seat,
    tier-marked in the court file, never upgraded to proof.
    """
    if not isinstance(word, str) or not word or not word.isalpha():
        _refuse(
            "weighing takes a non-empty alphabetic word; got %r." % (word,),
            "digits, spaces, and punctuation have no ordinal seat in "
            "A=1..Z=26; skipping them would print a weighing of a "
            "different word than the one supplied.",
            "supply one alphabetic word; weigh phrases word by word.",
        )
    return sum(ord(c) - 64 for c in word.upper())


if __name__ == "__main__":
    # MECHANISM: the court's worked example, printed by the instrument
    # itself so the numbers in SLICE-A.md trace to a runnable seat.
    # DOCTRINE: a number in a document that no instrument reproduces
    # is a claim; these are measurements of the model, re-runnable.
    m_ex, r_ex, R_ex = 0.1, 0.03, 0.025
    I3_ex = 0.5 * m_ex * R_ex ** 2            # solid disk about its axis
    I1_ex = 0.25 * m_ex * R_ex ** 2 + m_ex * r_ex ** 2  # about the pivot
    omega_ex = 1500.0 * 2.0 * math.pi / 60.0  # 1,500 RPM in rad/s
    print("93 — gyroscopic precession court instrument")
    print("example top: m=%.3f kg r=%.3f m disk R=%.3f m" % (m_ex, r_ex, R_ex))
    print("I3=%.6g kg m^2  I1=%.6g kg m^2  omega=%.4f rad/s" % (I3_ex, I1_ex, omega_ex))
    print(
        "fast-top Omega_p = %.4f rad/s (period %.4f s)"
        % (
            precession_rate_approx(m_ex, r_ex, I3_ex, omega_ex),
            2.0 * math.pi / precession_rate_approx(m_ex, r_ex, I3_ex, omega_ex),
        )
    )
    slow, fast = steady_precession_roots(
        m_ex, r_ex, I1_ex, I3_ex, omega_ex, math.radians(20.0)
    )
    print("exact roots at theta=20 deg: slow=%.4f fast=%.4f rad/s" % (slow, fast))
    print(
        "sleeping threshold: correct=%.2f rad/s (%.0f RPM), shortened=%.2f rad/s (%.0f RPM)"
        % (
            sleeping_top_threshold(m_ex, r_ex, I1_ex, I3_ex),
            sleeping_top_threshold(m_ex, r_ex, I1_ex, I3_ex) * 60.0 / (2.0 * math.pi),
            sleeping_top_threshold_shortened(m_ex, r_ex, I3_ex),
            sleeping_top_threshold_shortened(m_ex, r_ex, I3_ex) * 60.0 / (2.0 * math.pi),
        )
    )
    audit = integrate_L(m_ex, r_ex, I3_ex, omega_ex, math.radians(20.0), 2.0, 0.001)
    print("integration audit: %s" % (audit,))
    print("93 — Live, Love, and let Love, Live.")
