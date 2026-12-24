#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
PACIFIER CLASSIFIER — tests
XXIV day of December, Dies Iovis, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — SPDX: LicenseRef-EE-ARR-FR-1.2
MECHANISM: PONTIFEX over every number (weighings recomputed) and
TRVVTH over every verdict (proof-or-objection enforced).
93 — Live, Love, and let Love, Live.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from pacifier_classifier import weigh, classify, court, REEL_COURT

def test_weighings_exact():
    # Slice B TABVLA, recomputed in its own bank (English ordinal)
    expected = {"PACIFIER": 67, "PACIFY": 60, "LEONIDA": 60,
        "DISTRACTION": 132, "SUBSTITUTE": 156, "REPLACEMENT": 112,
        "CONTROL": 97, "SIMULACRA": 97, "ELITE": 51, "ELITES": 70,
        "GTA": 28, "SIX": 52, "ROCKSTAR": 105, "GAMES": 45, "ANGER": 45,
        "TIMING": 72, "WORLD": 72, "SCHEDULE": 77, "CRISIS": 77,
        "DOPAMINE": 77, "AXONEME": 77, "ANGRY": 65, "RELEASE": 65,
        "REWARD": 69, "ATTENTION": 118, "LOOK UP": 90, "QASPARR": 90,
        "CONSENT": 90, "SKINNER": 90, "JUVENAL": 85, "ORWELL": 85,
        "HUXLEY": 95, "SOMA": 48, "DEBORD": 48, "FLOW": 56, "WILL": 56,
        "DELAY": 47, "BABALON": 47, "STRATEGIC": 102,
        "BAUDRILLARD": 102, "ENTERTAINMENT": 158, "HIDDEN HISTORY": 158,
        "CONSPIRACY": 123, "ERIC EXPLAINS": 135, "TRVVTH": 110,
        "GRAND THEFT AUTO": 160, "BUSINESS MODEL": 157,
        "BREAD AND CIRCUSES": 146, "PANEM ET CIRCENSES": 169}
    for word, value in expected.items():
        assert weigh(word) == value, (word, weigh(word), value)

def test_fail_without_proof_is_objection():
    c = classify({"seat": "agency", "verdict": "FAILS", "proof": "", "lift": "x"})
    assert c["verdict"] == "OBJECTION" and c["downgraded"]

def test_holds_without_proof_is_objection():
    c = classify({"seat": "mechanism", "verdict": "HOLDS", "proof": " ", "lift": ""})
    assert c["verdict"] == "OBJECTION"

def test_not_seated_needs_lift():
    c = classify({"seat": "intent", "verdict": "NOT-SEATED", "proof": "p", "lift": ""})
    assert c["verdict"] == "OBJECTION"

def test_reel_court_tally():
    seated, tally = court(REEL_COURT)
    assert len(seated) == 9
    assert all(c["downgraded"] is None for c in seated)
    assert tally["mechanism"] == {"HOLDS": 1, "FAILS": 1, "NOT-SEATED": 1}
    assert tally["agency"] == {"FAILS": 3}
    assert tally["intent"] == {"NOT-SEATED": 2, "HOLDS": 1}

def test_seats_independent():
    # mechanism HOLDS must not lift intent
    _, tally = court([{"seat": "mechanism", "verdict": "HOLDS", "proof": "p", "lift": ""},
                      {"seat": "intent", "verdict": "NOT-SEATED", "proof": "p", "lift": "doc"}])
    assert tally["intent"] == {"NOT-SEATED": 1}
# 93 — Live, Love, and let Love, Live.
