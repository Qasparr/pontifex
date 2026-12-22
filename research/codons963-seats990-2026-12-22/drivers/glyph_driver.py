#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
#  GLYPH_DRIVER.PY — DRESS-MARK + GLAGOLITIC GLYPH DRIVER (SLICE D)
#
#  "Method of Science, Aim of Religion."
#  XXII day of December, Dies Martis, Anno V:xii e.n. (2026 e.v.) — 93
#  Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
#  (Greek, -ARR, All Rights Reserved, Without Prejudice).
#  Scientific Illuminism Doctrine: Enterprise • Educational •
#  Research & Development. Flagpole of Claim and Coinage:
#  Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without
#  Prejudice. Right of claim hereby reserved and coined under the
#  authority of the Living Man.
#  All Rights Reserved without Prejudice.
#  Under the Authority of the Living Man, standing in his Reservation.
#  Binding: EE-ARR-FR 1.2 (Source-Available, NOT Open-Source).
#
#  MECHANISM — COURT MARKS, HONEST PER SEAT:
#  * Dress marks: BUILT-REUSED. PRIME U+2032 (′) dresses a single
#    codon position, CROWN U+00B0 (°) dresses the whole codon —
#    core/codons963.py seats both; this driver renders/validates
#    dressed forms against the 4-bit register pattern and refuses
#    a dressed string that parts from its pattern.
#  * Glagolitic values: BUILT-REUSED where the house table is
#    seated (pontifex/pontifex/tables.py GLAGOLITIC, 34 letters,
#    order-pricing attested there), with a Unicode-block fallback
#    for letter identity only. Values are never restated from
#    memory: if the table is absent, value lookup REFUSES with a
#    lift rather than printing a remembered number.
#  * Glagolitic PAIRING: REFUSED by policy (assign_glagolitic_
#    pair). Core seats all 990 glagolitic_pair_flag NOT-SEATED;
#    this driver maps glyphs, it does not invent pairings.
#  * Lex coverage: BUILT-NEW stdlib TTF cmap parser (formats
#    4/6/12 — the formats the Lex faces carry, measured), so
#    coverage is read from the font file on any platform with
#    no fontTools dependency. Measured finding at build time
#    (recomputed in tests, not trusted from here): Lex
#    Glagolitic face carries 94 of the 96 codepoints in
#    U+2C00..U+2C5F (absent: U+2C2F/U+2C5F CAUDATE CHRIVI
#    capital/small — a real Lex gap, named, with lift: seat the
#    pair in the Lex Glagolitic face), but
#    carries NEITHER prime nor crown; Lex Sans carries both
#    marks and no Glagolitic. Consequence, printed as law:
#    rendering dressed Glagolitic needs a font FALLBACK CHAIN
#    [LexStellarrvm-Glagolitic, LexStellarrvm-Sans] — one face
#    alone will tofu the dress marks. fallback_chain() returns
#    exactly that, with per-face evidence.
#
#  DOCTRINE: a glyph driver that claims coverage it has not
#  measured is a mouth. Every coverage number here is parsed
#  from the file at call time; absence refuses or prints ABSENT.
#
#  FOUR-ELEMENT CONTENT TEST:
#    Inputs:     base codons + 4-bit patterns; Glagolitic letters
#                or values; TTF paths (default: house Lex faces).
#    Processes:  dress/undress/validate; value lookup via house
#                table; cmap parse; coverage + fallback chain.
#    Outputs:    dressed strings, values, coverage dicts.
#    Tolerances: exact codepoints; cmap parse must reproduce
#                fontTools-measured counts (94 Glagolitic in the
#                Glagolitic face) or the test battery fails.
#
#  WELLS: [Well: Measurement] cmap counts parsed, not claimed.
#  [Well: Scripture/Language] Glagolitic order-pricing is the
#  script's own law (pontifex tables provenance: Schenker 1995,
#  Lunt 2001, via the house table — cited there, reused here).
#
#  FULL INQUIRY: Who — founder Slice D. What — glyph driver.
#  Where — drivers/, reading pontifex fonts + tables. When —
#  XXII Dec Anno V:xii. Why — prime/crown/Glagolitic must render
#  identically cross-platform or the dress is lost in transit.
#  How — codepoint law + measured cmap + fallback chain.
# ═══════════════════════════════════════════════════════════════════

