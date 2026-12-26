#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
OPENING GATE TESTS — YANG CHENGFU OPENS THE FORM
XXV day of December, Dies Veneris, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
MECHANISM: asserts every court seat, age convention, stance scale,
and fail-closed refusal of opening_gate.py.
DOCTRINE: a gate without proof prints OBJECTION, never FAIL.
93 — Live, Love, and let Love, Live.
"""
import os, sys
from datetime import date
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from opening_gate import completed_age, stance, court

def test_all():
    assert completed_age(date(1883, 7, 11), date(1936, 3, 3))["completed_years"] == 52
    assert completed_age(date(1883, 7, 11), date(1936, 3, 3))["nominal_age"] == 53
    assert completed_age(date(1883, 7, 7), date(1936, 3, 3))["completed_years"] == 52
    assert stance(10, "high") == 5.0
    assert stance(10, "middle") == 10.0
    assert stance(10, "low") == 15.0
    for bad in (lambda: stance(10, "floating"), lambda: stance(-1, "low"),
                lambda: completed_age(date(1936, 1, 1), date(1883, 1, 1))):
        try:
            bad(); raise AssertionError("gate failed open")
        except ValueError:
            pass
    assert court("family secret until Chengfu")["verdict"] == "PARTED"
    assert court("park form is Chengfu long form")["verdict"] == "PARTED"
    assert court("died aged 53 completed years")["verdict"] == "PARTED"
    assert court("opening preserves")["verdict"] == "NOT-SEATED"
    assert court("opening preserves", criteria=["public reach"])["verdict"] == "COURTABLE"
    assert court("use intention not force")["verdict"] == "HOLDS"
    assert court("unproven")["verdict"] == "OBJECTION"
    for claim in ("family secret until Chengfu", "opening preserves", "unproven"):
        r = court(claim); assert r["proof"] and r["lift"]
    print("17/17")

if __name__ == "__main__":
    test_all()
# 93 — Live, Love, and let Love, Live.
