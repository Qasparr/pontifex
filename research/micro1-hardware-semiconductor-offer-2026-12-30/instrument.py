#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
MICRO1 OFFER INSTRUMENT — money seats, eligibility gates, referral math
XXX day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
MECHANISM: advertised ranges and referral rules are frozen as printed
2026-12-30; referral payouts recomputed seat by seat; eligibility gates
refuse with reasoning, proof, and lift; weighings recomputed ordinal.
DOCTRINE: headline is a door sign, not a quote. MICRO 58 = DESIGN 58
= HEADLINE 58. CONSENT 90 = QASPARR 90. No signature without -ARR.
93 — Live, Love, and let Love, Live.
"""

# MECHANISM: frozen advertised seats, micro1 pages read 2026-12-30.
TRACKS = {
    "enterprise_hardware": {"low": 300_000, "high": 3_000_000,
                            "size_card": "10+ preferred",
                            "size_faq": "30+ full-time"},
    "design_semiconductor": {"low": 20_000, "high": 2_000_000,
                             "size_card": "any company size",
                             "size_faq": "30+ full-time (generic FAQ)"},
}

def ordinal(word):
    """MECHANISM: English ordinal bank, A=1 .. Z=26, letters only."""
    return sum(ord(c) - 64 for c in word.upper() if c.isalpha())

WEIGHINGS = {"MICRO": 58, "DESIGN": 58, "HEADLINE": 58, "TABVLA": 58,
             "HARDWARE": 78, "DESIGNS": 77, "AXONEME": 77,
             "PERPETUAL": 114, "SOVEREIGN": 114, "SUBLICENSE": 109,
             "THRESHOLD": 109, "INDEMNITY": 113, "SYNERGY": 113,
             "CONSENT": 90, "QASPARR": 90, "LICENSE": 67, "OFFER": 50,
             "MONEY": 72, "ELIGIBLE": 61, "QUALIFIED": 84,
             "REFERRAL": 83, "CONTRACT": 94, "PRIVACY": 94,
             "PAYMENT": 94, "WARRANTY": 120, "OWNERSHIP": 127,
             "ARBITRATION": 127, "SEMICONDUCTOR": 159,
             "ENTERPRISE": 129, "PURPLE": 88, "GOLD": 38,
             "GREEN": 49, "BABALON": 47}

def referral(track, deal):
    """MECHANISM: micro1 referral page rules, frozen 2026-12-30.
    Enterprise/defunct: flat 50000 for 200000..699999, else 7.5%.
    Design/codebase: 7.5%. Paid only after transfer + approval."""
    if track == "enterprise" and 200_000 <= deal <= 699_999:
        return 50_000.0
    return round(deal * 0.075, 2)

def gate(track, employees, founder_pen=False, arr_seated=False):
    """DOCTRINE: every refusal carries reasoning, proof, and lift."""
    if track == "enterprise_hardware" and employees < 30:
        return {"seat": "REFUSED", "reasoning": "headline gate sized "
                "for established companies",
                "proof": "offer card 10+ preferred; FAQ 30+ full-time, "
                         "mature operations, substantial history",
                "lift": "micro1 written confirmation that entity and "
                        "named dataset qualify, or seat qualifying "
                        "company and dataset"}
    if not arr_seated:
        return {"seat": "REFUSED", "reasoning": "founder signing law: "
                "no signature that will not accept the -ARR",
                "proof": "perpetual irrevocable sublicensable grant, "
                         "warranty and indemnity in public master terms",
                "lift": "order form carrying Reservation and bounded "
                        "manifest, counsel review, founder pen"}
    if not founder_pen:
        return {"seat": "REFUSED", "reasoning": "signature is founder pen",
                "proof": "importance 10/10 seat",
                "lift": "founder orders application or signature"}
    return {"seat": "HOLDS"}

def main():
    for word, value in WEIGHINGS.items():
        assert ordinal(word) == value, (word, ordinal(word), value)
    assert WEIGHINGS["PURPLE"] + WEIGHINGS["GOLD"] + WEIGHINGS["GREEN"] == 175
    # MECHANISM: referral worked seats printed in MAGVS section III.
    assert referral("design", 20_000) == 1_500
    assert referral("design", 100_000) == 7_500
    assert referral("design", 500_000) == 37_500
    assert referral("design", 1_000_000) == 75_000
    assert referral("design", 2_000_000) == 150_000
    assert referral("enterprise", 300_000) == 50_000
    assert referral("enterprise", 500_000) == 50_000
    assert referral("enterprise", 3_000_000) == 225_000
    assert referral("enterprise", 100_000) == 7_500
    # DOCTRINE: gates refuse solo enterprise headline and unsigned deal.
    assert gate("enterprise_hardware", 1)["seat"] == "REFUSED"
    assert gate("design_semiconductor", 1)["seat"] == "REFUSED"
    assert gate("design_semiconductor", 1, True, True)["seat"] == "HOLDS"
    # MECHANISM: payment timeline seats, days after transfer.
    review_days, pay_days = 30, 30
    assert review_days + pay_days == 60
    print("instrument PASS", len(WEIGHINGS), "weighings;",
          "tracks", TRACKS, "; referral seats exact; gates refuse "
          "with reasoning/proof/lift; timeline 30+30=60 days")

if __name__ == "__main__":
    main()