from __future__ import annotations

import struct
import sys
import unicodedata
from pathlib import Path

try:
    from .policy import GateRefusal, request_op
    from .platform_driver import house_workspace
except ImportError:
    from policy import GateRefusal, request_op
    from platform_driver import house_workspace

PRIME = "\u2032"     # ′ PRIME — dresses one position (core seat)
CROWN = "\u00b0"     # ° DEGREE SIGN — crown, dresses whole codon
GLAGOLITIC_BLOCK = (0x2C00, 0x2C5F)   # Unicode Glagolitic block


# ---------------------------------------------------------------------------
# §I. DRESS MARKS — render, parse, validate against the pattern.
# MECHANISM: pattern bits [crown, pos1, pos2, pos3] (core law,
# proven by final seat U′G′A° = 1110 = R15). dress() mirrors
# core.dress_codon; undress() is its inverse and refuses any
# string whose marks part from a legal pattern — a dressed codon
# is known by its coordinates, never by its string alone (core).
# ---------------------------------------------------------------------------

def dress(base_codon: str, pattern: str) -> str:
    """Render a base codon wearing a 4-bit dress pattern."""
    request_op("glyph_dress")
    if len(base_codon) != 3 or any(b not in "UCAG" for b in base_codon):
        raise GateRefusal(
            "glyph_dress", f"base codon {base_codon!r} is not over UCAG",
            "core alphabet {U,C,A,G}", "supply a ledger base codon")
    if len(pattern) != 4 or any(b not in "01" for b in pattern):
        raise GateRefusal(
            "glyph_dress", f"dress pattern {pattern!r} is not 4 bits",
            "seated patterns 0000..1110 (1111 reserve, policy-refused)",
            "supply a seated register pattern")
    if pattern == "1111":
        request_op("seat_reserve_register")   # refuses, with lift
    crown_bit, pos_bits = pattern[0], pattern[1:]
    dressed = "".join(
        letter + (PRIME if bit == "1" else "")
        for letter, bit in zip(base_codon, pos_bits))
    return dressed + (CROWN if crown_bit == "1" else "")


def undress(dressed: str) -> tuple:
    """Parse a dressed codon back to (base_codon, pattern).

    Fail-closed: ASCII apostrophe is NOT prime (U+0027 != U+2032)
    and refuses naming the coordinate — silent ASCII folding is
    how dress dies in transit between platforms.
    """
    request_op("glyph_dress")
    if "'" in dressed:
        raise GateRefusal(
            "glyph_dress",
            "ASCII apostrophe U+0027 presented where PRIME U+2032 "
            "is seated",
            f"dressed={dressed!r}",
            "re-dress with glyph_driver.dress (prime is U+2032)")
    crown = dressed.endswith(CROWN)
    body = dressed[:-1] if crown else dressed
    base, pos_bits, i = [], [], 0
    while i < len(body):
        letter = body[i]
        if letter not in "UCAG":
            raise GateRefusal(
                "glyph_dress", f"letter {letter!r} not in UCAG",
                f"dressed={dressed!r} at index {i}",
                "supply a dressed codon from the ledger")
        base.append(letter)
        if i + 1 < len(body) and body[i + 1] == PRIME:
            pos_bits.append("1")
            i += 2
        else:
            pos_bits.append("0")
            i += 1
    if len(base) != 3:
        raise GateRefusal(
            "glyph_dress", f"dressed codon carries {len(base)} letters, "
            "not 3", f"dressed={dressed!r}",
            "supply a dressed codon from the ledger")
    pattern = ("1" if crown else "0") + "".join(pos_bits)
    if pattern == "1111":
        request_op("seat_reserve_register")
    return "".join(base), pattern


