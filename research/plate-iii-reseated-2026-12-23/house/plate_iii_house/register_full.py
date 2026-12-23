#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
#  REGISTER_FULL.PY — 8192 CODONS-COLOVRS REGISTER, EVERY COLUMN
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
#  MECHANISM: one 13-bit index carries every seat at once —
#  gate1 + six UCAG bases (2 bit each, U00 C01 A10 G11) in the
#  low 12 bits, and by the SAME bits R4|G5|B4 (16×32×16=8192
#  colours, bijective). 8-bit channels: R4/B4 ×17 (255/15 exact),
#  G5 round(g·255/31); 16-bit: ×4369 (65535/15), round(g·65535/31).
#  Layout seat, absent from the sealed CSV (Slice A data audit:
#  "asserted, not encoded"), is encoded here: row=i//128,
#  col=i%128, 128 wide × 64 tall, row-major 0..8191.
#  256-bit seats: sparse i<<243; structured
#  [index13|R16|G16|B16|000]×4; fingerprint
#  SHA256("gate:codon:index") — the latter two were NOT-SEATED
#  in the house redo (DISPOSITIONS #16, "no formula in sealed
#  src") but Slice A's data audit recovered both formulas from
#  the sealed CSV entire (8192/8192 rows), so they are seated
#  here as RECOVERED, not invented, and proven by enumeration.
#
#  DOCTRINE: "codon" here is the 6-base register entry, NOT the
#  house triplet codon (756/963 seats stand separate). Colour
#  correspondence names remain HELD — arithmetic seats, meaning
#  does not seat itself. Sealed repo untouched, read as text.
#
#  FOUR-ELEMENT: Inputs index 0..8191. Processes formula only,
#  nothing copied. Outputs full row dict / audit counts.
#  Tolerances zero — every count enumerated over all 8192.
# ═══════════════════════════════════════════════════════════════════
import hashlib

BASES = "UCAG"                      # U=00 C=01 A=10 G=11, locked
ENTRIES, WIDTH, HEIGHT = 8192, 128, 64
T13_DIGITS = "0123456789ABC"        # base-13 digits, A/B/C system


def _index(i):
    # MECHANISM: fail-closed; bool/float/str are not index seats.
    if isinstance(i, bool) or not isinstance(i, int) \
            or not 0 <= i < ENTRIES:
        raise ValueError(f"index seat 0..8191, got {i!r}")
    return i


def index_to_codon(i):
    """6-base UCAG string from low 12 bits (gate is bit 12)."""
    i = _index(i)
    return "".join(BASES[(i >> (10 - 2 * k)) & 3] for k in range(6))


def codon_to_index(codon, gate=0):
    """Inverse; gate explicit — codon alone is only 4096-wide."""
    if isinstance(gate, bool) or gate not in (0, 1):
        raise ValueError(f"gate seat 0/1, got {gate!r}")
    if not isinstance(codon, str) or len(codon) != 6 \
            or any(c not in BASES for c in codon):
        raise ValueError(f"codon seat 6 bases of UCAG, got {codon!r}")
    v = gate << 12
    for k, c in enumerate(codon):
        v |= BASES.index(c) << (10 - 2 * k)
    return v


def channels(i):
    """(R4,G5,B4) — the 4+5+4 split of the 13 bits themselves."""
    i = _index(i)
    return i >> 9, (i >> 4) & 31, i & 15


def index_to_colovr(i):
    """(R8,G8,B8) sRGB triple on the register grid."""
    r4, g5, b4 = channels(i)
    return r4 * 17, round(g5 * 255 / 31), b4 * 17


