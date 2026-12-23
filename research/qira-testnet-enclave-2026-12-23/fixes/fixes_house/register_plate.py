#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
#  REGISTER_PLATE.PY — THE 7 ARSENAL FUNCTIONS, IMPLEMENTED
#  Tritonal Enclave fixes (Slice C), 2026-12-23.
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
#  MECHANISM: index13 = gate1 + 6 bases x 2 bit (U00 C01 A10 G11)
#  and, by the same bits, R4|G5|B4 (16x32x16 = 8192 colours,
#  bijective). R8/B8 = x17, G8 = round(G5*255/31). Plate field
#  is row-major: index = row*128 + col, 128 wide x 64 tall, so
#  index 0 = #000000 top-left, 8191 = #FFFFFF bottom-right.
#  PNG is written by a pure-stdlib encoder (zlib+struct) so the
#  plate regenerates anywhere, byte-deterministic.
#
#  DOCTRINE: Slice A rows 21-23 — the sealed Arsenal JSON named
#  these 7 functions and a plate PNG; none existed (NOT-SEATED /
#  FAILS). House implements them here; the sealed reference
#  stays marked FAILS in DISPOSITIONS.md, never vanished, and
#  this plate does not retroactively seat the sealed hash.
#  "Codon" here = 6-base register entry, NOT house triplet codon.
#
#  FOUR-ELEMENT: Inputs index/codon/colovr. Processes formula +
#  PNG encode. Outputs values / 128x64 PNG bytes / audit dict.
#  Tolerances zero — enumeration over all 8192 in tests.
# ═══════════════════════════════════════════════════════════════════
import hashlib
import struct
import zlib

BASES = "UCAG"                      # U=00 C=01 A=10 G=11, locked
ENTRIES, WIDTH, HEIGHT = 8192, 128, 64


def _index(i):
    # MECHANISM: fail-closed; bool is not an index seat.
    if isinstance(i, bool) or not isinstance(i, int) or not 0 <= i < ENTRIES:
        raise ValueError(f"index seat 0..8191, got {i!r}")
    return i


def index_to_codon(i):
    """6-base UCAG string from low 12 bits (gate is bit 12)."""
    i = _index(i)
    return "".join(BASES[(i >> (10 - 2 * k)) & 3] for k in range(6))


def codon_to_index(codon, gate=0):
    """Inverse; gate seat explicit because codon alone is 4096-wide."""
    if gate not in (0, 1) or isinstance(gate, bool):
        raise ValueError(f"gate seat 0/1, got {gate!r}")
    if not isinstance(codon, str) or len(codon) != 6 \
            or any(c not in BASES for c in codon):
        raise ValueError(f"codon seat 6 bases of UCAG, got {codon!r}")
    v = gate << 12
    for k, c in enumerate(codon):
        v |= BASES.index(c) << (10 - 2 * k)
    return v


def index_to_colovr(i):
    """(R8,G8,B8) sRGB triple; R4=i>>9, G5=(i>>4)&31, B4=i&15."""
    i = _index(i)
    return ((i >> 9) * 17, round(((i >> 4) & 31) * 255 / 31), (i & 15) * 17)


def colovr_to_index(rgb):
    """Exact inverse; off-grid colours refuse, never snap silently."""
    if not isinstance(rgb, (tuple, list)) or len(rgb) != 3:
        raise ValueError(f"colovr seat (R8,G8,B8), got {rgb!r}")
    r8, g8, b8 = rgb
    if r8 % 17 or b8 % 17 or not (0 <= r8 <= 255 and 0 <= b8 <= 255):
        raise ValueError(f"R8/B8 seat multiples of 17 in 0..255, got {rgb!r}")
    g5 = [g for g in range(32) if round(g * 255 / 31) == g8]
    if len(g5) != 1:
        raise ValueError(f"G8 seat on round(G5*255/31) grid, got {g8!r}")
    return ((r8 // 17) << 9) | (g5[0] << 4) | (b8 // 17)


def index_to_256bit(i, form="sparse"):
    """256-bit forms: sparse i<<243; structured [i13|R16|G16|B16|000]x4;
    fingerprint SHA256('gate:codon:index') as int (one-way, 13-bit entropy)."""
    i = _index(i)
    if form == "sparse":
        return i << 243
    if form == "structured":
        r4, g5, b4 = i >> 9, (i >> 4) & 31, i & 15
        block = (i << 51) | ((r4 * 4369) << 35) \
            | (round(g5 * 65535 / 31) << 19) | ((b4 * 4369) << 3)
        return (block << 192) | (block << 128) | (block << 64) | block
    if form == "fingerprint":
        s = f"{i >> 12}:{index_to_codon(i)}:{i}"
        return int.from_bytes(hashlib.sha256(s.encode()).digest(), "big")
    raise ValueError(f"form seat sparse/structured/fingerprint, got {form!r}")


def _png_rgb(width, height, rows):
    # MECHANISM: minimal PNG, filter 0 per row, one IDAT, CRC per chunk.
    def chunk(tag, data):
        return struct.pack(">I", len(data)) + tag + data \
            + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)
    raw = b"".join(b"\x00" + bytes(px) for row in rows for px in [row])
    return (b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(raw, 9))
            + chunk(b"IEND", b""))


def plate_render_128x64(path=None):
    """The missing Arsenal plate, generated: raw 128x64 register field.
    Returns PNG bytes; writes them too when path is given."""
    rows = []
    for row in range(HEIGHT):
        line = bytearray()
        for col in range(WIDTH):
            line += bytes(index_to_colovr(row * WIDTH + col))
        rows.append(bytes(line))
    png = _png_rgb(WIDTH, HEIGHT, rows)
    if path:
        with open(path, "wb") as fh:
            fh.write(png)
    return png


def register_audit():
    """Enumerate, never assert: counts recomputed over all 8192."""
    colours = {index_to_colovr(i) for i in range(ENTRIES)}
    codons = {index_to_codon(i) for i in range(ENTRIES)}
    return {
        "entries": ENTRIES, "width": WIDTH, "height": HEIGHT,
        "distinct_colours": len(colours),
        "distinct_codons": len(codons),          # 4096: gate doubles
        "gate_split": [sum(1 for i in range(ENTRIES) if i >> 12 == g)
                       for g in (0, 1)],
        "corner_tl": index_to_colovr(0), "corner_br": index_to_colovr(8191),
        "colovr_roundtrip_failures": sum(
            1 for i in range(ENTRIES)
            if colovr_to_index(index_to_colovr(i)) != i),
        "codon_roundtrip_failures": sum(
            1 for i in range(ENTRIES)
            if codon_to_index(index_to_codon(i), i >> 12) != i),
    }


# Colophon: house fixes 2026-12-23; sealed repo untouched.
# Method of Science. Aim of Religion. 93 — Live, Love, and let Love, Live.
