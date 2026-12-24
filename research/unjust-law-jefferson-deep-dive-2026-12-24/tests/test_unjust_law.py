# 93 — tests, fail-closed, proof or objection.
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from unjust_law import weigh, classify
def test_weighings():
    assert weigh("LAW") == 36 and weigh("NATURE") == 79
    assert weigh("DISOBEY") == 79 and weigh("UNJUST") == 105
    assert weigh("CONSCIENCE") == weigh("CONSENT") == 90
    assert weigh("RESISTANCE") == 113 and weigh("NATVRA") == 76
def test_class_two():
    assert classify(commands_injustice=True)["verdict"] == "MUST_NOT_OBEY"
def test_class_one():
    assert classify(unjust_by="form")["verdict"] == "NOT_BINDING_IN_CONSCIENCE"
    assert "SCANDAL" in classify(unjust_by="end", scandal_risk=True)["verdict"]
def test_fail_closed():
    r = classify(); assert r["verdict"] == "REFUSED" and r["lift"]
    r = classify(unjust_by="vibes"); assert r["verdict"] == "REFUSED" and r["proof"]
# 93 — Live, Love, and let Love, Live.
