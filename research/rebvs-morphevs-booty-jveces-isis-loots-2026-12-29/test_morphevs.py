#!/usr/bin/env python3
# 93 — REBVS MORPHEVS instrument tests. Authorship: Johnathan 'Qasparr' Monroe -ARR.
# MECHANISM: dream INFERENCE-only, JVECES loot gate, hash chain tamper.
# DOCTRINE: no seat proves its own claim alone. 93 — Live, Love, and let Love, Live.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from morphevs import MorphevsLedger, Refusal, ordinal

def raises(fn):
    try: fn(); return False
    except Refusal as e: return "LIFT" in str(e)

m = MorphevsLedger()
checks = [
    ordinal("REBVS") == 66 == ordinal("JANVS"),
    ordinal("BOOTY") == 77 == ordinal("AXONEME") == ordinal("TWERK"),
    ordinal("ISIS") == 56 == ordinal("WILL"),
    ordinal("JVECES") == 64 and ordinal("MORPHEVS") == 116,
    bool(m.record_dream("Isis on the throne, judges at the gate")),
    raises(lambda: m.record_dream("x", tag="RECORD")),
    raises(lambda: m.record_dream("  ")),
    raises(lambda: m.extract_loot("treasure", [])),
    raises(lambda: m.extract_loot("treasure", ["MORPHEVS"])),
    bool(m.extract_loot("BOOTY 77", ["VESTIGATOR", "JANVS"])),
    m.verify(),
]
m.rows[0]["payload"]["report"] = "tampered"
checks.append(not m.verify())
print(f"{sum(checks)}/{len(checks)}")
assert all(checks)
