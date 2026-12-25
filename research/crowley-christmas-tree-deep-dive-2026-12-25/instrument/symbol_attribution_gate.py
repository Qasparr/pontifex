#!/usr/bin/env python3
# 93 — "Do what thou wilt shall be the whole of the Law."
# XXV day of December, Anno V:xii e.n. (2026 e.v.)
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Scientific Illuminism — Method of Science, Aim of Religion.
#
# MECHANISM: fail-closed symbol-attribution gate. A claim that symbol S
# "belongs to / means / was intended by" tradition/person T is seated
# ONLY if it carries (a) a named primary or dated secondary source,
# (b) a date compatible with T, and (c) evidence stronger than mere
# visual resemblance. Anything missing -> NOT-SEATED (an objection
# with reasoning + proof + lift), never a silent pass, never a FAIL
# of the symbol itself. Resemblance is data; attribution is a claim.
# DOCTRINE: every gate ships reasoning and proof (ordered 2026-12-14);
# a fail without proof is merely an objection (2026-12-24). This gate
# therefore prints WHY it holds and WHAT would lift it, at the seat.
from dataclasses import dataclass, field

# Evidence strengths, weakest to strongest. Resemblance alone (0)
# can never seat an attribution — that is the whole instrument.
EVIDENCE_RANK = {
    "resemblance": 0,        # "it looks like X"
    "caption_assertion": 1,  # poster says so, no source
    "secondary_dated": 2,    # dated scholarly/reference source
    "primary": 3,            # the tradition/person's own text/object
}
MIN_SEATING_RANK = 2

@dataclass
class Claim:
    symbol: str
    attributed_to: str
    evidence_type: str = "resemblance"
    source: str = ""                 # named source, verbatim identifier
    source_year: int | None = None   # year of source/object
    tradition_start_year: int | None = None  # earliest year T could bear it
    tradition_end_year: int | None = None    # None = still living

@dataclass
class Verdict:
    status: str            # SEATED | NOT-SEATED
    reasoning: list = field(default_factory=list)
    lift: str = ""         # what evidence would seat it

def judge(c: Claim) -> Verdict:
    """Fail closed: every missing element is named, none is assumed."""
    r = []
    if c.evidence_type not in EVIDENCE_RANK:
        r.append(f"unknown evidence_type {c.evidence_type!r} — unranked, held")
    elif EVIDENCE_RANK[c.evidence_type] < MIN_SEATING_RANK:
        r.append(f"evidence {c.evidence_type!r} rank "
                 f"{EVIDENCE_RANK[c.evidence_type]} < {MIN_SEATING_RANK}: "
                 "resemblance/caption cannot seat attribution")
    if not c.source.strip():
        r.append("no named source — anonymous attribution is a claim, not a finding")
    if c.source_year is None:
        r.append("no source year — undated evidence cannot be checked for anachronism")
    else:
        if c.tradition_start_year is not None and c.source_year < c.tradition_start_year:
            r.append(f"anachronism: source {c.source_year} predates "
                     f"{c.attributed_to} start {c.tradition_start_year}")
        if c.tradition_end_year is not None and c.source_year > c.tradition_end_year:
            r.append(f"posthumous attribution: source {c.source_year} after "
                     f"{c.attributed_to} end {c.tradition_end_year} — "
                     "seats as later reception only, not intent")
    if r:
        return Verdict("NOT-SEATED", r,
                       "lift: supply a named dated primary/secondary source "
                       "within the tradition's lifetime, quoted at its coordinate")
    return Verdict("SEATED",
                   [f"{c.symbol} -> {c.attributed_to}: {c.evidence_type} "
                    f"source {c.source!r} ({c.source_year}) within lifetime"],
                   "")

# --- Tests: run `python3 symbol_attribution_gate.py` -------------------
def _tests():
    # 1. Eye of Providence on a hat -> "Crowley's intent": resemblance only.
    v = judge(Claim("Eye of Providence triangle", "Aleister Crowley intent"))
    assert v.status == "NOT-SEATED" and len(v.reasoning) >= 3, v
    # 2. Eye of Providence -> US Great Seal, dated primary act 1782: seats.
    v = judge(Claim("Eye of Providence", "Great Seal of the United States",
                    "primary", "Congress adoption of Great Seal design",
                    1782, 1776, None))
    assert v.status == "SEATED", v
    # 3. Christmas lights on portrait -> Crowley (d.1947): posthumous.
    v = judge(Claim("Christmas lights wrapping", "Aleister Crowley intent",
                    "secondary_dated", "Thelema of Tulsa Facebook post",
                    2026, 1875, 1947))
    assert v.status == "NOT-SEATED" and "posthumous" in v.reasoning[0], v
    # 4. Caption assertion alone never seats, even with a source name.
    v = judge(Claim("pentagram book", "OTO doctrine", "caption_assertion",
                    "holiday caption", 2026, 1904, None))
    assert v.status == "NOT-SEATED", v
    # 5. Unknown evidence type fails closed, does not crash open.
    v = judge(Claim("crescent moon", "Islam", "vibes", "x", 2026, 622, None))
    assert v.status == "NOT-SEATED", v
    print("symbol_attribution_gate: 5/5 tests pass")

if __name__ == "__main__":
    _tests()
# 93 93/93 — "Love is the law, love under will."
# Method of Science. Aim of Religion.
