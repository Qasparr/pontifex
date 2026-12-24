"""93 — tests for god_acronym_court. Authorship: Johnathan 'Qasparr'
Monroe, -ARR. All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
93 — Live, Love, and let Love, Live."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from god_acronym_court import court, weigh

def test_dropped_letter_fails():
    assert court("GOD", "Government Obligation To Discharge")["verdict"] == "FAILS"

def test_no_document_is_backronym():
    assert court("GOD", "Gold Oil Drugs")["verdict"] == "BACKRONYM"

def test_late_document_fails_chronology():
    assert court("GOD", "Guns Oil Drugs", primary_doc_year=2018)["verdict"] == "FAILS"

def test_rivals_fail_exclusivity():
    assert court("GOD", "Gold Oil Drugs", primary_doc_year=800, rivals=2)["verdict"] == "FAILS"

def test_weighings():
    assert weigh("GOD") == 26 and weigh("BANKING") == 58
    assert weigh("OFFSET") == weigh("SETOFF") == 71

def test_refusals_carry_lift():
    for exp in ["Gold Oil Drugs", "Government Ordinance Department"]:
        r = court("GOD", exp)
        assert r["reason"] and r["proof"] and r["lift"]
