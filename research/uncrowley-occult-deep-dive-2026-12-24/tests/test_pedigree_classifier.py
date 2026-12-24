"""93 — fail-closed tests for pedigree_classifier.
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
93 — Live, Love, and let Love, Live."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pedigree_classifier import (PEDIGREE_TAGS, classify,
                                 classify_many, weigh)

def test_pedigree_only_is_not_proven():
    r = classify("of the occult by name",
                 pedigree=["surname", "association", "label"])
    assert r["verdict"] == "NOT-PROVEN"
    assert r["pedigree_toward_proof"] == 0

def test_max_pedigree_still_cannot_cross():
    # Every pedigree tag at once, zero work: the cap holds.
    r = classify("deepest lineage", pedigree=sorted(PEDIGREE_TAGS))
    assert r["verdict"] == "NOT-PROVEN"
    assert r["pedigree_score"] == len(PEDIGREE_TAGS)
    assert r["work_score"] == 0

def test_empty_and_absent_fail_closed():
    for bad in [None, "", "   ", 42]:
        assert classify(bad)["verdict"] == "NOT-SEATED"
    assert classify("a claim")["verdict"] == "NOT-PROVEN"

def test_unknown_tag_fails_closed_not_ignored():
    r = classify("x", pedigree=["surname", "vibes"],
                 work=["dated_primary_source"], test="passed",
                 falsifier="a contradicting source")
    assert r["verdict"] == "NOT-SEATED"
    r = classify("x", work=["aura"], test="passed", falsifier="y")
    assert r["verdict"] == "NOT-SEATED"

def test_malformed_evidence_fails_closed():
    assert classify("x", pedigree=42)["verdict"] == "NOT-SEATED"
    assert classify("x", work=["dated_primary_source"],
                    test="probably")["verdict"] == "NOT-SEATED"

def test_work_without_falsifier_is_claim_not_finding():
    r = classify("x", work=["examined_artifact"], test="passed")
    assert r["verdict"] == "CLAIM"

def test_work_untested_is_claim():
    for t in [None, "not_run"]:
        r = classify("x", work=["reproducible_method"], test=t,
                     falsifier="the method fails to reproduce")
        assert r["verdict"] == "CLAIM"

def test_failed_test_fails_despite_pedigree():
    r = classify("x", pedigree=sorted(PEDIGREE_TAGS),
                 work=["falsifiable_prediction_tested"],
                 test="failed", falsifier="the prediction misses")
    assert r["verdict"] == "FAILS"

def test_work_tested_holds_pedigree_irrelevant():
    kw = dict(work=["dated_primary_source"], test="passed",
              falsifier="an earlier dated source against it")
    bare = classify("x", **kw)
    laden = classify("x", pedigree=sorted(PEDIGREE_TAGS), **kw)
    assert bare["verdict"] == laden["verdict"] == "HOLDS"

def test_every_refusal_carries_reason_proof_lift():
    rows = [classify(None), classify("x", pedigree=["surname"]),
            classify("x", work=["examined_artifact"]),
            classify("x", work=["examined_artifact"], test="failed",
                     falsifier="y"),
            classify("x", pedigree=["nope"])]
    for r in rows:
        assert r["verdict"] != "HOLDS"
        assert r["reason"] and r["proof"] and r["lift"]

def test_board_never_drops_a_row():
    results, tally = classify_many([
        {"claim": "a", "pedigree": ["surname"]},
        "garbage row",
        {"claim": "b", "work": ["independent_corroboration"],
         "test": "passed", "falsifier": "corroboration withdrawn"},
    ])
    assert len(results) == 3
    assert tally == {"NOT-PROVEN": 1, "NOT-SEATED": 1, "HOLDS": 1}

def test_weighings_english_ordinal():
    assert weigh("UNCROWLEY") == 136
    assert weigh("OCCULT") == 74
    # One apart, correspondence tier only — a seam, not a proof.
    assert weigh("PEDIGREE") == 69 and weigh("PROOF") == 70
    assert weigh("WORK") == 67 and weigh("TEST") == 64
