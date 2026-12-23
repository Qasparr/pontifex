#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
#  SCALAR_VECTOR_MATRIX_ENCLAVE.PY — SCALAR, VECTOR, RANK-ONE MATRIX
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
#  MECHANISM: Scalar = (seed13, intensity8), one register seat
#  with a magnitude. Vector = anchor + Root/Crossing/Return
#  scalars = the 64-bit word. Matrix: exact_tone(panel, frame,
#  slot) = 432 * 1.5^(panel+frame) * sqrt(2)^slot, so the 3x3
#  frame-by-slot matrix is the outer product of
#  [432*1.5^(panel+f)]_f and [sqrt(2)^s]_s — rank one exact,
#  proven by cross-products in rank_one_residual(), not asserted.
#  432 Hz is Engine/Tritonal Master (pen seat 6B); slot 1 of
#  panel 0 frame 0 is 432*sqrt2 = 610.94, the 611 station of
#  house resonance tritonal_enclave — synergy real, wired in
#  integration.py. No efficacy is claimed for any frequency.
#
#  DOCTRINE: corrections to the sealed form, marked — (1) sealed
#  panel_seed_matrix returned rounded Hertz under the name
#  "seed": a frequency is not a register seed. House names it
#  panel_tone_matrix_hz_rounded and keeps the exact matrix
#  beside it. (2) Sealed scale_intensity silently clamped
#  negative/NaN/inf factors; house refuses non-finite and
#  negative k, saturates only at the stated 0..255 rails, and
#  offers scale_intensity_exact which refuses saturation.
#  Rounding is round-half-even (Python round), printed here so
#  no reader mistakes it for round-half-up.
#
#  FOUR-ELEMENT CONTENT TEST:
#    Inputs:     seed13/intensity8; panel/frame/slot in 0..2.
#    Processes:  pack, scale, exact tone, transpose, rank proof.
#    Outputs:    Scalar/Vector/word; Hz floats; residual float.
#    Tolerances: rank-one residual < 1e-9 relative; Hz exact to
#                float64 (irrational sqrt2 — tolerance stated,
#                never dressed as exactness).
# ═══════════════════════════════════════════════════════════════════

import math
from dataclasses import dataclass

from .core import (GateRefusal, require_finite_number, require_range,
                   require_sequence)
from .tritonal_trinity_tridecim_64 import decode as _decode_word
from .tritonal_trinity_tridecim_64 import encode as _encode_word

ROOT_HZ = 432.0        # Engine/Tritonal Master, pen seat 6B
FIFTH = 1.5            # panel/frame step: 432, 648, 972, ...
TRITONE = math.sqrt(2.0)  # slot step: 1, sqrt2, 2 (600 cents)


@dataclass(frozen=True)
class Scalar:
    """One register seat with magnitude: seed13 + intensity8."""
    seed13: int
    intensity8: int

    def __post_init__(self):
        require_range("Scalar.seed13", self.seed13, 0, 8191)
        require_range("Scalar.intensity8", self.intensity8, 0, 255)

    def scale_intensity(self, k):
        """Scale intensity by finite k >= 0, saturating at rails.

        Seed identity unchanged (scalar operation). Saturation
        is stated, not silent: use scale_intensity_exact to
        refuse it. k < 0 refuses — a negative magnitude is a
        different operation (inversion), not a scale.
        """
        k = require_finite_number("Scalar.scale_intensity.k", k)
        if k < 0:
            raise GateRefusal(
                "Scalar.scale_intensity.k",
                "negative factor is inversion, not scaling; "
                "sealed form clamped it to 0 without a word",
                f"got k={k}",
                "supply k >= 0, or seat an inversion operation "
                "by name")
        return Scalar(self.seed13,
                      max(0, min(255, round(self.intensity8 * k))))

    def scale_intensity_exact(self, k):
        """Scale, refusing any result outside 0..255."""
        k = require_finite_number(
            "Scalar.scale_intensity_exact.k", k)
        if k < 0:
            raise GateRefusal("Scalar.scale_intensity_exact.k",
                              "negative factor refused",
                              f"got k={k}", "supply k >= 0")
        value = round(self.intensity8 * k)
        if not 0 <= value <= 255:
            raise GateRefusal(
                "Scalar.scale_intensity_exact",
                "exact scaling would saturate the 8-bit seat",
                f"{self.intensity8} * {k} rounds to {value}",
                "use scale_intensity for stated saturation, "
                "or choose k within the rails")
        return Scalar(self.seed13, value)


