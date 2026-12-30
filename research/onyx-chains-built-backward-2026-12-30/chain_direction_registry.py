#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
CHAIN-DIRECTION REGISTRY — House Arsenal instrument
XXX day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2

MECHANISM: every chain declares five seats before it is trusted —
build direction, link direction, traversal direction, verification
direction, and the grip (the authenticated head/root a backward walk
starts from). A chain that will not declare is refused with
reasoning, proof, and lift, never silently traversed. Cross-link
traffic carries syndrome and manifest only; payload stays home.
DOCTRINE: DIRECTION 97 = ORDERLY 97 — direction is the order.
GRIP 50 = SHELF 50 — the grip is the shelf the head rests on.
Backward is a direction, not a defect, when the seat is declared.
93 — Live, Love, and let Love, Live.
"""
from dataclasses import dataclass, field

DIRECTIONS = {"forward", "backward", "bidirectional", "tree-up", "tree-down"}


@dataclass
class Refusal:
    """MECHANISM: a gate with reasoning, proof, and lift inline.
    DOCTRINE: a gate without proof is a claim, not a finding."""
    seat: str
    reasoning: str
    proof: str
    lift: str


@dataclass
class ChainSeat:
    """MECHANISM: one registered chain, five direction seats declared.
    DOCTRINE: undeclared direction is the silent swap in chain form."""
    name: str
    build: str          # direction links were laid down
    link: str           # direction each link points
    traversal: str      # direction the load walks
    verification: str   # direction proof is checked
    grip: str           # authenticated head/root the walk starts from
    cost_home: int      # traversal cost in the declared direction
    cost_away: int      # traversal cost against it (reversal price)
    payload_home: bool = True   # payload never crosses links
    notes: str = ""


class ChainDirectionRegistry:
    """MECHANISM: register, validate, and price house chains.
    DOCTRINE: the registry is the orderly shelf for directions —
    ordered before the busy hour, syndrome never payload."""

    def __init__(self):
        self.seats = {}

    def register(self, seat: ChainSeat):
        """MECHANISM: refuse undeclared or grip-less chains.
        DOCTRINE: a backward chain without a grip unspools."""
        for field_name in ("build", "link", "traversal", "verification"):
            value = getattr(seat, field_name)
            if value not in DIRECTIONS:
                return Refusal(
                    seat=f"{seat.name}.{field_name}",
                    reasoning="direction seat undeclared or unseated",
                    proof=f"value {value!r} not in {sorted(DIRECTIONS)}",
                    lift="declare the direction by name in the header")
        if not seat.grip:
            return Refusal(
                seat=f"{seat.name}.grip",
                reasoning="no authenticated grip seat; a backward walk "
                          "with no head cannot begin",
                proof="grip is empty",
                lift="name the head/root and how it is authenticated")
        if seat.cost_home <= 0 or seat.cost_away < seat.cost_home:
            return Refusal(
                seat=f"{seat.name}.cost",
                reasoning="cost seats incoherent; away-cost cannot "
                          "undercut home-cost on a declared chain",
                proof=f"home={seat.cost_home} away={seat.cost_away}",
                lift="measure both traversals and seat the counts")
        if not seat.payload_home:
            return Refusal(
                seat=f"{seat.name}.payload",
                reasoning="payload crossing links breaks the AXON fence",
                proof="payload_home is False",
                lift="carry syndrome and manifest only; payload stays home")
        self.seats[seat.name] = seat
        return seat

    def price(self, name: str, load_direction: str) -> int:
        """MECHANISM: direction serves the load, priced both ways.
        DOCTRINE: superiority claims die here — the load decides."""
        seat = self.seats[name]
        return seat.cost_home if load_direction == seat.traversal \
            else seat.cost_away

    def syndrome(self, name: str) -> dict:
        """MECHANISM: what may cross a link — seats and costs only.
        DOCTRINE: syndrome never payload, at every layer."""
        s = self.seats[name]
        return {"name": s.name, "build": s.build, "link": s.link,
                "traversal": s.traversal, "verification": s.verification,
                "grip": s.grip, "cost_home": s.cost_home,
                "cost_away": s.cost_away, "payload": None}
