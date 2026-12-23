#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
#  PLATE_VERIFY.PY — RESEATED PLATE III, MEASURED CELL BY CELL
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
#  MECHANISM: the reseated plate claims "cell colour = register
#  hex, index row-major 0..8191, first #000000, last #FFFFFF,
#  8192 distinct colours". Claims are measured, not believed:
#  (1) format by magic bytes, never by filename extension;
#  (2) field box found by search minimising mean absolute error
#  against the register formula at cell centres; (3) exact-cell
#  count, snap-to-grid recovery count (nearest R4/G5/B4 level),
#  distinct sampled colours, corner seats. Exactness and
#  recoverability are DIFFERENT seats and are reported apart:
#  a JPEG field can carry the register recoverably while
#  seating zero exact cells — dress must not upgrade it.
#
#  DOCTRINE: PIL is required to decode JPEG/PNG; absent PIL the
#  audit refuses plainly (named lift: build venv Pillow), it
#  never guesses pixels. The sealed hue-cycle Plate III
#  (2,878 colours, Slice A row 23 FAILS) stands marked; a
#  reseated plate does not retroactively seat it, and this
#  plate is not the absent Arsenal 128×64 PNG (4016 B,
#  d4c07ba9…) — different measure, different hash, FAILS seat
#  preserved in the Arsenal entry.
#
#  FOUR-ELEMENT: Inputs plate path. Processes magic/size/hash,
#  box search, centre sampling, snap. Outputs audit dict.
#  Tolerances: exact seat zero; snap seat stated as measured.
# ═══════════════════════════════════════════════════════════════════
import hashlib
import os

from .register_full import ENTRIES, WIDTH, HEIGHT, index_to_colovr

G8_GRID = [round(g * 255 / 31) for g in range(32)]


def snap_colovr(rgb):
    """Nearest register index for a noisy pixel. Named operation,
    distinct from colovr_to_index which refuses off-grid."""
    r4 = min(15, max(0, round(rgb[0] / 17)))
    b4 = min(15, max(0, round(rgb[2] / 17)))
    g5 = min(range(32), key=lambda g: abs(G8_GRID[g] - rgb[1]))
    return (r4 << 9) | (g5 << 4) | b4


def file_seat(path):
    """Format by magic bytes; size and sha256 of the file as-is."""
    with open(path, "rb") as fh:
        head = fh.read(16)
        fh.seek(0)
        digest = hashlib.sha256(fh.read()).hexdigest()
    if head[:3] == b"\xff\xd8\xff":
        fmt = "JPEG"
    elif head[:8] == b"\x89PNG\r\n\x1a\n":
        fmt = "PNG"
    else:
        fmt = "UNKNOWN"
    return {"path": path, "format_by_magic": fmt,
            "bytes": os.path.getsize(path), "sha256": digest}


def _load_rgb(path):
    try:
        from PIL import Image
    except ImportError as exc:  # named lift, never a guess
        raise RuntimeError(
            "Pillow required to decode plate pixels; "
            "lift: run in ~/workspace/.venvs/build") from exc
    return Image.open(path).convert("RGB")


def _score(im, box):
    x0, y0, x1, y1 = box
    err = exact = snapped = 0
    seen = set()
    for r in range(HEIGHT):
        for c in range(WIDTH):
            x = int(x0 + (c + 0.5) * (x1 - x0) / WIDTH)
            y = int(y0 + (r + 0.5) * (y1 - y0) / HEIGHT)
            px = im.getpixel((x, y))
            i = r * WIDTH + c
            want = index_to_colovr(i)
            err += sum(abs(a - b) for a, b in zip(px, want))
            exact += px == want
            snapped += snap_colovr(px) == i
            seen.add(px)
    return {"box": box, "mean_abs_error": err / ENTRIES / 3,
            "exact_cells": exact, "snap_recovered": snapped,
            "distinct_sampled": len(seen)}


def find_field_box(im, coarse_box, span=24, step=4):
    """Coarse-to-fine box search around a visual estimate.
    The estimate is an input seat, printed in the audit; the
    search, not the eye, seats the final box."""
    best = None
    cx0, cy0, cx1, cy1 = coarse_box
    for x0 in range(cx0 - span, cx0 + span + 1, step):
        for x1 in range(cx1 - span, cx1 + span + 1, step):
            for y0 in range(cy0 - span, cy0 + span + 1, step):
                for y1 in range(cy1 - span, cy1 + span + 1, step):
                    s = _score(im, (x0, y0, x1, y1))
                    if best is None or s["mean_abs_error"] < \
                            best["mean_abs_error"]:
                        best = s
    return best


def plate_audit(path, coarse_box):
    """Full measured seat of one plate file against the register."""
    im = _load_rgb(path)
    seat = file_seat(path)
    seat["size_px"] = im.size
    seat["distinct_colours_whole_image"] = len(set(im.getdata()))
    seat["coarse_box_input"] = coarse_box
    seat["field"] = find_field_box(im, coarse_box)
    x0, y0, x1, y1 = seat["field"]["box"]
    seat["field"]["corner_tl_sampled"] = im.getpixel((x0 + 4, y0 + 4))
    seat["field"]["corner_br_sampled"] = im.getpixel((x1 - 5, y1 - 5))
    seat["register_corners"] = [index_to_colovr(0),
                                index_to_colovr(ENTRIES - 1)]
    return seat


# Colophon: Slice B reattempt 2026-12-23; sealed repo untouched.
# Method of Science. Aim of Religion. 93 — Live, Love, and let Love, Live.
