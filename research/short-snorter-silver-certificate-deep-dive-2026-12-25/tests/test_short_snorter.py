#!/usr/bin/env python3
# 93 — SHORT SNORTER instrument tests. Authorship Johnathan 'Qasparr'
# Monroe, ARR/WP. EE-ARR-FR 1.2. Method of Science, Aim of Religion.
# MECHANISM: every gate tested at its literal seat, refusals included.
import os, sys
from datetime import date
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from short_snorter import (HC_BLOCK, WILKINS_DEATH, ordinal,
                           signature_window, court_signature, silver_backed)

def test_window_days():
    s, e, d = signature_window(HC_BLOCK[0], WILKINS_DEATH)
    assert (s, e) == (date(1943, 3, 29), date(1943, 11, 2)) and d == 218
def test_window_from_block_end():
    _, _, d = signature_window(HC_BLOCK[1], WILKINS_DEATH); assert d == 193
def test_empty_window_fails():
    try:
        signature_window(date(1944, 1, 1), WILKINS_DEATH); assert False
    except ValueError as ex: assert "FAILS" in str(ex)
def test_reunion_claim_fails():
    v, _ = court_signature(date(1946, 6, 1), HC_BLOCK[0], WILKINS_DEATH)
    assert v == "FAILS"
def test_predated_claim_fails():
    v, _ = court_signature(date(1942, 1, 1), HC_BLOCK[0], WILKINS_DEATH)
    assert v == "FAILS"
def test_inside_is_plausible_not_authentic():
    v, why = court_signature(date(1943, 8, 1), HC_BLOCK[0], WILKINS_DEATH)
    assert v == "PLAUSIBLE" and "exemplars" in why
def test_death_day_inside():
    v, _ = court_signature(WILKINS_DEATH, HC_BLOCK[0], WILKINS_DEATH)
    assert v == "PLAUSIBLE"
def test_silver_backed_ends_1968():
    assert silver_backed(date(1968, 6, 24)) and not silver_backed(date(1968, 6, 25))
def test_weighings():
    assert ordinal("SIGNATURE") == 114 == ordinal("HISTORY")
    assert ordinal("RAYMOND") == 90 and ordinal("WILKINS") == 97
    assert ordinal("SHORT SNORTER") == 189 and ordinal("SILVER") == 85
    assert ordinal("BEARER") == 49 and ordinal("DOLLAR") == 62
def test_qasparr_seated_form():
    assert len("QASPARR") == 7 and "QASPARR".count("R") == 2

if __name__ == "__main__":
    fns = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for fn in fns: fn(); print("ok", fn.__name__)
    print(f"{len(fns)}/{len(fns)} passed")
# 93 — Live, Love, and let Love, Live.
