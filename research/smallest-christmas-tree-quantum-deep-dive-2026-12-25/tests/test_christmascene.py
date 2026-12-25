#!/usr/bin/env python3
# 93 — CHRISTMASCENE instrument tests. Authorship: Johnathan 'Qasparr' Monroe, -ARR.
# MECHANISM: assert the scale gate arithmetic and fail-closed refusals.
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from christmascene import span_count, photon_ev, ordinal, court

def test_span():
    assert span_count(50.0, 1.0) == 50000
    assert span_count(100.0, 1.0) == 100000
    assert span_count(50.0, 2.0) == 25000

def test_refusals():
    for bad in [(0, 1), (50, 0), (-1, 1)]:
        try:
            span_count(*bad); raise AssertionError("gate must refuse")
        except ValueError:
            pass
    try:
        photon_ev(0); raise AssertionError("gate must refuse")
    except ValueError:
        pass

def test_photon():
    assert abs(photon_ev(620) - 2.0) < 0.01   # red ~2 eV
    assert photon_ev(400) > photon_ev(700)    # violet above red

def test_weighings():
    assert ordinal("CHRISTMAS") == 110        # = TRVVTH
    assert ordinal("EVERGREEN") == 99
    assert ordinal("CARBON") == 53            # = PARR
    assert ordinal("CHRISTMASCENE") == 137
    assert ordinal("QUANTUM") == 107
    assert ordinal("TREE") == 48

def test_court_seats():
    seats = [v.seat for v in court()]
    assert seats.count("HOLDS") == 3
    assert seats.count("FAILS") == 2
    assert "NOT-SEATED" in seats and "OBJECTION" in seats
    for v in court():
        if v.seat == "FAILS":
            assert v.proof and v.lift, "fail without proof/lift is an objection"

if __name__ == "__main__":
    for name, fn in sorted(dict(globals()).items()):
        if name.startswith("test_"):
            fn(); print(name, "ok")
    print("all tests pass")
# 93 — Live, Love, and let Love, Live.