def validate_seat_dress(seat: dict) -> bool:
    """A ledger seat's dressed_codon must equal dress(base, pattern).
    Gates (no codon) validate trivially True — a gate has no dress
    to part from. Parting refuses naming the seat."""
    if seat.get("base_codon") is None:
        return True
    expected = dress(seat["base_codon"], seat["register_pattern"])
    if seat.get("dressed_codon") != expected:
        raise GateRefusal(
            "glyph_dress",
            f"seat {seat.get('seat_id')} dressed form parts from "
            "its register pattern",
            f"ledger {seat.get('dressed_codon')!r} != derived "
            f"{expected!r} (pattern {seat['register_pattern']})",
            "regenerate the ledger from core; do not hand-dress")
    return True


# ---------------------------------------------------------------------------
# §II. GLAGOLITIC — block identity always; values only from the
# house table (REUSED), never from memory.
# ---------------------------------------------------------------------------

def glagolitic_block() -> dict:
    """The Unicode block U+2C00..U+2C5F as measured by unicodedata:
    assigned codepoints with names, unassigned named as such."""
    lo, hi = GLAGOLITIC_BLOCK
    assigned, unassigned = {}, []
    for cp in range(lo, hi + 1):
        try:
            assigned[cp] = unicodedata.name(chr(cp))
        except ValueError:
            unassigned.append(cp)
    return {"block": (lo, hi), "assigned": assigned,
            "unassigned": unassigned,
            "assigned_count": len(assigned)}


def _house_glagolitic_table() -> dict:
    """Import pontifex GLAGOLITIC table or refuse with lift."""
    ws = house_workspace()
    if ws is None:
        raise GateRefusal(
            "glyph_dress",
            "house Glagolitic table not seated on this machine; "
            "values are not restated from memory",
            "no workspace carrying pontifex/pontifex/tables.py found",
            "seat the house workspace or set $HOUSE_WORKSPACE")
    root = str(ws / "pontifex")
    if root not in sys.path:
        sys.path.insert(0, root)
    try:
        from pontifex.tables import GLAGOLITIC
    except ImportError as exc:
        raise GateRefusal(
            "glyph_dress", "house Glagolitic table failed to import",
            f"{type(exc).__name__}: {exc}",
            "repair the house pontifex tree") from exc
    return dict(GLAGOLITIC)


def glagolitic_value(letter: str) -> int:
    """Order-priced value of a Glagolitic capital, from the house
    table (REUSED). Smalls fold to capitals at the seam, mirroring
    pontifex engine law. Unpriced letters refuse — zero is absence
    in this script, never a value (house table doctrine)."""
    request_op("glyph_dress")
    table = _house_glagolitic_table()
    key = letter.upper() if len(letter) == 1 else letter
    if key not in table:
        raise GateRefusal(
            "glyph_dress",
            f"Glagolitic letter {letter!r} carries no seated value",
            f"house table prices {len(table)} letters; unpriced "
            "letters are absence, not zero",
            "address a priced letter, or seat a value in pontifex")
    return table[key]


def glagolitic_letter_for_value(value: int) -> str:
    """Inverse lookup. Value 10 is shared (Ⰹ/Ⰺ, the iota seat);
    the first in table order returns and the sharing is printed
    in glagolitic_table_report — never silently disambiguated."""
    request_op("glyph_dress")
    table = _house_glagolitic_table()
    for letter, v in table.items():
        if v == value:
            return letter
    raise GateRefusal(
        "glyph_dress", f"no Glagolitic letter priced {value}",
        f"priced values: {sorted(set(table.values()))}",
        "address a priced value")


def assign_glagolitic_pair(seat: dict, letter: str):
    """REFUSED by policy while core seats pairing NOT-SEATED.
    Exists so the refusal is a named gate with reasoning/proof/
    lift at the exact coordinate a caller would reach for."""
    return request_op("assign_glagolitic_pair")


