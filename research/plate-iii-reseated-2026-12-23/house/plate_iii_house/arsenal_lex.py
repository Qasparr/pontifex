#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
#  ARSENAL_LEX.PY — ARSENAL ENTRY RESEATED + LEX CAPTION COVERAGE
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
#  MECHANISM: (1) Arsenal entry rebuilt with TRUE bytes/sha256
#  for every file it names, measured at build time — the sealed
#  entry's absent plate (4016 B, d4c07ba9…) stays preserved
#  marked FAILS, because a new plate never retroactively seats
#  an old hash. The reseated plate enters as its own seat with
#  its measured format (magic bytes, not extension).
#  (2) Lex caption coverage: plate caption text checked glyph
#  by glyph against a Lex Stellarrvm face cmap via fontTools
#  when present; absent fontTools/face the seat refuses with
#  its lift named. The v4 Glagolitic hole (94/96, U+2C2F and
#  U+2C5F CAUDATE CHRIVI) is a font seat no plate can lift —
#  reported, never drawn over.
#
#  DOCTRINE: House Arsenal vigilance (2026-12-14) — updates,
#  synergies, gain-of-function for the house instruments are
#  seated here or the seat prints empty with proof. This entry
#  is the Arsenal seat for the 8192 register instrument.
#
#  FOUR-ELEMENT: Inputs file paths / caption text + face path.
#  Processes hash, cmap check. Outputs entry dict / coverage.
#  Tolerances zero on hashes; coverage exact per codepoint.
# ═══════════════════════════════════════════════════════════════════
import hashlib
import os

SEALED_ABSENT_PLATE = {
    "seat": "sealed Arsenal plate reference",
    "sealed": "8192_Codons_Colovrs_Plate_128x64.png 4016 B "
              "sha256 d4c07ba990ee0546a43a526e2d9f7500c1e0a2d004d4b"
              "7e99bbfe173aa143827 — file absent, hash matches "
              "nothing in sealed set",
    "verdict": "FAILS, preserved marked; no later plate "
               "retroactively verifies it",
}
GLAGOLITIC_HOLE = ["U+2C2F", "U+2C5F"]   # CAUDATE CHRIVI, Lex v4 94/96


def _file_seat(path, seat):
    with open(path, "rb") as fh:
        data = fh.read()
    fmt = "JPEG" if data[:3] == b"\xff\xd8\xff" else \
        "PNG" if data[:8] == b"\x89PNG\r\n\x1a\n" else "OTHER"
    return {"bytes": len(data), "sha256": hashlib.sha256(data).hexdigest(),
            "format_by_magic": fmt, "seat": seat}


def arsenal_entry(files):
    """files: {name: (path, seat_note)} — every named file must
    exist and is hashed as-is; a missing file refuses the build
    (the sealed FAILS came from naming an absent file)."""
    out_files = {}
    for name, (path, note) in files.items():
        if not os.path.isfile(path):
            raise FileNotFoundError(
                f"Arsenal entry refuses absent file {name}: {path}")
        out_files[name] = _file_seat(path, note)
    return {
        "name": "8192 Codons Colovrs Register",
        "house_name": "Tridecim Codon Colovr Register 8192",
        "version": "1.2-house-reseated",
        "status": "BUILT arithmetic / HELD correspondence",
        "binding": "EE-ARR-FR 1.2 (Source-Available, NOT Open-Source)",
        "invocation": [
            "All Rights Reserved without Prejudice.",
            "Under the Authority of the Living Man, standing in "
            "his Reservation."],
        "functions": ["index_to_codon", "codon_to_index",
                      "index_to_colovr", "colovr_to_index",
                      "index_to_256bit", "plate_render_128x64",
                      "register_audit"],
        "functions_seat": "plate_iii_house/register_full.py + "
                          "fixes_house/register_plate.py, tested",
        "files": out_files,
        "dispositions": [SEALED_ABSENT_PLATE],
        "lex_glagolitic_hole": GLAGOLITIC_HOLE,
    }


def caption_coverage(text, face_path):
    """Glyph coverage of caption text in one Lex face.
    Refuses plainly when fontTools or the face is absent."""
    if not os.path.isfile(face_path):
        raise FileNotFoundError(f"Lex face absent: {face_path}")
    try:
        from fontTools.ttLib import TTFont
    except ImportError as exc:
        raise RuntimeError(
            "fontTools required; lift: ~/workspace/.venvs/build"
        ) from exc
    cmap = TTFont(face_path).getBestCmap()
    missing = sorted({ch for ch in text if ord(ch) not in cmap})
    return {"face": os.path.basename(face_path),
            "cmap_codepoints": len(cmap),
            "caption_distinct_chars": len(set(text)),
            "missing": [f"U+{ord(c):04X} {c!r}" for c in missing],
            "glagolitic_hole_seat": GLAGOLITIC_HOLE}


# Colophon: Slice B reattempt 2026-12-23; sealed repo untouched.
# Method of Science. Aim of Religion. 93 — Live, Love, and let Love, Live.
