#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
SHORT SNORTER — TIMELINE GATE INSTRUMENT
XXV day of December, Dies Veneris, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2
MECHANISM: fail-closed seats — (1) serial-block window for the
pictured 1935A $1 (H-C block, printed/delivered 29 Mar-23 Apr 1943
per Slice A block data); (2) signer-death gate: a genuine signature
must fall inside [note exists, signer alive]; outside = FAILS with
proof; inside = PLAUSIBLE only, never authentication; (3) ordinal
weighing bank. Refusals print reasoning, proof, lift.
DOCTRINE: the calendar can kill a claim; it cannot seat a hand.
Plausibility is not provenance. Fails need proof or they are
objections; literature read literally.
93 — Live, Love, and let Love, Live.
"""
from datetime import date

# MECHANISM: seated coordinates from Slices A/B.
HC_BLOCK = (date(1943, 3, 29), date(1943, 4, 23))  # H43933725C block
WILKINS_DEATH = date(1943, 11, 2)                   # Rabaul, CMOHS
SILVER_REDEMPTION_END = date(1968, 6, 24)           # PL 90-29

def ordinal(word):
    """English ordinal bank A=1..Z=26, spaces ignored."""
    return sum(ord(c) - 64 for c in word.upper() if c.isalpha())

def signature_window(note_earliest, signer_death):
    """Return (start, end, days) or raise with proof if empty."""
    if signer_death < note_earliest:
        raise ValueError(
            "FAILS: signer died %s before note existed %s; proof is "
            "the two dates; lift: a different signer or note."
            % (signer_death, note_earliest))
    return note_earliest, signer_death, (signer_death - note_earliest).days

def court_signature(claimed_date, note_earliest, signer_death):
    """Literal seat: date inside window = PLAUSIBLE, never AUTHENTIC."""
    if claimed_date < note_earliest:
        return ("FAILS", "claimed %s predates note %s" % (claimed_date, note_earliest))
    if claimed_date > signer_death:
        return ("FAILS", "claimed %s postdates signer death %s" % (claimed_date, signer_death))
    return ("PLAUSIBLE", "inside window; lift to AUTHENTIC: period "
            "exemplars + roster cluster and/or provenance chain")

def silver_backed(on):
    """'Still silver-backed' literal seat."""
    return on <= SILVER_REDEMPTION_END

if __name__ == "__main__":
    s, e, d = signature_window(HC_BLOCK[0], WILKINS_DEATH)
    print("Wilkins window:", s, "to", e, "=", d, "days")
    print("reunion 1946:", court_signature(date(1946, 6, 1), HC_BLOCK[0], WILKINS_DEATH))
    print("SIGNATURE", ordinal("SIGNATURE"), "= HISTORY", ordinal("HISTORY"))
    print("RAYMOND", ordinal("RAYMOND"), "WILKINS", ordinal("WILKINS"))
# 93 — Live, Love, and let Love, Live.
