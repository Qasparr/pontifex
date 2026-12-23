#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
#  TRITONAL_TRINITY_TRIDECIM_64.PY — THE 64-BIT WORD, THREE READINGS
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
#  MECHANISM: one 64-bit word = anchor(1) + 3 slots x 21 bits;
#  each slot = index13 (0..8191, the 8192 register) over
#  intensity8 (0..255). 1 + 3*21 = 64 exact, shifts 63/42/21/0.
#  Second reading: 32 bases x 2 bits (U=00 C=01 A=10 G=11, the
#  house codon756 BASE_TO_BITS mapping entire — synergy real,
#  verified in integration.py). Third reading: RGBA16 channels.
#  Wire-compatible with the sealed form where the sealed form
#  was right; validated where it was not (see DISPOSITIONS.md).
#
#  DOCTRINE: the anchor is the thirteenth anchorage made a bit.
#  Ambiguity marked, never hidden: a seed13 index carries its
#  own bit 12 (the register gate/anchor13), so a word can state
#  anchor=0 over a slot whose seed gate is 1. The sealed form
#  never said whether that is contradiction or independence.
#  House ruling: independence by default (wire compatibility),
#  strict_anchor_consistency=True refuses the contradiction for
#  callers who seat the stricter reading. Founder's pen revises.
#
#  FOUR-ELEMENT CONTENT TEST:
#    Inputs:     anchor in {0,1}; three (index13, intensity8).
#    Processes:  pack/unpack by shifts; base and RGBA readings.
#    Outputs:    int in [0, 2^64); exact inverse on decode.
#    Tolerances: zero — integer form, round-trip exact or refuse.
# ═══════════════════════════════════════════════════════════════════

from .core import GateRefusal, require_range, require_sequence

BASES = ("U", "C", "A", "G")          # 2-bit order: U00 C01 A10 G11
BASE_TO_BITS = {"U": 0b00, "C": 0b01, "A": 0b10, "G": 0b11}
WORD_BITS = 64
SLOT_BITS = 21                        # 13 + 8
REGISTER_ENTRIES = 8192               # 2^13


def _validate_slots(seat, slots):
    slots = require_sequence(seat + ".slots", slots, 3)
    out = []
    for i, slot in enumerate(slots):
        pair = require_sequence(f"{seat}.slots[{i}]", slot, 2)
        index13 = require_range(f"{seat}.slots[{i}].index13",
                                pair[0], 0, REGISTER_ENTRIES - 1)
        intensity8 = require_range(f"{seat}.slots[{i}].intensity8",
                                   pair[1], 0, 255)
        out.append((index13, intensity8))
    return tuple(out)


def encode(anchor, slots, strict_anchor_consistency=False):
    """Pack anchor + three (index13, intensity8) slots into 64 bits.

    Reasoning rides with the seat: Root, Crossing, Return are
    slots 0, 1, 2 from the high end, so the word reads in flow
    order left to right. With strict_anchor_consistency, every
    seed's gate bit (bit 12) must equal the word anchor.
    """
    anchor = require_range("encode.anchor", anchor, 0, 1)
    slots = _validate_slots("encode", slots)
    if strict_anchor_consistency:
        for i, (index13, _intensity) in enumerate(slots):
            if (index13 >> 12) != anchor:
                raise GateRefusal(
                    f"encode.slots[{i}].index13",
                    "strict reading: seed gate bit (bit 12) must "
                    "equal the word anchor; sealed form left "
                    "this ambiguity unstated",
                    f"anchor={anchor}, seed={index13}, "
                    f"gate={index13 >> 12}",
                    "align the seed gate with the anchor, or "
                    "drop strict_anchor_consistency")
    word = anchor << 63
    for i, (index13, intensity8) in enumerate(slots):
        word |= ((index13 << 8) | intensity8) << (42 - 21 * i)
    return word


def require_word(seat, word):
    """A 64-bit word is an int in [0, 2^64); negatives refuse.

    Correction: sealed bases32/rgba16 took any int, so -1 read
    as all-G / all-65535 by shift wraparound — a silent lie.
    """
    return require_range(seat, word, 0, 2 ** 64 - 1)


def decode(word):
    """Exact inverse of encode: (anchor, [(index13, intensity8)])."""
    word = require_word("decode.word", word)
    anchor = (word >> 63) & 1
    slots = []
    for i in range(3):
        slot = (word >> (42 - 21 * i)) & ((1 << SLOT_BITS) - 1)
        slots.append((slot >> 8, slot & 255))
    return anchor, slots


def bases32(word):
    """Second reading: 32 bases, 2 bits each, high end first.

    Synergy: identical mapping to house codon756 BASE_TO_BITS;
    a 64-bit word is 10 codons + 2 bases under that reading —
    stated as arithmetic, not claimed as a codon frame (the
    756 frame is 126 codons; see integration.py).
    """
    word = require_word("bases32.word", word)
    return "".join(BASES[(word >> (62 - 2 * k)) & 3]
                   for k in range(32))


def bases32_to_word(bases):
    """Inverse of bases32; refuses any non-UCAG letter (T incl.).

    Reasoning: the register tongue is RNA-form UCAG; a DNA T is
    a different bank and must not silently fold to U.
    """
    if not isinstance(bases, str) or len(bases) != 32:
        raise GateRefusal("bases32_to_word.bases",
                          "need exactly 32 bases",
                          f"got {bases!r}",
                          "supply a 32-character UCAG string")
    word = 0
    for ch in bases:
        if ch not in BASE_TO_BITS:
            raise GateRefusal("bases32_to_word.bases",
                              "base outside UCAG bank",
                              f"got {ch!r} in {bases!r}",
                              "use U, C, A, G only")
        word = (word << 2) | BASE_TO_BITS[ch]
    return word


def rgba16(word):
    """Third reading: (R16, G16, B16, A16), high channel first."""
    word = require_word("rgba16.word", word)
    return tuple((word >> (48 - 16 * k)) & 65535 for k in range(4))


def rgba16_to_word(channels):
    """Inverse of rgba16, each channel validated 0..65535."""
    channels = require_sequence("rgba16_to_word.channels",
                                channels, 4)
    word = 0
    for i, ch in enumerate(channels):
        word = (word << 16) | require_range(
            f"rgba16_to_word.channels[{i}]", ch, 0, 65535)
    return word


# ── Colophon ───────────────────────────────────────────────────────
# House redo, Slice C, 2026-12-23. Sealed source read as text
# only, never executed, never modified.
# Method of Science. Aim of Religion.
# 93 — Live, Love, and let Love, Live.
