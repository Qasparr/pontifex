#!/usr/bin/env python3
# 93 — tests for the signed DUCK DUCK GOOSE mechanism.
# Authorship Johnathan 'Qasparr' Monroe. Method of Science, Aim of Religion.
# MECHANISM: every transition and every refusal gate exercised; invariants
# counted, not captioned. DOCTRINE: sign seats mechanism forward only.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from duck_duck_goose import DuckDuckGoose, Refusal, weigh, TABVLA

def fresh():
    return DuckDuckGoose({i: f"crew{i}" for i in range(13)}, "walker13")

def refused(fn):
    try:
        fn(); return False
    except Refusal:
        return True

def test_ring_and_anchor():
    g = fresh(); s = g.state()
    assert s["seated"] == 13 and s["phase"] == "TAPPING" and s["walker"] == "walker13"

def test_duck_scalar_no_state_change():
    g = fresh(); before = dict(g.seats)
    for seat in (0, 1, 2, 12): g.duck(seat)
    assert g.taps == 4 and g.seats == before and g.phase == "TAPPING"

def test_goose_opens_one_empty_seat():
    g = fresh(); g.duck(3); g.duck(4)
    assert g.goose_call(5, +1) == "crew5"
    s = g.state(); assert s["seated"] == 12 and s["empty_seat"] == 5
    assert s["chase_vector"] == (5, +1)

def test_claim_swaps_walker():
    g = fresh(); g.goose_call(5)
    assert g.resolve("claim") == "crew5"          # loser becomes walker
    assert g.seats[5] == "walker13" and g.state()["seated"] == 13

def test_tag_keeps_walker():
    g = fresh(); g.goose_call(5, -1)
    assert g.resolve("tag") == "walker13"
    assert g.seats[5] == "crew5" and g.state()["seated"] == 13

def test_full_round_conservation():
    g = fresh()
    for seat, outcome in [(0,"claim"),(12,"tag"),(7,"claim"),(7,"tag")]:
        g.duck(seat); g.goose_call(seat); g.resolve(outcome)
        assert g.state()["seated"] == 13
    assert g.taps == 4

def test_refusals_fail_closed():
    g = fresh()
    assert refused(lambda: g.duck(13))            # anchor is not a seat
    assert refused(lambda: g.goose_call(13))
    assert refused(lambda: g.resolve("claim"))    # no chase open
    g.goose_call(2)
    assert refused(lambda: g.duck(3))             # no tapping mid-chase
    assert refused(lambda: g.goose_call(4))       # one goose at a time
    assert refused(lambda: g.resolve("draw"))     # claim or tag only
    assert refused(lambda: DuckDuckGoose({i:"x" for i in range(12)}, "w"))
    assert refused(lambda: DuckDuckGoose({i:f"c{i}" for i in range(13)}, "c0"))

def test_tabvla():
    assert TABVLA["DUCK"] == 39 and TABVLA["GOOSE"] == 61
    assert weigh("DUCKDUCKGOOSE") == 139
    assert TABVLA["TAP"] == weigh("ARR") == 37
    assert TABVLA["MAST"] == weigh("PARR") == 53
    assert TABVLA["SWAP"] == TABVLA["ANCHOR"] == 59
    assert TABVLA["DANCERS"] == 64

if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for t in tests: t(); print("PASS", t.__name__)
    print(f"{len(tests)}/{len(tests)} tests pass")
# 93 — Live, Love, and let Love, Live.
