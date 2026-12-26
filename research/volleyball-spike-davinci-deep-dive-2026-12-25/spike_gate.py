#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
SPIKE GATE — fail-closed weights, measures, verdict discipline
XXV day of December, Dies Veneris, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2
MECHANISM: hang time t=2*sqrt(2h/g); FIVB bounds ball/net/court;
verdict discipline — FAIL needs proof+lift else OBJECTION,
NOT-SEATED needs lift, literal flight/hover refused.
DOCTRINE: she does not fly; she falls beautifully, measures prove it.
93 — Live, Love, and let Love, Live.
"""
import math
G = 9.81
BALL_G = (260, 280); BALL_CM = (65, 67); NET_W, NET_M = 2.24, 2.43
COURT = (18, 9); ATTACK_LINE = 3

def hang_time(h):
    if h < 0: raise ValueError("height negative: reasoning physics, proof h>=0, lift measure again")
    return 2 * math.sqrt(2 * h / G)

def height_from_time(t):
    if t < 0: raise ValueError("time negative")
    return G * t * t / 8

def apex_dwell(h, band=0.10):
    """Seconds within top `band` metres of jump height h."""
    if h <= band: return hang_time(h)
    return 2 * (math.sqrt(2*h/G) - math.sqrt(2*(h-band)/G)) if False else \
           2 * math.sqrt(2*band/G)  # time to fall band from apex, doubled symmetric crown approx exact: rise through band + fall
    # exact: t within band = 2*sqrt(2*band/g) independent of h (parabola crown)

def ball_legal(mass_g, circ_cm):
    return BALL_G[0] <= mass_g <= BALL_G[1] and BALL_CM[0] <= circ_cm <= BALL_CM[1]

def verdict(claim, seat, proof=None, lift=None):
    seat = seat.upper()
    if seat == "FAILS" and not (proof and lift):
        return "OBJECTION"  # fail without proof is objection, house law 2026-12-24
    if seat == "NOT-SEATED" and not lift:
        raise ValueError("NOT-SEATED requires lift named")
    if claim.strip().lower() in ("she literally flies", "she hovers") and seat == "HOLDS":
        raise ValueError("literal flight/hover refused: acceleration -g throughout; lift calibrated level-flight footage")
    return seat

def ordinal(w): return sum(ord(c)-64 for c in w.upper() if c.isalpha())
# 93 — Live, Love, and let Love, Live.