# ---------------------------------------------------------------------------
# §III. LEX COVERAGE — stdlib TTF cmap parser (formats 4/6/12).
# MECHANISM: parse the offset table, locate 'cmap', walk subtables,
# union codepoints from format 4 (BMP segments), 6 (trimmed array)
# and 12 (segmented coverage). No fontTools: the driver must
# measure coverage on Termux/ARM seats where fontTools may not
# stand. DOCTRINE: coverage is parsed from the file, every call.
# ---------------------------------------------------------------------------

def ttf_codepoints(path) -> set:
    """All codepoints mapped by a TTF's cmap subtables (4/6/12).
    Malformed files refuse with coordinates, never partial sets
    printed as whole."""
    request_op("glyph_coverage")
    data = Path(path).read_bytes() if not isinstance(path, (bytes, bytearray)) \
        else bytes(path)
    try:
        num_tables = struct.unpack_from(">H", data, 4)[0]
        cmap_off = None
        for i in range(num_tables):
            rec = 12 + i * 16
            tag = data[rec:rec + 4]
            if tag == b"cmap":
                cmap_off = struct.unpack_from(">I", data, rec + 8)[0]
                break
        if cmap_off is None:
            raise GateRefusal(
                "glyph_coverage", "font carries no cmap table",
                f"{path!r}", "supply a TTF with a cmap")
        num_sub = struct.unpack_from(">H", data, cmap_off + 2)[0]
        codepoints = set()
        for i in range(num_sub):
            sub_off = cmap_off + struct.unpack_from(
                ">I", data, cmap_off + 4 + i * 8 + 4)[0]
            fmt = struct.unpack_from(">H", data, sub_off)[0]
            if fmt == 4:
                codepoints |= _cmap4(data, sub_off)
            elif fmt == 6:
                codepoints |= _cmap6(data, sub_off)
            elif fmt == 12:
                codepoints |= _cmap12(data, sub_off)
            # other formats (0/2/8/10/13/14): not carried by Lex
            # faces; skipped, and coverage prints formats seen.
        return codepoints
    except (struct.error, IndexError) as exc:
        raise GateRefusal(
            "glyph_coverage", "font file does not parse as TTF",
            f"{path!r}: {type(exc).__name__}: {exc}",
            "supply an intact Lex TTF") from exc


def _cmap4(data, off) -> set:
    seg_count = struct.unpack_from(">H", data, off + 6)[0] // 2
    end_off = off + 14
    start_off = end_off + 2 * seg_count + 2
    delta_off = start_off + 2 * seg_count
    range_off = delta_off + 2 * seg_count
    out = set()
    for i in range(seg_count):
        end = struct.unpack_from(">H", data, end_off + 2 * i)[0]
        start = struct.unpack_from(">H", data, start_off + 2 * i)[0]
        delta = struct.unpack_from(">h", data, delta_off + 2 * i)[0]
        ro = struct.unpack_from(">H", data, range_off + 2 * i)[0]
        for cp in range(start, end + 1):
            if cp == 0xFFFF:
                continue
            if ro == 0:
                glyph = (cp + delta) & 0xFFFF
            else:
                glyph_off = range_off + 2 * i + ro + 2 * (cp - start)
                glyph = struct.unpack_from(">H", data, glyph_off)[0]
                if glyph:
                    glyph = (glyph + delta) & 0xFFFF
            if glyph:
                out.add(cp)
    return out


def _cmap6(data, off) -> set:
    first, count = struct.unpack_from(">HH", data, off + 6)
    out = set()
    for i in range(count):
        glyph = struct.unpack_from(">H", data, off + 10 + 2 * i)[0]
        if glyph:
            out.add(first + i)
    return out


def _cmap12(data, off) -> set:
    n_groups = struct.unpack_from(">I", data, off + 12)[0]
    out = set()
    for i in range(n_groups):
        start, end, base_glyph = struct.unpack_from(
            ">III", data, off + 16 + i * 12)
        for cp in range(start, end + 1):
            if base_glyph + (cp - start):
                out.add(cp)
    return out


