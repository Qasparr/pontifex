#!/usr/bin/env python3
# 93 — Advoke/Evoke Banks tests. Authorship: Johnathan 'Qasparr' Monroe -ARR.
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from banks import BANKS, VERBS, LADDER, FRAME, ordinal, audit

def test_all_seats_recompute():
    assert audit() == []
    assert sum(len(v) for v in BANKS.values()) == 84
    assert sorted(BANKS) == [58, 62, 67, 76, 77, 85, 91]
    assert all(len(v) == 12 for v in BANKS.values())

def test_pairs_equal():
    assert ordinal("ADVOKE") == ordinal("EVOKE") == 58
    assert ordinal("INVOKE") == ordinal("REVOKE") == 76
    assert VERBS == {"ADVOKE":58,"INVOKE":76,"REVOKE":76,
                     "DEVOKE":62,"EVOKE":58,"CONVOKE":85}

def test_visuala_seal():
    assert ordinal("VISUALA") == ordinal("CONVOKE") == 85
    assert ordinal("VISVALA") == 86  # inscriptional +1, pen seat

def test_ladder_step_nine_root_four():
    assert [b-a for a, b in zip(LADDER, LADDER[1:])] == [9, 9, 9]
    assert [sum(map(int, str(n))) % 9 or 9 for n in LADDER] == [4, 4, 4, 4]
    assert FRAME == [62, 77, 91]

def test_reasoning_inline_every_seat():
    for seats in BANKS.values():
        for word, reasoning in seats:
            assert len(reasoning) > 12, word

def test_davinci_devoke():
    assert ordinal("DAVINCI") == ordinal("DEVOKE") == 62
    assert ordinal("TABVLA") == 58 and ordinal("TABULA") == 57

if __name__ == "__main__":
    for name, fn in sorted(dict(globals()).items()):
        if name.startswith("test_"):
            fn(); print("PASS", name)
    print("6/6")
# 93 — Live, Love, and let Love, Live.
