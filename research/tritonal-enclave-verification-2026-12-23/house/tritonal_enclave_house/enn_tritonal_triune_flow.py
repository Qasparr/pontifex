#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
#  ENN_TRITONAL_TRIUNE_FLOW.PY — NINE TONES, THREE FRAMES, ONE WORD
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
#  MECHANISM: two packings of the nine tones. (a) Flow192: three
#  64-bit frames (tritonal_trinity_tridecim_64 form), 192 bits.
#  (b) Packed64: anchor(1) + nine 7-bit codes, each
#  [pitch4|octave2|quality1]; 1 + 9*7 = 64 exact, shifts
#  56,49,...,0. Pitch is a 4-bit seat (0..15): the sealed form
#  never named the 16 pitch classes, so house prints the seat
#  as a number and claims no note names for it — naming is the
#  founder's pen, NOT-SEATED here.
#
#  DOCTRINE: Enn is the flow seat — three frames in procession,
#  Root/Crossing/Return at frame scale as at slot scale. The
#  sealed module had encode without decode for the frame/flow;
#  a form that cannot be read back is a claim, not an
#  instrument. House adds both inverses, exact.
#
#  FOUR-ELEMENT CONTENT TEST:
#    Inputs:     frames (anchor, 3 slots); or 9 tone codes.
#    Processes:  pack/unpack by shifts, validated at every seat.
#    Outputs:    3 words (flow) or 1 word (packed); exact inverse.
#    Tolerances: zero — integer form, round-trip exact or refuse.
# ═══════════════════════════════════════════════════════════════════

from .core import require_range, require_sequence
from .tritonal_trinity_tridecim_64 import decode as _decode_word
from .tritonal_trinity_tridecim_64 import encode as _encode_word
from .tritonal_trinity_tridecim_64 import require_word

TONES = 9
TONE_CODE_BITS = 7                    # pitch4 + octave2 + quality1


def encode_frame(anchor, slots, strict_anchor_consistency=False):
    """One tritonal frame: the 64-bit word of the tridecim form."""
    return _encode_word(anchor, slots,
                        strict_anchor_consistency=
                        strict_anchor_consistency)


def decode_frame(word):
    """Inverse of encode_frame (absent in the sealed module)."""
    return _decode_word(word)


def encode_flow192(frames):
    """Three frames in flow -> list of three 64-bit words."""
    frames = require_sequence("encode_flow192.frames", frames, 3)
    words = []
    for i, frame in enumerate(frames):
        pair = require_sequence(f"encode_flow192.frames[{i}]",
                                frame, 2)
        words.append(_encode_word(pair[0], pair[1]))
    return words


def decode_flow192(words):
    """Inverse of encode_flow192 (absent in the sealed module)."""
    words = require_sequence("decode_flow192.words", words, 3)
    return [_decode_word(w) for w in words]


def _validate_tone_code(seat, code):
    pitch, octave, quality = require_sequence(seat, code, 3)
    return (require_range(seat + ".pitch", pitch, 0, 15),
            require_range(seat + ".octave", octave, 0, 3),
            require_range(seat + ".quality", quality, 0, 1))


def encode_packed64(anchor, tone_codes):
    """One word: anchor1 + nine 7-bit [pitch4|octave2|quality1]."""
    anchor = require_range("encode_packed64.anchor", anchor, 0, 1)
    tone_codes = require_sequence("encode_packed64.tone_codes",
                                  tone_codes, TONES)
    word = anchor << 63
    for i, code in enumerate(tone_codes):
        pitch, octave, quality = _validate_tone_code(
            f"encode_packed64.tone_codes[{i}]", code)
        word |= ((pitch << 3) | (octave << 1) | quality) \
            << (56 - 7 * i)
    return word


def decode_packed64(word):
    """Inverse of encode_packed64; word range validated.

    Correction: sealed decode_packed64 accepted any int, so a
    negative or over-wide word decoded by wraparound.
    """
    word = require_word("decode_packed64.word", word)
    anchor = (word >> 63) & 1
    codes = []
    for i in range(TONES):
        c = (word >> (56 - 7 * i)) & 127
        codes.append((c >> 3, (c >> 1) & 3, c & 1))
    return anchor, codes


# ── Colophon ───────────────────────────────────────────────────────
# House redo, Slice C, 2026-12-23. Sealed source read as text
# only, never executed, never modified.
# Method of Science. Aim of Religion.
# 93 — Live, Love, and let Love, Live.
