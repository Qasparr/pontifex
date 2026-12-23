#!/usr/bin/env python3
# 93 — DUCK DUCK GOOSE, signed seating instrument.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# XXIII day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion.
#
# MECHANISM: a fail-closed state machine for the signed mechanism.
#   Ring seats 0..12 (thirteen seats), Walker = 13 Anchor outside the ring.
#   DUCK  = pass tap, no state change except tap count (scalar accumulation).
#   GOOSE = selected seat rises; exactly one empty seat; chase phase opens.
#   Resolution: walker claims empty seat first  -> goose becomes walker.
#               goose tags walker first        -> walker stays walker,
#                                                  goose reclaims the seat.
#   Either way exactly one walker exists at every instant; role swap is
#   the loser's office, never a second walker and never none.
# DOCTRINE: founder signed 2026-12-23 ("I sign."). DUCK alone incomplete,
#   same hinge as PAR in QASPARR; seats bound to the full sequence.
#   Original intent of the word on the earlier plate is NOT-SEATED and is
#   not backdated by the sign; the sign seats the mechanism forward.
#   Scalar = repeated duck tap. Vector = goose chase direction.
#   Matrix = ring field. Pirate layer = crew ring on deck, mast at centre.
#   SP-ARR-001 v1.2 invocation:
#   All Rights Reserved without Prejudice.
#   Under the Authority of the Living Man, standing in his Reservation.

RING_SEATS = tuple(range(13))          # nodes 0 through 12
WALKER_ANCHOR = 13                     # outside the ring
PHASES = ("TAPPING", "CHASE")


def weigh(word):
    """English ordinal bank (A=1..Z=26), native bank for English words."""
    return sum(ord(c) - 64 for c in word if c.isalpha())


class Refusal(ValueError):
    """Gate refusal: reasoning + proof + lift ride in the message."""


class DuckDuckGoose:
    """One ring, one walker, one contested seat at most.

    Inputs: seat occupants for 0..12 and the walker's identity.
    Processes: duck taps (scalar), goose call (vector opens), chase
      resolution by claim or tag.
    Outputs: phase, empty seat, walker identity, tap count, chase vector.
    Tolerances: invariants asserted after every transition, fail-closed.
    """

    def __init__(self, occupants, walker):
        if sorted(occupants) != list(RING_SEATS):
            raise Refusal(
                "ring must seat exactly nodes 0..12; proof: sorted keys "
                f"{sorted(occupants)}; lift: seat all thirteen nodes")
        if walker in occupants.values():
            raise Refusal(
                "walker stands outside the ring; proof: walker also seated; "
                "lift: name a walker who holds no ring seat")
        self.seats = dict(occupants)   # seat -> occupant or None (empty)
        self.walker = walker
        self.phase = "TAPPING"
        self.taps = 0                  # scalar accumulation
        self.goose = None
        self.empty_seat = None
        self.chase_vector = None       # (from_seat, direction) once opened
        self._assert_invariants()

    # -- invariants (MECHANISM: counted, never captioned) ----------------
    def _assert_invariants(self):
        seated = [s for s, o in self.seats.items() if o is not None]
        empty = [s for s, o in self.seats.items() if o is None]
        assert sorted(self.seats) == list(RING_SEATS)
        assert self.walker is not None
        assert self.walker not in self.seats.values()
        if self.phase == "TAPPING":
            assert len(seated) == 13 and empty == [] and self.goose is None
        else:
            assert len(seated) == 12 and len(empty) == 1
            assert empty[0] == self.empty_seat and self.goose is not None
            assert self.goose != self.walker
        # conservation: 13 seated roles + 1 walker office, always
        assert len(seated) + (1 if self.phase == "CHASE" else 0) + 1 == 14

    # -- scalar: the repeated duck tap ------------------------------------
    def duck(self, seat):
        """Pass tap: no state change but the scalar count."""
        if self.phase != "TAPPING":
            raise Refusal("DUCK seats only in TAPPING phase; proof: phase "
                          f"is {self.phase}; lift: resolve the chase first")
        if seat not in RING_SEATS:
            raise Refusal(f"seat {seat} outside ring 0..12; lift: tap a "
                          "ring seat — the walker taps seats, not the anchor")
        self.taps += 1
        self._assert_invariants()
        return self.taps

    # -- vector: the goose rises, chase direction opens -------------------
    def goose_call(self, seat, direction=+1):
        if self.phase != "TAPPING":
            raise Refusal("one goose at a time; proof: chase already open; "
                          "lift: resolve claim-or-tag before next call")
        if seat not in RING_SEATS:
            raise Refusal(f"seat {seat} outside ring 0..12; lift: call "
                          "GOOSE on a seated node")
        if direction not in (+1, -1):
            raise Refusal("chase direction is a signed unit vector on the "
                          "ring; lift: pass +1 (clockwise) or -1")
        self.goose = self.seats[seat]
        self.seats[seat] = None
        self.empty_seat = seat
        self.chase_vector = (seat, direction)
        self.phase = "CHASE"
        self._assert_invariants()
        return self.goose

    # -- resolution: contested seat, loser becomes walker ------------------
    def resolve(self, outcome):
        """outcome 'claim': walker takes empty seat, goose becomes walker.
        outcome 'tag': goose tags walker, goose reclaims seat, walker
        remains walker. Role swap is the loser's office either way."""
        if self.phase != "CHASE":
            raise Refusal("no chase to resolve; proof: phase is TAPPING; "
                          "lift: call GOOSE first")
        if outcome == "claim":
            self.seats[self.empty_seat] = self.walker
            self.walker = self.goose          # loser walks
        elif outcome == "tag":
            self.seats[self.empty_seat] = self.goose
            # walker remains walker — tagged, office retained
        else:
            raise Refusal("outcome must be 'claim' or 'tag'; lift: name "
                          "which event landed first at the contested seat")
        self.goose = None
        self.empty_seat = None
        self.chase_vector = None
        self.phase = "TAPPING"
        self._assert_invariants()
        return self.walker

    def state(self):
        return {"phase": self.phase, "walker": self.walker,
                "goose": self.goose, "empty_seat": self.empty_seat,
                "taps_scalar": self.taps, "chase_vector": self.chase_vector,
                "seated": sum(1 for o in self.seats.values() if o)}


# Tabvla (ordinal bank, computed — reasoning in MAGVS §V):
TABVLA = {w: weigh(w) for w in
          ("DUCK", "GOOSE", "WALKER", "RING", "SEAT", "ANCHOR", "PIRATE",
           "MAST", "CHASE", "TAP", "DANCERS", "SWAP")}
assert TABVLA["DUCK"] == 39 and TABVLA["GOOSE"] == 61
assert weigh("DUCKDUCKGOOSE") == 139
assert TABVLA["TAP"] == weigh("ARR") == 37      # tap = hinge weight
assert TABVLA["MAST"] == weigh("PARR") == 53    # mast = bound hinge
assert TABVLA["SWAP"] == TABVLA["ANCHOR"] == 59
assert TABVLA["DANCERS"] == 64                  # dancers weren't a fail

# 93 — Live, Love, and let Love, Live.
