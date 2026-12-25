#!/usr/bin/env python3
# 93 — REBIS state gate tests. Authorship: Johnathan 'Qasparr' Monroe, -ARR.
# Jung credited — Psychological Types 1921 — Personality lettering system
# used with attestation, not theft. REBIS SINVSYSV builds upon Jung + SINVSYSV.
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from rebis_state_gate import GateRefusal, STATE, ordinal, seat_claim, verdict

passed = 0
def check(name, cond):
    global passed
    assert cond, name
    passed += 1
    print("ok", name)

def refuses(claim):
    try:
        seat_claim(claim); return False
    except GateRefusal as e:
        return bool(e.reasoning and e.proof and e.lift)

base = dict(name="x", seat="engine", standing="BUILT",
            evidence="tests", tier="ATTESTED")
check("built seats", seat_claim(base)["seated"])
check("missing evidence refuses", refuses({**base, "evidence": ""}))
check("unknown seat refuses", refuses({**base, "seat": "soul"}))
check("unknown standing refuses", refuses({**base, "standing": "DONE"}))
check("unknown tier refuses", refuses({**base, "tier": "CANON"}))
check("not-seated without lift refuses",
      refuses({**base, "standing": "NOT-SEATED"}))
check("not-seated with lift seats",
      seat_claim({**base, "standing": "NOT-SEATED", "lift": "pen"})["seated"])
check("wired claim on described refuses",
      refuses({**base, "standing": "DESCRIBED", "lift": "code",
               "wired_into_rebis": True}))
check("built not wired is honest",
      seat_claim({**base, "wired_into_rebis": False})["seated"])
check("fail without proof is objection", verdict("FAILS") == "OBJECTION")
check("fail with proof stands", verdict("FAILS", "grep zero hits") == "FAILS")
check("state of record all seats",
      all(seat_claim(r)["seated"] for r in STATE) and len(STATE) == 8)
check("weighings", (ordinal("REBIS"), ordinal("SINVSYSV"),
      ordinal("VESTIGATOR"), ordinal("JANVS")) == (53, 149, 136, 66))
print(f"{passed}/13 tests pass")
