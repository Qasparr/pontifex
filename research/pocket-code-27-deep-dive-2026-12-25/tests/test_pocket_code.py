import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from pocket_code import audit_table, ambiguity_census, selection_delta, ordinal, GateRefusal, ASCII_PUNCT

def cell(i, sign, meaning=None, tier="CONSTRUCTED"):
    return {"sign": sign, "meaning": meaning or f"seat-{i}",
            "reasoning": "argued inline", "tier": tier,
            "falsifier": "a prior table seats it otherwise"}

SIGNS = list(ASCII_PUNCT[:27])
full = [cell(i + 1, s) for i, s in enumerate(SIGNS)]
assert audit_table(full)["complete"]
# short table refused with lift
try:
    audit_table(full[:26]); assert False
except GateRefusal as e:
    assert e.lift
# duplicate sign refused
dup = full[:26] + [cell(27, SIGNS[0])]
try:
    audit_table(dup); assert False
except GateRefusal:
    pass
# missing reasoning refused, coordinates printed
bad = [dict(c) for c in full]; bad[11]["reasoning"] = ""
try:
    audit_table(bad); assert False
except GateRefusal as e:
    assert "12" in e.proof
# EMPTY cells seat honestly
with_empty = full[:24] + [cell(i + 25, SIGNS[i + 24], "EMPTY", "EMPTY") for i in range(3)]
assert audit_table(with_empty)["empty"] == 3
# ambiguity: shared meaning breaks unique decode
amb = [dict(c) for c in full]; amb[1]["meaning"] = amb[0]["meaning"]
census = ambiguity_census(amb)
assert not census["unique_decode"] and census["collisions"]
assert ambiguity_census(full)["unique_decode"]
# selection delta: 27 of 32 leaves five excluded
delta = selection_delta(SIGNS)
assert len(delta["excluded"]) == 5 and not delta["foreign"]
assert selection_delta(list(ASCII_PUNCT))["excluded"] == []
# tabvla anchors
assert ordinal("CODE") == 27
assert ordinal("POCKET") == ordinal("RIDDLER") == 70
assert ordinal("KEYBOARD") == ordinal("TOWER") == 81
assert ordinal("DAUGHTER") == ordinal("ALEXANDER") == 84
assert ordinal("AIN SOPH") == 82 and ordinal("EIN SOF") == 68
print("12/12 pocket_code tests pass")
