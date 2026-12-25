import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from two_dollar_gate import court
r = court("81359624")
assert r["digit_sum"] == 38 and r["digital_root"] == 2
assert r["all_distinct"] is True and r["palindrome"] is False
assert r["repeater"] is False and r["prime"] is False and r["square"] is False
assert r["house_targets"][93] == 62 and r["house_targets"][64] == 8
assert court("123")["verdict"] == "REFUSED"
assert court("abcdefgh")["verdict"] == "REFUSED"
assert r["value_claim"]["verdict"] == "OBJECTION"
print("10/10")