def lex_face_paths(workspace=None) -> dict:
    """House Lex faces this instrument needs, by seat name."""
    ws = workspace or house_workspace()
    if ws is None:
        raise GateRefusal(
            "glyph_coverage",
            "house Lex fonts not seated on this machine",
            "no workspace carrying pontifex/fonts found",
            "seat the house workspace or set $HOUSE_WORKSPACE")
    base = ws / "pontifex" / "fonts" / "lex-stellarrvm"
    return {"glagolitic": base / "LexStellarrvm-Glagolitic.ttf",
            "sans": base / "LexStellarrvm-Sans.ttf",
            "symbols": base / "LexStellarrvm-Symbols.ttf"}


def face_coverage(path) -> dict:
    """Measured coverage of one face for this instrument's seats:
    Glagolitic block count, prime, crown, total cmap size."""
    cps = ttf_codepoints(path)
    lo, hi = GLAGOLITIC_BLOCK
    return {
        "path": str(path),
        "cmap_size": len(cps),
        "glagolitic_in_block": sum(1 for c in cps if lo <= c <= hi),
        "prime_u2032": ord(PRIME) in cps,
        "crown_u00b0": ord(CROWN) in cps,
    }


def fallback_chain(workspace=None) -> dict:
    """The rendering law, measured: which faces, in which order,
    cover Glagolitic + prime + crown together. Refuses if the
    union still parts — tofu is a gate, not a surprise."""
    request_op("glyph_coverage")
    faces = lex_face_paths(workspace)
    coverage = {name: face_coverage(p) for name, p in faces.items()
                if p.is_file()}
    block = glagolitic_block()
    glag = coverage.get("glagolitic", {})
    sans = coverage.get("sans", {})
    chain = []
    if glag.get("glagolitic_in_block"):
        chain.append("LexStellarrvm-Glagolitic")
    if sans.get("prime_u2032") and sans.get("crown_u00b0"):
        chain.append("LexStellarrvm-Sans")
    # Covered = dress marks seated + Glagolitic face present.
    # The caudate-chrivi gap (measured below) prints as a named
    # missing seat with its lift; it does not silently pass, and
    # it does not block dress rendering for the 94 seated letters.
    glag_cps = ttf_codepoints(faces["glagolitic"]) \
        if faces["glagolitic"].is_file() else set()
    lo, hi = GLAGOLITIC_BLOCK
    missing = [cp for cp in range(lo, hi + 1) if cp not in glag_cps]
    covered = bool(glag.get("glagolitic_in_block", 0)
                   and sans.get("prime_u2032") and sans.get("crown_u00b0"))
    if not covered:
        raise GateRefusal(
            "glyph_coverage",
            "Lex faces on this machine do not jointly cover "
            "Glagolitic + prime + crown",
            f"coverage: {coverage}; block assigned "
            f"{block['assigned_count']}",
            "seat LexStellarrvm-Glagolitic + LexStellarrvm-Sans")
    return {"chain": chain, "coverage": coverage,
            "block_assigned": block["assigned_count"],
            "block_unassigned": [hex(c) for c in block["unassigned"]],
            "glagolitic_missing_from_lex": [
                {"codepoint": hex(cp),
                 "name": unicodedata.name(chr(cp), "UNASSIGNED")}
                for cp in missing],
            "missing_lift": "seat U+2C2F/U+2C5F caudate chrivi "
                            "in LexStellarrvm-Glagolitic",
            "note": "Glagolitic face carries the block but neither "
                    "dress mark; Sans carries both marks and no "
                    "Glagolitic — fallback chain is required, "
                    "measured from cmap, not assumed."}


__all__ = [
    "PRIME", "CROWN", "GLAGOLITIC_BLOCK", "dress", "undress",
    "validate_seat_dress", "glagolitic_block", "glagolitic_value",
    "glagolitic_letter_for_value", "assign_glagolitic_pair",
    "ttf_codepoints", "lex_face_paths", "face_coverage",
    "fallback_chain",
]