@dataclass(frozen=True)
class Vector:
    """Tritonal vector: anchor + Root, Crossing, Return scalars."""
    anchor: int
    slots: tuple

    def __post_init__(self):
        require_range("Vector.anchor", self.anchor, 0, 1)
        slots = require_sequence("Vector.slots", self.slots, 3)
        for i, s in enumerate(slots):
            if not isinstance(s, Scalar):
                raise GateRefusal(
                    f"Vector.slots[{i}]",
                    "slot must be a Scalar; sealed form accepted "
                    "any object with seed13/intensity8 attributes",
                    f"got {type(s).__name__}",
                    "supply Scalar(seed13, intensity8)")
        object.__setattr__(self, "slots", tuple(slots))

    def encode64(self):
        return _encode_word(
            self.anchor,
            [(s.seed13, s.intensity8) for s in self.slots])

    @classmethod
    def decode64(cls, word):
        anchor, slots = _decode_word(word)
        return cls(anchor, tuple(Scalar(a, b) for a, b in slots))


def exact_tone(panel, frame, slot):
    """432 * 1.5^(panel+frame) * sqrt2^slot Hz, seats 0..2 each.

    Correction: sealed form validated nothing — panel=99 or
    slot=-1 computed a number anyway. House refuses off-seat.
    """
    panel = require_range("exact_tone.panel", panel, 0, 2)
    frame = require_range("exact_tone.frame", frame, 0, 2)
    slot = require_range("exact_tone.slot", slot, 0, 2)
    # Slot factors seated exact (1, sqrt2, 2), never TRITONE**slot:
    # float64 sqrt2**2 = 2.0000000000000004, which put the octave
    # at 864.0000000000002 Hz — measured by this package's court,
    # 2026-12-23. The octave is exact or it is not seated.
    return ROOT_HZ * (FIFTH ** (panel + frame)) \
        * (1.0, TRITONE, 2.0)[slot]


def panel_tone_matrix_exact(panel):
    """3x3 exact Hz matrix, rows frame, columns slot."""
    panel = require_range("panel_tone_matrix_exact.panel",
                          panel, 0, 2)
    return [[exact_tone(panel, f, s) for s in range(3)]
            for f in range(3)]


def panel_tone_matrix_hz_rounded(panel):
    """Rounded-Hz matrix (sealed 'panel_seed_matrix', renamed).

    Reasoning: the entries are Hertz, not register seeds; the
    sealed name conflated the banks. Values unchanged.
    """
    return [[round(v) for v in row]
            for row in panel_tone_matrix_exact(panel)]


def rank_one_residual(matrix):
    """Max |M[i][j]*M[0][0] - M[i][0]*M[0][j]| over the matrix.

    MECHANISM: rank one iff every such cross-product vanishes.
    Returns the residual so the claim carries its measurement.
    """
    rows = _require_rectangular("rank_one_residual.matrix", matrix)
    worst = 0.0
    for i in range(len(rows)):
        for j in range(len(rows[0])):
            worst = max(worst, abs(rows[i][j] * rows[0][0]
                                   - rows[i][0] * rows[0][j]))
    return worst


def _require_rectangular(seat, matrix):
    if isinstance(matrix, (str, bytes)) or not hasattr(matrix,
                                                       "__len__"):
        raise GateRefusal(seat, "matrix must be a sequence of rows",
                          f"got {type(matrix).__name__}",
                          "supply a list of equal-length rows")
    rows = [require_sequence(f"{seat}[{i}]", row, len(row))
            if hasattr(row, "__len__") and not isinstance(
                row, (str, bytes)) else (_ for _ in ()).throw(
                GateRefusal(f"{seat}[{i}]", "row must be a sequence",
                            f"got {type(row).__name__}",
                            "supply equal-length rows"))
            for i, row in enumerate(matrix)]
    if not rows or not rows[0]:
        raise GateRefusal(seat, "matrix must be non-empty",
                          f"got {len(rows)} rows",
                          "supply at least one non-empty row")
    width = len(rows[0])
    for i, row in enumerate(rows):
        if len(row) != width:
            raise GateRefusal(
                seat,
                "ragged matrix refused; sealed transpose "
                "silently truncated to the shortest row (zip)",
                f"row 0 width {width}, row {i} width {len(row)}",
                "supply a rectangular matrix")
        for j, v in enumerate(row):
            require_finite_number(f"{seat}[{i}][{j}]", v)
    return rows


def transpose(matrix):
    """Transpose of a rectangular numeric matrix; ragged refuses."""
    rows = _require_rectangular("transpose.matrix", matrix)
    return [list(col) for col in zip(*rows)]


# ── Colophon ───────────────────────────────────────────────────────
# House redo, Slice C, 2026-12-23. Sealed source read as text
# only, never executed, never modified.
# Method of Science. Aim of Religion.
# 93 — Live, Love, and let Love, Live.
