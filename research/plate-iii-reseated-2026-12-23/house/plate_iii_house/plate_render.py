#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
#  PLATE_RENDER.PY — EXACT 128×64 REGISTER PLATE, STDLIB PNG — PLATE III RESEATED REATTEMPT (SLICE B), 2026-12-23
#  "Method of Science, Aim of Religion." — 93
#  XXIII day of December, Dies Mercurii, Sol in Capricorno,
#  Anno V:xii e.n. (2026 e.v.)
#  Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
#  (Greek, -ARR, All Rights Reserved, Without Prejudice).
#  Scientific Illuminism: Enterprise • Educational • Research & Development.
#  All Rights Reserved without Prejudice.
#  Under the Authority of the Living Man, standing in his Reservation.
#  Binding: EE-ARR-FR 1.2 (Source-Available, NOT Open-Source).
#  Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR,
#  All Rights Reserved, Without Prejudice. Right of claim hereby
#  reserved and coined under the authority of the Living Man.
#  MECHANISM: raw 128×64 field, cell=row*128+col in its register
#  colour, solid, no gridlines, pure-stdlib PNG (zlib+struct),
#  byte-deterministic anywhere. This is the exact seat the
#  reseated JPEG plate approximates recoverably but does not
#  seat exactly — both facts printed, neither upgraded.
#  DOCTRINE: sealed Arsenal plate absent (FAILS preserved);
#  this render is a new house seat with its own hash.
#  FOUR-ELEMENT: Inputs optional path. Processes formula+PNG encode.
#  Outputs PNG bytes. Tolerances zero — 8192 colours counted.
# ═══════════════════════════════════════════════════════════════════

import struct
import zlib

from .register_full import WIDTH, HEIGHT, index_to_colovr


def _png_rgb(width, height, rows):
    # MECHANISM: minimal PNG, filter 0 per row, CRC per chunk.
    def chunk(tag, data):
        return struct.pack(">I", len(data)) + tag + data \
            + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)
    raw = b"".join(b"\x00" + row for row in rows)
    return (b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height,
                                         8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(raw, 9))
            + chunk(b"IEND", b""))


def plate_render_128x64(path=None):
    """Exact register field PNG bytes; writes too when path given."""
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


# Colophon: Slice B reattempt 2026-12-23; sealed repo untouched.
# Method of Science. Aim of Religion. 93 — Live, Love, and let Love, Live.
