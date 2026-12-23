#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
#  COLOVR_OPS.PY — TOTAL COLOUR OPS vs PARTIAL CUBE OPS, MEASURED
#  Plate III reseated reattempt (Slice B), 2026-12-23.
#
#  "Method of Science, Aim of Religion."
#  XXIII day of December, Dies Mercurii, Sol in Capricorno,
#  Anno V:xii e.n. (2026 e.v.) — 93
#  Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
#  (Greek, -ARR, All Rights Reserved, Without Prejudice).
#  Scientific Illuminism: Enterprise • Educational • Research & Development.
#  All Rights Reserved without Prejudice.
#  Under the Authority of the Living Man, standing in his Reservation.
#  Binding: EE-ARR-FR 1.2 (Source-Available, NOT Open-Source).
#  Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR,
#  All Rights Reserved, Without Prejudice. Right of claim hereby
#  reserved and coined under the authority of the Living Man.
#
#  MECHANISM: the register IS a colour cube R4×G5×B4, so colour
#  operations that respect channel widths are TOTAL permutations
#  of all 8192: invert (15-r,31-g,15-b), gate toggle (i^4096,
#  the R4 top bit), R↔B swap (both 4-bit), channel rotations
#  within G5. The 11³ cube ops are a different geometry:
#  reflect/rotate are PARTIAL (Slice A row 18: reflect raises
#  206/8192, rotate 186/8192) because the q=3 remainder stratum
#  seats only 103 of 1331 cells — the image falls off the
#  register. This module seats both facts in code and counts
#  them; it does NOT invent a wrap/clamp law for the remainder.
#  That law is a founder-pen seat (wrap vs clamp vs documented
#  partiality); documented partiality is the standing form.
#
#  DOCTRINE: axis reflection/rotation MEANINGS stay HELD
#  (Slice B court #3/#5). A permutation existing is arithmetic;
#  what it signifies is correspondence, and correspondence does
#  not seat itself. G5 cannot swap with R4/B4 (32≠16) — the
#  asymmetry is printed, not papered over: green is the deep
#  channel, as on the reseated plate's G5-32 bar.
#
#  FOUR-ELEMENT: Inputs index / axis. Processes channel algebra
#  + 11³ addressing. Outputs permuted index / counts.
#  Tolerances zero — totality proven by enumeration.
# ═══════════════════════════════════════════════════════════════════
from .register_full import ENTRIES, channels, _index

STRATUM_SIZES = (1331, 1331, 1331, 103)   # per anchor; q=3 partial


def _pack(r4, g5, b4):
    return (r4 << 9) | (g5 << 4) | b4


def invert(i):
    """Colour-cube point reflection; total involution, no fixed
    point (centre seats between cells: 7.5/15.5/7.5)."""
    r4, g5, b4 = channels(_index(i))
    return _pack(15 - r4, 31 - g5, 15 - b4)


def gate_toggle(i):
    """Anchor toggle = R4 top bit; total involution."""
    return _index(i) ^ 4096


def swap_rb(i):
    """R4↔B4 swap (equal widths); total involution. G5 has no
    equal-width partner — no G swap exists, by arithmetic."""
    r4, g5, b4 = channels(_index(i))
    return _pack(b4, g5, r4)


def rotate_g5(i, steps=1):
    """Cyclic G5 rotation mod 32; total, order 32/gcd(steps,32)."""
    if isinstance(steps, bool) or not isinstance(steps, int):
        raise ValueError(f"steps seat plain int, got {steps!r}")
    r4, g5, b4 = channels(_index(i))
    return _pack(r4, (g5 + steps) % 32, b4)


def index_to_cube(i):
    """(anchor,q,x,y,z): anchor=bit12, offset=i&4095,
    (q,cell)=divmod(offset,1331), cell=x·121+y·11+z."""
    i = _index(i)
    q, cell = divmod(i & 4095, 1331)
    x, rem = divmod(cell, 121)
    y, z = divmod(rem, 11)
    return i >> 12, q, x, y, z


def cube_to_index(anchor, q, x, y, z):
    """Inverse, fail-closed: q=3 seats cells 0..102 only;
    anything past the remainder names no register entry."""
    for name, v, hi in (("anchor", anchor, 1), ("q", q, 3),
                        ("x", x, 10), ("y", y, 10), ("z", z, 10)):
        if isinstance(v, bool) or not isinstance(v, int) \
                or not 0 <= v <= hi:
            raise ValueError(f"{name} seat 0..{hi}, got {v!r}")
    offset = q * 1331 + x * 121 + y * 11 + z
    if offset >= 4096:
        raise ValueError(
            f"q=3 remainder boundary: offset {offset} >= 4096 "
            "names no entry (103/1331 cells seated)")
    return (anchor << 12) | offset


def cube_reflect(i, axis):
    """Reflect one cube axis (v -> 10-v). PARTIAL by geometry:
    raises on the q=3 remainder images — counted, not hidden."""
    if axis not in (0, 1, 2) or isinstance(axis, bool):
        raise ValueError(f"axis seat 0..2, got {axis!r}")
    anchor, q, x, y, z = index_to_cube(i)
    v = [x, y, z]
    v[axis] = 10 - v[axis]
    return cube_to_index(anchor, q, *v)


def cube_rotate(i):
    """Cycle cube axes (x,y,z)->(z,x,y). PARTIAL, same boundary."""
    anchor, q, x, y, z = index_to_cube(i)
    return cube_to_index(anchor, q, z, x, y)


def ops_audit():
    """Enumerate totality/partiality; never assert either."""
    def seated(fn):
        n = 0
        for i in range(ENTRIES):
            try:
                fn(i)
                n += 1
            except ValueError:
                pass
        return n
    return {
        "invert_seated": seated(invert),
        "invert_involution_failures": sum(
            1 for i in range(ENTRIES) if invert(invert(i)) != i),
        "invert_fixed_points": sum(
            1 for i in range(ENTRIES) if invert(i) == i),
        "gate_toggle_seated": seated(gate_toggle),
        "swap_rb_seated": seated(swap_rb),
        "swap_rb_fixed_points": sum(
            1 for i in range(ENTRIES) if swap_rb(i) == i),
        "rotate_g5_seated": seated(lambda i: rotate_g5(i, 1)),
        "cube_roundtrip_failures": sum(
            1 for i in range(ENTRIES)
            if cube_to_index(*index_to_cube(i)) != i),
        "cube_reflect_seated": [seated(lambda i, a=a: cube_reflect(i, a))
                                for a in (0, 1, 2)],
        "cube_rotate_seated": seated(cube_rotate),
        "stratum_sizes_per_anchor": STRATUM_SIZES,
    }


# Colophon: Slice B reattempt 2026-12-23; sealed repo untouched.
# Method of Science. Aim of Religion. 93 — Live, Love, and let Love, Live.
