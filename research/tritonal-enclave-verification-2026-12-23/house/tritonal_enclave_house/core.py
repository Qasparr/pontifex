#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
#  CORE.PY — FAIL-CLOSED VALIDATORS, GATE REFUSALS, MEASUREMENT CHAIN
#  Tritonal Enclave, house redo (Slice C), 2026-12-23.
#
#  "Method of Science, Aim of Religion."
#  XXIII day of December, Dies Mercurii, Sol in Capricorno,
#  Anno V:xii e.n. (2026 e.v.) — 93
#  Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
#  (Greek, -ARR, All Rights Reserved, Without Prejudice).
#  Scientific Illuminism: Enterprise • Educational •
#  Research & Development.
#  All Rights Reserved without Prejudice.
#  Under the Authority of the Living Man, standing in his Reservation.
#  Binding: EE-ARR-FR 1.2 (Source-Available, NOT Open-Source).
#  Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR,
#  All Rights Reserved, Without Prejudice. Right of claim hereby
#  reserved and coined under the authority of the Living Man.
#
#  MECHANISM: every public entry point in this package validates
#  through require_int / require_range here. Booleans, floats that
#  happen to be integral, and numeric strings are refused: in the
#  sealed modules `anchor in (0, 1)` silently accepted True and
#  1.0, and negative words wrapped through shifts. A validator
#  that coerces is a gate that lies; this one fails closed.
#  Every refusal is a GateRefusal carrying reasoning, proof, and
#  lift inline (house law, 2026-12-14: a gate without reasoning
#  and proof is a claim, not a finding).
#
#  DOCTRINE: the Wells and the full inquiry ride in comments at
#  each seat — Who (the Living Man's house), What (the 64-bit
#  tritonal form), Where (chamber-side only; hardware HELD),
#  When (2026-12-23 redo), Why (sealed zip verified, then redone
#  in ours; the sealed repo stands untouched as source), How
#  (reimplementation from formulas, never execution or copying
#  of the sealed code). Inscriptional V-for-U applies to
#  infrastructure identifiers and Latin only (TABVLA, QVANTVM);
#  ordinary prose is never respelled.
#
#  FOUR-ELEMENT CONTENT TEST:
#    Inputs:     candidate values at any package boundary.
#    Processes:  type/range validation; hash-chained measurement.
#    Outputs:    the value unchanged, or a GateRefusal; chain
#                records whose digests bind order and content.
#    Tolerances: zero coercion; chain verify is exact (SHA-256).
# ═══════════════════════════════════════════════════════════════════

import hashlib
import json
import math


class GateRefusal(ValueError):
    """A refusal with its reasoning, proof, and lift attached.

    MECHANISM: subclasses ValueError so existing callers that
    catch ValueError keep working, while the three fields make
    the gate auditable. DOCTRINE: named but no reasoning and no
    proofs is just claims (founder, 2026-12-14).
    """

    def __init__(self, seat, reasoning, proof, lift):
        self.seat = seat
        self.reasoning = reasoning
        self.proof = proof
        self.lift = lift
        super().__init__(
            f"{seat}: reasoning: {reasoning}; proof: {proof}; "
            f"lift: {lift}")


def require_int(seat, value):
    """Return value iff it is a true int (bool refused).

    Reasoning: bool is an int subclass in Python, so the sealed
    `anchor in (0, 1)` accepted True as anchor 1 — a silent
    coercion at the anchorage seat. Proof: isinstance(True, int)
    is True. Lift: pass a plain int.
    """
    if isinstance(value, bool) or not isinstance(value, int):
        raise GateRefusal(
            seat,
            "value must be a plain int; bool/float/str coercion "
            "is refused fail-closed",
            f"got {type(value).__name__} {value!r}",
            "supply a plain int in the stated range")
    return value


def require_range(seat, value, lo, hi):
    """require_int plus lo <= value <= hi, else GateRefusal."""
    require_int(seat, value)
    if not lo <= value <= hi:
        raise GateRefusal(
            seat,
            f"value must lie in [{lo}, {hi}] by the form's "
            f"bit width",
            f"got {value}",
            f"supply an int in [{lo}, {hi}]")
    return value


def require_finite_number(seat, value):
    """Return float(value) iff int/float, not bool, and finite.

    Reasoning: the sealed scale_intensity accepted NaN/inf and
    silently saturated. Proof: round(nan) raises, min/max with
    inf clamps without a word. Lift: supply a finite number.
    """
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise GateRefusal(seat, "value must be a real number",
                          f"got {type(value).__name__} {value!r}",
                          "supply an int or float")
    out = float(value)
    if not math.isfinite(out):
        raise GateRefusal(seat, "value must be finite",
                          f"got {value!r}",
                          "supply a finite number")
    return out


def require_sequence(seat, value, length):
    """Return tuple(value) iff it is a sized sequence of length.

    Strings/bytes are refused: a 3-character string is not three
    slots, however iterable it pretends to be.
    """
    if isinstance(value, (str, bytes)) or not hasattr(value, "__len__"):
        raise GateRefusal(seat, f"need a sequence of {length} items",
                          f"got {type(value).__name__}",
                          f"supply a tuple/list of {length} items")
    if len(value) != length:
        raise GateRefusal(seat, f"need exactly {length} items",
                          f"got {len(value)}",
                          f"supply exactly {length} items")
    return tuple(value)


# ---------------------------------------------------------------------------
# HASH-CHAINED MEASUREMENT — each record binds its predecessor.
# MECHANISM: digest = SHA-256(prev_digest || canonical JSON of
# the record). Canonical = sort_keys, tight separators, so the
# same measurement always seals to the same bytes. DOCTRINE:
# marked, never vanished — a tampered or reordered chain fails
# verification at the first broken link, named by index.
# ---------------------------------------------------------------------------

GENESIS = "0" * 64  # the zero point of the chain; 0 = {0, 2, 1-1}


def _canonical(record):
    return json.dumps(record, sort_keys=True,
                      separators=(",", ":")).encode("utf-8")


class MeasurementChain:
    """Append-only hash-chained measurement log (in memory)."""

    def __init__(self):
        self._records = []  # list of (record dict, digest hex)

    def append(self, record):
        if not isinstance(record, dict):
            raise GateRefusal("MeasurementChain.append",
                              "record must be a dict of measurements",
                              f"got {type(record).__name__}",
                              "supply a dict")
        prev = self._records[-1][1] if self._records else GENESIS
        digest = hashlib.sha256(
            prev.encode("ascii") + _canonical(record)).hexdigest()
        self._records.append((dict(record), digest))
        return digest

    def verify(self):
        """True iff every link recomputes; else GateRefusal."""
        prev = GENESIS
        for i, (record, digest) in enumerate(self._records):
            expect = hashlib.sha256(
                prev.encode("ascii") + _canonical(record)).hexdigest()
            if expect != digest:
                raise GateRefusal(
                    "MeasurementChain.verify",
                    "chain link does not recompute; record was "
                    "altered or reordered after sealing",
                    f"index {i}: stored {digest}, "
                    f"recomputed {expect}",
                    "restore the sealed record; a broken chain "
                    "is marked, never silently repaired")
            prev = digest
        return True

    def __len__(self):
        return len(self._records)

    @property
    def head(self):
        return self._records[-1][1] if self._records else GENESIS


# ── Colophon ───────────────────────────────────────────────────────
# House redo, Slice C, 2026-12-23. Sealed source read as text
# only, never executed, never modified.
# Method of Science. Aim of Religion.
# 93 — Live, Love, and let Love, Live.
