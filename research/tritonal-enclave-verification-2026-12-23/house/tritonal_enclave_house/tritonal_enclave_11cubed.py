#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
#  TRITONAL_ENCLAVE_11CUBED.PY — 8192 ON 11^3, THE PARTIAL STRATUM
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
#  MECHANISM: index13 = anchor(1 bit) over offset12 (4096). The
#  offset addresses strata of 11^3 = 1331 cells: q = offset //
#  1331, cell = offset % 1331, (x,y,z) base-11 digits of cell.
#  Strata per anchor: q=0,1,2 full (1331 each) and q=3 PARTIAL —
#  only 4096 - 3*1331 = 103 cells. Total 2*4096 = 8192 exact.
#
#  DOCTRINE — corrections marked, never silently copied:
#  (1) Sealed README: "11 cubed folded twelve times, anchored
#  at the thirteenth." Arithmetic: 12*1331 = 15972, not 8192;
#  8192/1331 is not an integer. The fold count is 4096/1331 =
#  3 full strata + 103/1331 per anchor. "Twelve folds" FAILS as
#  arithmetic and is not reprinted as fact; the twelve/thirteen
#  language stands as correspondence only, founder's pen.
#  (2) Reflect/rotate are PARTIAL operations: on the q=3
#  stratum most images fall outside the 103 seated cells and
#  have no index. Sealed form let cube_to_index raise a bare
#  ValueError with no coordinate. House refuses with reasoning,
#  proof (the exact address), and lift, and prints the seated
#  domain sizes so the boundary is known before it is hit.
#
#  FOUR-ELEMENT CONTENT TEST:
#    Inputs:     index 0..8191, or (anchor, q, x, y, z).
#    Processes:  divmod addressing; reflect/rotate where seated.
#    Outputs:    exact inverse pair; signed centre coordinates.
#    Tolerances: zero — integer addressing, round-trip exact.
# ═══════════════════════════════════════════════════════════════════

from .core import GateRefusal, require_range

CUBE_SIDE = 11
CUBE_CELLS = 1331                     # 11^3
OFFSET_STATES = 4096                  # 2^12
REGISTER_ENTRIES = 8192               # 2^13
# Seated cells per stratum, per anchor. Proof: 1331*3 + 103 =
# 4096. The 103 is the boundary the sealed form never printed.
STRATUM_SIZES = (1331, 1331, 1331, 103)


def index_to_cube(i):
    """8192 index -> (anchor, stratum_q, x, y, z), axes 0..10."""
    i = require_range("index_to_cube.i", i, 0, REGISTER_ENTRIES - 1)
    anchor = i >> 12
    offset = i & 4095
    q, cell = divmod(offset, CUBE_CELLS)
    x, rem = divmod(cell, 121)
    y, z = divmod(rem, 11)
    return anchor, q, x, y, z


def cube_to_index(anchor, q, x, y, z):
    """Inverse of index_to_cube; unseated addresses refuse.

    Valid iff q*1331 + cell < 4096 — i.e. q=3 seats only
    cell 0..102. The refusal names the exact address.
    """
    anchor = require_range("cube_to_index.anchor", anchor, 0, 1)
    q = require_range("cube_to_index.q", q, 0, 3)
    x = require_range("cube_to_index.x", x, 0, 10)
    y = require_range("cube_to_index.y", y, 0, 10)
    z = require_range("cube_to_index.z", z, 0, 10)
    cell = x * 121 + y * 11 + z
    offset = q * CUBE_CELLS + cell
    if offset >= OFFSET_STATES:
        raise GateRefusal(
            "cube_to_index",
            "address lies in the unseated part of stratum q=3 "
            "(only cells 0..102 of 1331 are seated there)",
            f"anchor={anchor} q={q} cell={cell} "
            f"offset={offset} >= 4096",
            "choose an address with q*1331+cell < 4096; "
            "stratum sizes are (1331, 1331, 1331, 103)")
    return anchor * OFFSET_STATES + offset


def signed(x, y, z):
    """Centre anchorage at (0,0,0): axes 0..10 -> -5..+5."""
    return tuple(require_range(f"signed.{name}", v, 0, 10) - 5
                 for name, v in zip("xyz", (x, y, z)))


def anchor_toggle(i):
    """13th anchorage: same cube address, other anchor state."""
    i = require_range("anchor_toggle.i", i, 0, REGISTER_ENTRIES - 1)
    return i ^ OFFSET_STATES


def _partial_refusal(seat, i, address):
    return GateRefusal(
        seat,
        "operation is partial on the q=3 stratum: the image "
        "address is unseated (103 of 1331 cells seated), so no "
        "index exists for it in the 8192 register",
        f"index {i} -> image address {address}",
        "apply on q in 0..2 (full strata, closed under this "
        "operation), or seat a completion of q=3 by the "
        "founder's pen — house does not invent cells")


def reflect_axis(i, axis):
    """Reflect one axis v -> 10-v. Partial on q=3; see header.

    Correction: sealed axis was unchecked — axis=3 raised
    IndexError, axis=-1 silently reflected z. House validates.
    Chirality reading remains HELD, as sealed.
    """
    i = require_range("reflect_axis.i", i, 0, REGISTER_ENTRIES - 1)
    axis = require_range("reflect_axis.axis", axis, 0, 2)
    a, q, x, y, z = index_to_cube(i)
    c = [x, y, z]
    c[axis] = 10 - c[axis]
    try:
        return cube_to_index(a, q, *c)
    except GateRefusal:
        raise _partial_refusal("reflect_axis", i, (a, q, *c))


def rotate_axes(i):
    """Tritonal slot rotation (x,y,z) -> (z,x,y). Partial on q=3."""
    i = require_range("rotate_axes.i", i, 0, REGISTER_ENTRIES - 1)
    a, q, x, y, z = index_to_cube(i)
    try:
        return cube_to_index(a, q, z, x, y)
    except GateRefusal:
        raise _partial_refusal("rotate_axes", i, (a, q, z, x, y))


def seated_domain_counts():
    """Measured domain sizes, recomputed from the formulas.

    Returns counts by brute enumeration of all 8192 indices —
    proof by exhaustion at this scale, not by assertion.
    """
    strata = [0, 0, 0, 0]
    reflect_ok = rotate_ok = 0
    for i in range(REGISTER_ENTRIES):
        strata[index_to_cube(i)[1]] += 1
        try:
            reflect_axis(i, 0)
            reflect_ok += 1
        except GateRefusal:
            pass
        try:
            rotate_axes(i)
            rotate_ok += 1
        except GateRefusal:
            pass
    return {"register_entries": REGISTER_ENTRIES,
            "cube_cells": CUBE_CELLS,
            "stratum_sizes_both_anchors": tuple(strata),
            "stratum_sizes_per_anchor": STRATUM_SIZES,
            "reflect_axis0_seated": reflect_ok,
            "rotate_axes_seated": rotate_ok,
            "fold_arithmetic": "4096 = 3*1331 + 103 per anchor; "
                               "12*1331 = 15972 != 8192"}


# ── Colophon ───────────────────────────────────────────────────────
# House redo, Slice C, 2026-12-23. Sealed source read as text
# only, never executed, never modified.
# Method of Science. Aim of Religion.
# 93 — Live, Love, and let Love, Live.
