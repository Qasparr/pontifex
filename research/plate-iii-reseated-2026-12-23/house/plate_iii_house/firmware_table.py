#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
#  FIRMWARE_TABLE.PY — 8192×8B ENTRY TABLE + COLOVR16 SEAT, BUILT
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
#  MECHANISM: the firmware header seats enclave_entry_t
#  {seed13, cell11, stratum2, intensity8, colovr16} = 8 bytes,
#  8192 entries = 64 KiB — but colovr16's packing was printed
#  only as "R4|G5|B4 + pad", pad seat undefined, and no table
#  was ever generated. House definition, printed as such:
#  colovr16 = index13 << 3 (R4|G5|B4 in bits 15..3, pad 000),
#  because index13 IS R4|G5|B4 — no second encoding invented.
#  intensity8 default 255 (full) is a HOUSE default seat,
#  revisable by founder pen; cell11/stratum2 derive from the
#  11³ addressing (q=3 seats 103 cells, counted). The C header
#  generated here carries _Static_assert proofs and is compiled
#  + run against the Python table in tests (chamber-side only).
#
#  DOCTRINE: chamber-built ≠ handset-applicable. Locked
#  SM-S166V refused by construction; hardware claims HELD
#  until measured on a named unlocked test unit (SM-A166B/E/M).
#  Generating a table seats arithmetic, not a device.
#
#  FOUR-ELEMENT: Inputs none (formula). Processes entry build,
#  C emission. Outputs 8192 entries / header text / audit.
#  Tolerances zero — C and Python tables compared entire.
# ═══════════════════════════════════════════════════════════════════
from .colovr_ops import index_to_cube
from .register_full import ENTRIES, _index

ENTRY_BYTES = 8
TABLE_BYTES = ENTRIES * ENTRY_BYTES          # 65536 = 64 KiB
DEFAULT_INTENSITY8 = 255                     # house default seat


def entry(i, intensity8=DEFAULT_INTENSITY8):
    """One enclave_entry_t row by formula."""
    i = _index(i)
    if isinstance(intensity8, bool) or not isinstance(intensity8, int) \
            or not 0 <= intensity8 <= 255:
        raise ValueError(f"intensity8 seat 0..255, got {intensity8!r}")
    _anchor, q, x, y, z = index_to_cube(i)
    return {"seed13": i, "cell11": x * 121 + y * 11 + z,
            "stratum2": q, "intensity8": intensity8,
            "colovr16": i << 3}


def build_table():
    return [entry(i) for i in range(ENTRIES)]


def table_audit():
    t = build_table()
    return {
        "entries": len(t), "entry_bytes": ENTRY_BYTES,
        "table_bytes": TABLE_BYTES,
        "colovr16_unique": len({e["colovr16"] for e in t}),
        "colovr16_pad_bits_always_zero": all(
            e["colovr16"] & 0b111 == 0 for e in t),
        "cell11_max": max(e["cell11"] for e in t),
        "stratum_counts": [sum(1 for e in t if e["stratum2"] == q)
                           for q in range(4)],
    }


_C_HEAD = """/* ═══════════════════════════════════════════════════════════════
 * ENCLAVE_REGISTER_TABLE.H — GENERATED, DO NOT HAND-EDIT
 * Plate III reseated reattempt (Slice B), 2026-12-23. 93
 * Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
 * (Greek, -ARR, All Rights Reserved, Without Prejudice).
 * Scientific Illuminism: Enterprise - Educational - R&D.
 * All Rights Reserved without Prejudice.
 * Under the Authority of the Living Man, standing in his Reservation.
 * Binding: EE-ARR-FR 1.2 (Source-Available, NOT Open-Source).
 * MECHANISM: 8192 entries x 8 B = 64 KiB. colovr16 = seed13<<3
 * (R4|G5|B4 in bits 15..3, pad 000) — house definition, printed.
 * intensity8=255 house default. Chamber-built; SM-S166V refused
 * by construction; hardware HELD until measured on test unit.
 * Method of Science. Aim of Religion. 93 - Live, Love, and let Love, Live.
 * ═══════════════════════════════════════════════════════════════ */
#ifndef ENCLAVE_REGISTER_TABLE_H
#define ENCLAVE_REGISTER_TABLE_H
#include <stdint.h>
typedef struct {
    uint16_t seed13; uint16_t cell11;
    uint8_t stratum2; uint8_t intensity8; uint16_t colovr16;
} enclave_entry_t;
_Static_assert(sizeof(enclave_entry_t) == 8u, "entry is 8 bytes");
static const enclave_entry_t ENCLAVE_REGISTER_TABLE[8192] = {
"""


def emit_c_header():
    """Deterministic C header text for the full table."""
    lines = [_C_HEAD]
    for e in build_table():
        lines.append(
            "    {%du, %du, %du, %du, %du},"
            % (e["seed13"], e["cell11"], e["stratum2"],
               e["intensity8"], e["colovr16"]))
    lines.append("};")
    lines.append(
        "_Static_assert(sizeof(ENCLAVE_REGISTER_TABLE) == 65536u,"
        ' "8192 x 8 B = 64 KiB");')
    lines.append("#endif /* ENCLAVE_REGISTER_TABLE_H */")
    lines.append("/* Colophon: generated by firmware_table.py, "
                 "Slice B 2026-12-23. */")
    return "\n".join(lines) + "\n"


# Colophon: Slice B reattempt 2026-12-23; sealed repo untouched.
# Method of Science. Aim of Religion. 93 — Live, Love, and let Love, Live.
