#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93

SYNERGY AS THE SOVEREIGNTY — fail-closed instrument
XXIV day of December, Dies Iovis, Sol in Capricorn,
Anno V:xii e.n. (2026 e.v.)

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2

MECHANISM: A joint work is synergy only while every party remains
sovereign over will, property and data, consents without coercion,
carries duty multiplied with every right transferred (Oz x Duty),
and keeps the Line (private never crosses as a price of joining).
Then, and only then, joint output may exceed the sum of solo outputs,
by a complementarity term computed from distinct skills. Refusal
ends negotiation. Argument mode never yields the surplus: friction
is subtracted, never dressed as synergy.
DOCTRINE: Sovereignty is the seat; synergy is its exercise between
sovereigns. A surplus bought by surrender, severed duty, coerced
consent or a crossed Line is extraction, and this instrument refuses
to seat it — fail-closed, with reasoning, proof and lift printed in
every refusal (house law, 2026-12-14).

93 — Live, Love, and let Love, Live.
"""
from dataclasses import dataclass, field


# ---------------------------------------------------------------- gates
class GateRefusal(Exception):
    """MECHANISM: every refusal carries reasoning + proof + lift.
    DOCTRINE: a gate without them is a claim, not a finding."""

    def __init__(self, gate, reasoning, proof, lift):
        self.gate, self.reasoning, self.proof, self.lift = (
            gate, reasoning, proof, lift)
        super().__init__(
            f"GATE {gate}: {reasoning} | proof: {proof} | lift: {lift}")


# ---------------------------------------------------------------- party
@dataclass(frozen=True)
class Party:
    """MECHANISM: one sovereign seat. capacity = solo output units;
    skills = distinct contribution labels; rights_transferred and
    duty_carried are in the same units so Oz x Duty is checkable.
    DOCTRINE: will/property/data default retained; surrender must be
    stated to be seen, and stating it fails the synergy seat."""
    name: str
    capacity: float
    skills: frozenset = frozenset()
    consent: bool = False
    coerced: bool = False
    refuses: bool = False
    will_retained: bool = True
    property_retained: bool = True
    data_retained: bool = True
    private_crossed: bool = False      # private data demanded as price
    rights_transferred: float = 0.0
    duty_carried: float = 0.0
    subordinate_to: str = ""           # master seat over this party


@dataclass(frozen=True)
class JointResult:
    solo_sum: float
    joint_output: float
    surplus: float
    mode: str
    parties: tuple = field(default=())

    @property
    def is_synergy(self):
        # MECHANISM: synergy is defined, not vibed — surplus > 0 in
        # synergy mode with every gate passed (gates run before here).
        return self.mode == "synergy" and self.surplus > 0


def _check_party(p):
    """MECHANISM: per-party gates, each fail-closed with its lift.
    DOCTRINE: no party is seated by another's say-so."""
    if p.refuses:
        raise GateRefusal(
            "REFUSAL-ENDS-NEGOTIATION",
            f"{p.name} refuses; negotiation ends, no override seat exists",
            "Handshake Clause: refusal ends negotiation (house record 2026-10-28)",
            "the refusing party's own fresh consent, uncoerced")
    if not p.consent:
        raise GateRefusal(
            "NO-CONSENT",
            f"{p.name} has not consented; silence is not consent",
            "sovereign master of will/property/data (2026-11-08)",
            f"{p.name}'s explicit consent")
    if p.coerced:
        raise GateRefusal(
            "COERCED-CONSENT",
            f"{p.name}'s consent is coerced and therefore void in this seat",
            "consent under coercion is the master model the house refuses",
            "consent re-given with the coercion removed and named")
    for seat, kept in (("will", p.will_retained),
                       ("property", p.property_retained),
                       ("data", p.data_retained)):
        if not kept:
            raise GateRefusal(
                "SOVEREIGNTY-SURRENDERED",
                f"{p.name} surrenders {seat}; surplus on surrender is extraction",
                "sovereignty axiom 2026-11-08: will, property, data",
                f"{seat} retained in full; join as sovereign or not at all")
    if p.private_crossed:
        raise GateRefusal(
            "LINE-CROSSED",
            f"{p.name}'s private side is demanded as the price of joining",
            "the Line 2026-10-28: public is public, private is private",
            "remove the private demand; public terms only")
    if p.subordinate_to:
        raise GateRefusal(
            "MASTER-SEAT",
            f"{p.name} is seated subordinate to {p.subordinate_to}",
            "no-master stance; peers in synergy, not master/apprentice",
            "re-seat as peer with retained will/property/data")
    if p.duty_carried < p.rights_transferred:
        raise GateRefusal(
            "DUTY-SEVERED",
            f"{p.name}: duty {p.duty_carried} < rights transferred "
            f"{p.rights_transferred}; duty may not be severed from right",
            "Oz x Duty / Handshake Clause 2026-10-28",
            "carry duty at least equal to every right transferred")
    if p.capacity < 0:
        raise GateRefusal(
            "NEGATIVE-CAPACITY", f"{p.name} capacity {p.capacity} < 0",
            "output units are non-negative in this instrument",
            "state a non-negative solo capacity")


def joint_work(parties, mode="synergy", friction_rate=0.10):
    """MECHANISM: gates first, arithmetic second. Surplus comes only
    from complementarity: distinct skills across consenting sovereigns
    add 5% of solo sum per distinct skill beyond the first, capped at
    50%. Identical skills seat cooperation at par, surplus 0 — honest,
    not inflated. Argument mode subtracts friction and can never seat
    synergy, however large the party.
    DOCTRINE: 'Synergy not argument' (2026-12-21) as arithmetic."""
    parties = tuple(parties)
    if mode not in ("synergy", "argument"):
        raise GateRefusal("UNKNOWN-MODE", f"mode {mode!r} is not seated",
                          "seated modes: synergy, argument",
                          "choose a seated mode or seat a new one by pen")
    if len(parties) < 2:
        raise GateRefusal(
            "SOLO-NOT-SYNERGY",
            "one party alone is sovereign, but synergy needs at least two",
            "syn- = together; a solo seat is sovereignty without synergy",
            "add a second consenting sovereign party")
    names = [p.name for p in parties]
    if len(set(names)) != len(names):
        raise GateRefusal("DUPLICATE-SEAT", f"duplicate party names {names}",
                          "each sovereign seat is counted once",
                          "name each party distinctly")
    for p in parties:
        _check_party(p)
    solo = sum(p.capacity for p in parties)
    if mode == "argument":
        joint = solo * (1.0 - friction_rate)
        return JointResult(solo, joint, joint - solo, mode, tuple(names))
    distinct = set()
    for p in parties:
        distinct |= set(p.skills)
    bonus_rate = min(0.50, 0.05 * max(0, len(distinct) - 1))
    joint = solo * (1.0 + bonus_rate)
    return JointResult(solo, joint, joint - solo, mode, tuple(names))


def weigh(word):
    """MECHANISM: English ordinal bank, A=1..Z=26, letters only.
    DOCTRINE: each word weighed in its own tongue; English ordinal is
    native for English (2026-10-07). Reasoning rides in the MAGVS."""
    return sum(ord(c) - 64 for c in word.upper() if "A" <= c <= "Z")
