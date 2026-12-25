#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
TWO-DOLLAR GATE — serial pattern court, fail-closed
XXV day of December, Dies Veneris, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
MECHANISM: pattern claims about a serial must carry proof; a FAIL
without proof downgrades to OBJECTION; pattern never equals rarity,
value, authentication, or omen. DOCTRINE: duo cum faciunt idem,
non est idem — same digits, different seat, different claim.
93 — Live, Love, and let Love, Live.
"""
import math

def court(serial_digits):
    """Return verdicts dict; refuse malformed input fail-closed."""
    if not isinstance(serial_digits, str) or not serial_digits.isdigit() or len(serial_digits) != 8:
        return {"verdict": "REFUSED", "reasoning": "serial must be 8 digits",
                "proof": f"got {serial_digits!r}", "lift": "supply the 8-digit serial"}
    n = int(serial_digits); d = [int(c) for c in serial_digits]
    out = {}
    out["digit_sum"] = sum(d)
    out["digital_root"] = 1 + (n - 1) % 9 if n else 0
    out["all_distinct"] = len(set(d)) == 8
    out["palindrome"] = serial_digits == serial_digits[::-1]
    out["repeater"] = serial_digits[:4] == serial_digits[4:]
    out["prime"] = n > 1 and all(n % p for p in range(2, int(n**0.5) + 1))
    r = int(n**0.5); out["square"] = r * r == n
    out["house_targets"] = {t: n % t for t in (93, 77, 91, 110, 64, 121, 144)}
    out["value_claim"] = {"verdict": "OBJECTION",
        "reasoning": "pattern is combinatorics, never value",
        "proof": "no market evidence seated", "lift": "seated sale of this note"}
    return out

if __name__ == "__main__":
    import json, sys
    print(json.dumps(court(sys.argv[1] if len(sys.argv) > 1 else "81359624"), indent=2))
# 93 — Live, Love, and let Love, Live.