def colovr_to_index(rgb):
    """Exact inverse; off-grid colours refuse, never snap silently.
    (Snapping a noisy plate is a different, named operation —
    see plate_verify.snap_colovr; this seat stays exact.)"""
    if not isinstance(rgb, (tuple, list)) or len(rgb) != 3:
        raise ValueError(f"colovr seat (R8,G8,B8), got {rgb!r}")
    r8, g8, b8 = rgb
    if any(isinstance(v, bool) or not isinstance(v, int) for v in rgb):
        raise ValueError(f"colovr channels plain int, got {rgb!r}")
    if r8 % 17 or b8 % 17 or not (0 <= r8 <= 255 and 0 <= b8 <= 255):
        raise ValueError(f"R8/B8 seat multiples of 17 in 0..255, got {rgb!r}")
    g5 = [g for g in range(32) if round(g * 255 / 31) == g8]
    if len(g5) != 1:
        raise ValueError(f"G8 seat on round(G5*255/31) grid, got {g8!r}")
    return ((r8 // 17) << 9) | (g5[0] << 4) | (b8 // 17)


def index_to_256bit(i, form="sparse"):
    """256-bit forms: sparse i<<243; structured
    [i13|R16|G16|B16|000]x4 (recovered); fingerprint
    SHA256('gate:codon:index') as int (recovered; one-way,
    13-bit entropy — a seal, never a secret)."""
    i = _index(i)
    if form == "sparse":
        return i << 243
    if form == "structured":
        r4, g5, b4 = channels(i)
        block = (i << 51) | ((r4 * 4369) << 35) \
            | (round(g5 * 65535 / 31) << 19) | ((b4 * 4369) << 3)
        return (block << 192) | (block << 128) | (block << 64) | block
    if form == "fingerprint":
        s = f"{i >> 12}:{index_to_codon(i)}:{i}"
        return int.from_bytes(hashlib.sha256(s.encode()).digest(), "big")
    raise ValueError(f"form seat sparse/structured/fingerprint, got {form!r}")


def _base13(n):
    if n == 0:
        return "0"
    out = []
    while n:
        n, r = divmod(n, 13)
        out.append(T13_DIGITS[r])
    return "".join(reversed(out))


def register_row(i):
    """Every column by formula, layout seat included."""
    i = _index(i)
    r4, g5, b4 = channels(i)
    r8, g8, b8 = index_to_colovr(i)
    return {
        "index_decimal": i,
        "index_binary13": format(i, "013b"),
        "index_T13": _base13(i),
        "gate_bit": i >> 12,
        "codon_6base_UCAG": index_to_codon(i),
        "plate_row": i // WIDTH,          # layout, now encoded
        "plate_col": i % WIDTH,
        "R4": r4, "G5": g5, "B4": b4,
        "R8": r8, "G8": g8, "B8": b8,
        "hex_color_sRGB8": f"#{r8:02X}{g8:02X}{b8:02X}",
        "R16": r4 * 4369,
        "G16": round(g5 * 65535 / 31),
        "B16": b4 * 4369,
        "colovr16": i << 3,               # R4|G5|B4 + 3 pad bits
        "sparse_256bit_hex": format(index_to_256bit(i, "sparse"), "064x"),
        "structured_256bit_hex": format(
            index_to_256bit(i, "structured"), "064x"),
        "sha256_fingerprint_hex": format(
            index_to_256bit(i, "fingerprint"), "064x"),
    }


def register_audit():
    """Enumerate, never assert: counts recomputed over all 8192."""
    rows = [register_row(i) for i in range(ENTRIES)]
    return {
        "entries": ENTRIES, "width": WIDTH, "height": HEIGHT,
        "distinct_colours": len({(r["R8"], r["G8"], r["B8"]) for r in rows}),
        "distinct_codons": len({r["codon_6base_UCAG"] for r in rows}),
        "gate_split": [sum(1 for r in rows if r["gate_bit"] == g)
                       for g in (0, 1)],
        "layout_unique": len({(r["plate_row"], r["plate_col"]) for r in rows}),
        "corner_tl": rows[0]["hex_color_sRGB8"],
        "corner_br": rows[-1]["hex_color_sRGB8"],
        "colovr_roundtrip_failures": sum(
            1 for i in range(ENTRIES)
            if colovr_to_index(index_to_colovr(i)) != i),
        "codon_roundtrip_failures": sum(
            1 for i in range(ENTRIES)
            if codon_to_index(index_to_codon(i), i >> 12) != i),
        "structured_unique": len({r["structured_256bit_hex"] for r in rows}),
        "fingerprint_unique": len({r["sha256_fingerprint_hex"] for r in rows}),
        "colovr16_unique": len({r["colovr16"] for r in rows}),
    }


# Colophon: Slice B reattempt 2026-12-23; sealed repo untouched.
# Method of Science. Aim of Religion. 93 — Live, Love, and let Love, Live.
