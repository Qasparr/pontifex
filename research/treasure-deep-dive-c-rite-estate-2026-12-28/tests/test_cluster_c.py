#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
CLUSTER C TESTS — every fail proofed at its coordinate
XXVIII day of December, Dies Lunae, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2
MECHANISM: pins Tabvla, state machine, ACL/interlock, shadow-diff,
scheduler, feeder gloss gate, and queue arithmetic.
DOCTRINE: fails provide their proof or they are objections.
93 — Live, Love, and let Love, Live.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from cluster_c import (AMN_EXPANSION, Box5, Calling, COUNTS, Feeder,
                       harmonic_sums, lever_interlock, logistic_divergence,
                       magic_angle_deg, ordinal, polygons, ring_access,
                       schedule, shadow_diff, stewardship_check, TABVLA)

def test_tabvla_exact():
    assert TABVLA == {"KAOS": 46, "KERBERO": 74, "KERBEROS": 93,
                      "KRONOS": 92, "NOX": 53, "PAX": 41, "AMN": 28,
                      "INVOKE": 76, "PROVOKE": 102, "ENVOKE": 72,
                      "REVOKE": 76, "CHAOS": 46, "PHANTOM": 87, "HELM": 38,
                      "ESTATE": 70, "HOME": 41, "CHEST": 55, "HARMONIC": 81}
    assert ordinal("KAOS") == ordinal("CHAOS")          # K/C seam
    assert ordinal("INVOKE") == ordinal("REVOKE")       # call / call-back
    assert AMN_EXPANSION is None                        # founder pen

def test_calling_happy_path_and_kerberos():
    c = Calling("bind-1", "exact form")
    assert not c.advance("PROVOKE", "bind-1", shadow="x")   # out of order
    assert not c.advance("INVOKE", "false", presence=True)  # Kerberos
    assert not c.advance("INVOKE", "bind-1")                # no presence
    assert c.advance("INVOKE", "bind-1", presence=True)
    assert not c.advance("PROVOKE", "bind-1", shadow="s", harm=True)
    assert c.advance("PROVOKE", "bind-1", shadow="the shadow")
    assert not c.advance("ENVOKE", "bind-1", embodied="near form")
    assert c.advance("ENVOKE", "bind-1", embodied="exact form")
    assert len(c.refusals) == 5 and len(c.record) == 3

def test_revoke_releases_not_destroys():
    c = Calling("b", "x")
    c.advance("INVOKE", "b", presence=True)
    assert not c.revoke("false") and c.revoke("b")
    assert c.record and c.record[-1][0] == "REVOKE"     # record stands
    assert not c.advance("PROVOKE", "b", shadow="s")    # revoked seat

def test_box5_acl_and_interlock():
    box = Box5("ERIK", b"house-key")
    cap = box.capability("ERIK")
    assert box.admit("ERIK", cap, True, False)
    assert box.admit("ERIK", cap, False, True)
    assert not box.admit("ERIK", cap, True, True)       # both = held
    assert not box.admit("ERIK", cap, False, False)     # neither = held
    assert not box.admit("ERIK", None, True, False)     # bare name fails
    assert not box.admit("PHANTOM", box.capability("PHANTOM"), True, False)
    assert lever_interlock(True, True)["held"]
    assert len(box.audit) == 6

def test_helm_shadow_diff():
    d = shadow_diff(["Manor", "Harbor", "Chapel"], ["Manor", "Chapel", "Wing"])
    assert d["shadow_unrecorded"] == ["Harbor"]
    assert d["ghost_recorded_not_held"] == ["Wing"] and not d["clean"]
    assert shadow_diff(["A", "B"], ["B", "A"])["clean"]
    assert shadow_diff(["A", "A"], ["A"])["duplicates"] == ["A"]
    assert stewardship_check(["HOLD", "TEND", "RECORD", "TRANSMIT"])
    assert not stewardship_check(["HOLD", "TRANSMIT", "RECORD"])
    assert ring_access(["Collective", "Manor", "House"], "House")
    assert not ring_access(["Collective", "House"], "House")

def test_home_scheduler():
    s = schedule()
    assert s["total_bars"] == 86 and abs(s["duration_s"] - 143.333) < 0.001
    bars = {b["bar"]: b for b in s["bars"]}
    assert bars[5]["chord"] == "Am" and bars[12]["chord"] == "E"
    assert bars[21]["tongue"] == "Swahili" and bars[41]["tongue"] == "Punjabi"
    assert bars[61]["tongue"] == "French" and bars[73]["tongue"] == "French"
    assert bars[1]["chord"] is None and bars[86]["chord"] is None  # NOT-SEATED
    assert s["tracks_staffed"] == ["VOX", "PIANO", "BASS", "HATS"]
    assert s["stem_names"] is None and s["stem_count_attested"] == 19

def test_feeder_gloss_gate():
    f = Feeder()
    assert not f.advance(1, "DIVED")                    # no gloss, no dive
    assert f.gloss(1, "founder gloss") and f.advance(1, "DIVED")
    assert f.advance(1, "ANNOUNCED") and not f.advance(1, "DIVED")
    assert COUNTS["reported"] - COUNTS["listed"] == COUNTS["invisible"] == 37
    assert 3 in f.stale() and 1 not in f.stale()        # Mar save stale

def test_queue_arithmetic():
    assert abs(magic_angle_deg() - 54.7356) < 0.001
    p = polygons()
    assert len(p) == 14 and p[3]["interior_deg"] == 60
    assert p[16]["interior_deg"] == 157.5 and p[16]["diagonals"] == 104
    h = harmonic_sums()
    assert h["9999_root"] == h["369_root"] == h["108_digit_sum"] == 9
    assert 99 * 101 == 9999
    assert logistic_divergence() > 0.1                  # deterministic chaos

if __name__ == "__main__":
    for name, fn in sorted(globals().items()):
        if name.startswith("test_"):
            fn(); print("PASS", name)
# 93 — Live, Love, and let Love, Live.
