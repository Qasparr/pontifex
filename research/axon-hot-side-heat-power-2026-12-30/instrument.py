#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
AXON HOT SIDE HEAT POWER INSTRUMENT — Seebeck, Carnot, ZT, self-power island
XXX day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
MECHANISM: efficiency = Carnot x ZT reduction factor, exact formula;
recovered watts = heat flow x efficiency; always-on island load
modeled 45 mW; gates refuse net-amplification and whole-system
self-power with reasoning, proof, and lift.
DOCTRINE: POWER 77 = THERMAL 77 = AXONEME 77. HARVEST 93.
COOL exports, SCAN reads gradient, CARRY returns recovered watts.
93 — Live, Love, and let Love, Live.
"""
import math

def ordinal(word):
    """MECHANISM: English ordinal bank, A=1 .. Z=26, letters only."""
    return sum(ord(c) - 64 for c in word.upper() if c.isalpha())

WEIGHINGS = {"POWER": 77, "THERMAL": 77, "AXONEME": 77, "HARVEST": 93,
             "SIDE": 37, "SCAN": 37, "SEAL": 37, "HEAT": 34,
             "COLD": 34, "CARNOT": 71, "HANDSHAKE": 71,
             "ENTROPY": 113, "SYNERGY": 113, "GRADIENT": 78,
             "HARDWARE": 78, "RECOVERY": 111, "SYLLABUS": 111,
             "POCKET": 70, "SECRET": 70, "LILITH": 70, "MODULE": 70,
             "EFFICIENCY": 85, "CONVOKE": 85, "AXON": 54,
             "VOICE": 54, "COOL": 45, "GPV": 45, "CARRY": 65,
             "METHOD": 65, "SEEBECK": 50, "CHAMBER": 50, "VAPOR": 72,
             "PURPLE": 88, "GOLD": 38, "GREEN": 49, "BABALON": 47}

def efficiency(hot_k, cold_k, zt):
    """MECHANISM: Carnot x (sqrt(1+ZT)-1)/(sqrt(1+ZT)+Tc/Th)."""
    assert hot_k > cold_k > 0 and zt >= 0
    return (hot_k - cold_k) / hot_k * (
        (math.sqrt(1 + zt) - 1) / (math.sqrt(1 + zt) + cold_k / hot_k))

SEATS = {"phone": (333, 308), "device": (353, 313),
         "hot_dock": (393, 313), "industrial": (500, 300)}
ISLAND_W = 0.045  # sensors 30 mW + BLE 10 mW + NFC gate 5 mW, modeled

def gate(claim):
    """DOCTRINE: refusals carry reasoning, proof, and lift."""
    if claim in ("net_amplification", "whole_system_self_power"):
        return {"seat": "REFUSED",
                "reasoning": "recovered watts are a fraction of heat "
                             "already paid for",
                "proof": "device seat ZT 1 efficiency 2.04 percent, "
                         "Carnot ceiling 11.33 percent",
                "lift": "closed calorimetry, sustained net output "
                        "above all inputs"}
    if claim == "always_on_island_self_power":
        return {"seat": "HOLDS"}
    return {"seat": "NOT-SEATED", "lift": "bench measurement"}

def main():
    for word, value in WEIGHINGS.items():
        assert ordinal(word) == value, (word, ordinal(word), value)
    assert WEIGHINGS["PURPLE"] + WEIGHINGS["GOLD"] + WEIGHINGS["GREEN"] == 175
    expected = {"phone": 0.0133, "device": 0.0204,
                "hot_dock": 0.0381, "industrial": 0.0823}
    for name, (hot, cold) in SEATS.items():
        eff = efficiency(hot, cold, 1.0)
        assert abs(eff - expected[name]) < 0.0005, (name, eff)
        assert eff < (hot - cold) / hot  # never Carnot, never above
    dev = efficiency(*SEATS["device"], 1.0)
    dock = efficiency(*SEATS["hot_dock"], 1.0)
    assert abs(5 * dev - 0.102) < 0.001
    assert abs(45 * dev - 0.918) < 0.001
    assert abs(45 * dock - 1.716) < 0.002
    # MECHANISM: self-power island coverage seats.
    assert 3 * dev / ISLAND_W > 1.3
    assert 45 * dev / ISLAND_W > 20
    assert gate("whole_system_self_power")["seat"] == "REFUSED"
    assert gate("always_on_island_self_power")["seat"] == "HOLDS"
    print("instrument PASS", len(WEIGHINGS), "weighings;",
          "efficiency ZT1", {k: round(efficiency(*v, 1.0) * 100, 2)
                              for k, v in SEATS.items()},
          "percent; island 45 mW covered by 3 W heat; "
          "whole-system self-power refused with lift")

if __name__ == "__main__":
    main()
