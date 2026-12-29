#!/usr/bin/env python3
# 93 — SVDOSV registry tests. Every weight recomputed, every gate
# refusal carries reasoning/proof/lift. -ARR
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from svdosv_registry import (  # noqa: E402
    Refusal, build_ledger, equation_court, knox_gate, ordinal)

PASS = 0


def check(name, cond):
    global PASS
    assert cond, name
    PASS += 1
    print("ok", name)


check("VISVAL longlegged 85=85",
      ordinal("VISUALA") == ordinal("VISVAL") == 85)
check("VISVALA inscriptional 86", ordinal("VISVALA") == 86)
check("SVDOSV 101 prime seat", ordinal("SVDOSV") == 101)
check("SUDOSU 99, two legs +2", ordinal("SUDOSU") == 99)
check("QAPTAIN 78, CAPTAIN 64 = KNOX",
      ordinal("QAPTAIN") == 78 and ordinal("CAPTAIN") == ordinal("KNOX") == 64)
check("HEX+LEX=QAPTAIN", ordinal("HEX") + ordinal("LEX") == 78)
check("LVX=XVL=58 mirror", ordinal("LVX") == ordinal("XVL") == 58)
check("sequence sums 255",
      sum(ordinal(s) for s in ["HEX", "LEX", "LVX", "XVL", "LVX", "C"]) == 255)
eq = equation_court()
check("equation fails literal 82 != -12, gap 94",
      eq["lhs"] == 82 and eq["rhs"] == -12 and eq["gap"] == 94
      and eq["verdict"] == "FAILS")
check("XEL=LEX=41 mirror holds", ordinal("XEL") == ordinal("LEX") == 41)
check("SHORTHAND 107 = TREASURE",
      ordinal("SHORTHAND") == ordinal("TREASURE") == 107)
check("REGISTRY 121, LEDGER 51, NDK 29, LONGLEGGED 88",
      (ordinal("REGISTRY"), ordinal("LEDGER"), ordinal("NDK"),
       ordinal("LONGLEGGED")) == (121, 51, 29, 88))
led = build_ledger()
check("ledger 17 seats, chain verifies",
      len(led.entries) == 17 and led.verify())
check("VISVAL flagged longlegged, SVDOSV not",
      led.entries[0]["longlegged"] and not led.entries[1]["longlegged"])
led.entries[3]["short_weight"] = 999
check("tamper breaks verify", not led.verify())
try:
    knox_gate("SM-S166V", unlocked=True)
    check("handset refused", False)
except Refusal as r:
    check("handset refused with proof/lift", bool(r.proof and r.lift))
check("B test unit allows", knox_gate("SM-A166B", unlocked=True) == "ALLOW")
try:
    knox_gate("SM-A166E", knox_spent=True, unlocked=True)
    check("knox spent refused", False)
except Refusal:
    check("knox spent refused", True)
try:
    build_ledger().enter("HEX", "HEX", "HEX", "dup")
    check("duplicate seat refused", False)
except Refusal:
    check("duplicate seat refused", True)

print(f"{PASS}/{PASS} tests pass")
# 93 — Live, Love, and let Love, Live.
