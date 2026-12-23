#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
#  TRIUNE_TRITONAL_HEXAGRAM_TRIFOLD.PY — 27 TONES, 64x128, 27 BINS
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
#  MECHANISM: 27 = 3^3 tones: panel bases (432, 648, 972) =
#  432*1.5^panel, frame step 1.5, slot step (1, sqrt2, 2).
#  Identical generating form to scalar_vector_matrix exact_tone
#  — one form, two seats, proven equal in tests. Seed overlay:
#  8192 = 64 hexagrams x 128 codes (seed >> 7, seed & 127).
#  Register bins: 27 bins of 303 = 8181, remainder 8181..8191
#  is the 11-cell anchor remainder — 11 again, printed as
#  arithmetic. Glyph/script seats, where printed at all, use
#  Lex Stellarrvm v4 coverage (31 faces; Glagolitic 94/96 hole
#  stands) — never v3 numbers (founder follow-up, 2026-12-23).
#  This module prints no glyphs; the seat is named so no later
#  hand fills it from a stale table.
#
#  DOCTRINE — corrections marked: sealed encode_frame validated
#  neither anchor nor slot count (anchor=2 overflowed past 64
#  bits; two slots silently packed a short word), tone_exact_hz
#  let panel=-1 wrap to the 972 base and slot=-1 wrap to the
#  octave, seed_overlay took any int. All refuse fail-closed
#  here, with reasoning/proof/lift at the coordinate.
#
#  FOUR-ELEMENT CONTENT TEST:
#    Inputs:     panel/frame/slot 0..2; seed13; tone 1..27.
#    Processes:  exact Hz; overlay split; bin addressing.
#    Outputs:    Hz float; (hexagram, code); (bin, lo, hi).
#    Tolerances: Hz float64; overlay/bin integer-exact.
# ═══════════════════════════════════════════════════════════════════

import math

from .core import require_range
from .tritonal_trinity_tridecim_64 import encode as _encode_word

PANEL_BASES = (432, 648, 972)         # 432 * 1.5^panel, exact ints
SLOT_FACTORS = (1.0, math.sqrt(2.0), 2.0)
TONES = 27                            # 3^3
BIN_SIZE = 303
BIN_COVERAGE = TONES * BIN_SIZE       # 8181
ANCHOR_REMAINDER = 8192 - BIN_COVERAGE  # 11 cells, 8181..8191
LEX_COVERAGE = {"version": "Lex Stellarrvm v4", "faces": 31,
                "glagolitic_hole": "94/96",
                "note": "glyph seats use v4, never v3"}


def tone_exact_hz(panel, frame, slot):
    """Exact Hz for (panel, frame, slot), each seat 0..2."""
    panel = require_range("tone_exact_hz.panel", panel, 0, 2)
    frame = require_range("tone_exact_hz.frame", frame, 0, 2)
    slot = require_range("tone_exact_hz.slot", slot, 0, 2)
    return PANEL_BASES[panel] * (1.5 ** frame) * SLOT_FACTORS[slot]


def all_tones_hz():
    """The 27 tones in (panel, frame, slot) order, exact Hz."""
    return [tone_exact_hz(p, f, s)
            for p in range(3) for f in range(3) for s in range(3)]


def encode_frame(anchor, slots, strict_anchor_consistency=False):
    """64-bit frame, fully validated (sealed form was not)."""
    return _encode_word(anchor, slots,
                        strict_anchor_consistency=
                        strict_anchor_consistency)


def seed_overlay(seed13):
    """8192 = 64 hexagrams x 128 codes: (hexagram, code)."""
    seed13 = require_range("seed_overlay.seed13", seed13, 0, 8191)
    return seed13 >> 7, seed13 & 127


def seed_from_overlay(hexagram, code):
    """Inverse of seed_overlay (absent in the sealed module)."""
    hexagram = require_range("seed_from_overlay.hexagram",
                             hexagram, 0, 63)
    code = require_range("seed_from_overlay.code", code, 0, 127)
    return (hexagram << 7) | code


def register_bin(tone_number):
    """Tone 1..27 -> (bin_index, lo, hi) inclusive, 303 per bin."""
    tone_number = require_range("register_bin.tone_number",
                                tone_number, 1, TONES)
    b = tone_number - 1
    return b, b * BIN_SIZE, b * BIN_SIZE + BIN_SIZE - 1


def bin_of_seed(seed13):
    """Seed -> tone bin 1..27, or None in the 11-cell remainder.

    The remainder is a seat, not an error: seeds 8181..8191
    belong to no bin and house says so instead of folding them
    into bin 27.
    """
    seed13 = require_range("bin_of_seed.seed13", seed13, 0, 8191)
    if seed13 >= BIN_COVERAGE:
        return None
    return seed13 // BIN_SIZE + 1


# ── Colophon ───────────────────────────────────────────────────────
# House redo, Slice C, 2026-12-23. Sealed source read as text
# only, never executed, never modified.
# Method of Science. Aim of Religion.
# 93 — Live, Love, and let Love, Live.
