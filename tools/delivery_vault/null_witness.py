#!/usr/bin/env python3
# =============================================================================
# "Entry 00 before Entry 01." — Null Witness (B-3), via COURT-B
#
# Thelemic date: Mon 2026-12-21, Anno V:xii e.n. (2026 e.v.)
# 93.
#
# null_witness.py — Entry 00 Null schema (B-SPEC-4), Author Seal
#   Verification (B-SPEC-5), Guest Witness Tongue fence (B-SPEC-6).
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Method of Science, Aim of Religion.
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# SPDX: LicenseRef-EE-ARR-FR-1.2
#
# MECHANISM: three schema seats, data + validation, no invention.
#   (4) Entry 00 seats a measured-empty share BEFORE Entry 01:
#       {null_witness, measured, author_seal_ref, entered_before:1}.
#       Engines skip-but-print it — never weigh it, never drop it —
#       the same discipline as NOT-SEATED seats in pontifex tables.
#       Any field beyond measurement and seal reference (a fabricated
#       caption, a gloss) fails validation: zero invention.
#   (5) Author Seal: claimed author + seal terms weighed A1-Z26 as
#       CORRESPONDENCE tier only; provenance tier is attested only
#       when a capture file is deposited and its hash verifies,
#       asserted when only a hash/code reference is carried, and
#       NOT-SEATED with no capture at all (the Marchesi case as
#       landed: the pertinence may be right, the exhibit is absent).
#   (6) Guest Witness fence: guest cells seat in a fenced annex,
#       never counted in the twelve, never bridge-claimed until a
#       bank + reasoning exist. Native script mandatory,
#       romanization secondary. Removing the guest label fails.
#       Both rosters print side by side; merging them is the pen's.
#
# CONTENT TEST: Inputs — measured-empty record / seal claim + capture
#   / guest wordlist. Processes — schema validation, verbatim seal
#   extraction, exact A1-Z26 weighing, count discipline.
#   Outputs — registry row / seal record / annex verdict.
#   Tolerances — zero invention; 12 + guest, never 13-as-twelve.
#
# 93 — Live, Love, and let Love, Live.
# =============================================================================

import argparse
import hashlib
import json
import sys
from pathlib import Path

SCHEMA = 1

# DOCTRINE: both twelves, named, side by side (COURT-B §3 PARTS 1).
# Pontifex-core is the weighing-bank roster; B-3's is the Victory
# wordlist roster. Neither is "wrong"; claiming a bridge across
# different banks without naming the roster is the parting.
PONTIFEX_CORE_12 = ["Hebrew", "Greek", "Latin", "Arabic", "Japanese",
                    "Ge'ez", "Armenian", "Coptic", "Georgian", "Cyrillic",
                    "Glagolitic", "Korean"]  # + Aramaic anchor seat
B3_ROSTER_12 = ["English", "Latin", "Greek", "Hebrew", "Arabic",
                "Japanese", "French", "Panjabi", "Spanish", "Igbo",
                "Yoruba", "Aymara"]  # + Italian guest witness


# ---------------------------------------------------------------------------
# B-SPEC-4 — Entry 00 Null Witness
# ---------------------------------------------------------------------------

ENTRY00_FIELDS = {"schema", "entry", "null_witness", "label", "measured",
                  "author_seal_ref", "entered_before"}


def make_entry00(measured: dict, author_seal_ref=None) -> dict:
    """Seat an Entry 00 record from an auditor measurement."""
    return {"schema": SCHEMA, "entry": 0, "null_witness": True,
            "label": "ATTESTED EMPTY", "measured": measured,
            "author_seal_ref": author_seal_ref, "entered_before": 1}


def validate_entry00(record) -> dict:
    failures = []
    if not isinstance(record, dict):
        return {"ok": False, "failures": ["record is not an object"]}
    extra = set(record) - ENTRY00_FIELDS
    if extra:
        failures.append(
            f"fields beyond measurement/seal reference: {sorted(extra)} "
            "— zero invention; a fabricated caption fails here")
    if record.get("entry") != 0:
        failures.append(f"entry {record.get('entry')!r} != 0")
    if record.get("null_witness") is not True:
        failures.append("null_witness must be true")
    if record.get("label") != "ATTESTED EMPTY":
        failures.append("label must be 'ATTESTED EMPTY'")
    if record.get("entered_before") != 1:
        failures.append("entered_before must be 1 (Entry 00 before Entry 01)")
    measured = record.get("measured")
    if not isinstance(measured, dict) or not measured:
        failures.append("measured block missing — empty must be measured, "
                        "not asserted")
    else:
        empty = (measured.get("bytes") == 0
                 or measured.get("html_visible_text_chars") == 0
                 or measured.get("text_chars") == 0
                 or measured.get("verdict") in ("SHELL", "ATTESTED EMPTY"))
        if not empty:
            failures.append("measured block does not measure empty")
        if not measured.get("sha256"):
            failures.append("measured.sha256 missing — the empty share "
                            "still gets its hash seat")
    return {"ok": not failures, "failures": failures,
            "audit_line": "00 NULL — attested empty, not filled."}


def audit_line(record) -> str:
    """Engines skip-but-print Entry 00; this is the printed line."""
    result = validate_entry00(record)
    return result["audit_line"] if result["ok"] else \
        "00 NULL INVALID: " + "; ".join(result["failures"])


# ---------------------------------------------------------------------------
# B-SPEC-5 — Author Seal Verification
# ---------------------------------------------------------------------------

def weigh_a1z26(text: str) -> int:
    """English ordinal weighing, correspondence tier only."""
    return sum(ord(c) - 64 for c in text.upper() if "A" <= c <= "Z")


def verify_author_seal(claimed_author, seal_terms=(), capture_path=None,
                       capture_sha256=None, retrieval_code=None) -> dict:
    """Provenance tier for an author seal claim.

    MECHANISM: attested requires the capture FILE in hand and, when a
    hash is claimed, hash equality. A hash/code reference without the
    file is asserted. No capture at all is NOT-SEATED — the seal
    terms are still weighed (correspondence), the provenance is not
    upgraded by arithmetic.
    """
    terms = list(seal_terms or ())
    weighed = {t: weigh_a1z26(t) for t in [claimed_author] + terms if t}
    failures = []
    if capture_path and Path(capture_path).is_file():
        actual = hashlib.sha256(Path(capture_path).read_bytes()).hexdigest()
        if capture_sha256 and actual != capture_sha256.lower():
            failures.append(f"capture hash mismatch: claimed "
                            f"{capture_sha256}, actual {actual}")
            tier = "NOT-SEATED"
        else:
            tier = "attested capture"
        capture = {"path": str(capture_path), "sha256": actual}
    elif capture_sha256 or retrieval_code:
        tier = "asserted"
        capture = {"sha256": capture_sha256, "retrieval_code": retrieval_code}
    else:
        tier = "NOT-SEATED"
        capture = None
        failures.append("no source capture deposited beside the work; "
                        "lift: deposit the capture (or its hash + "
                        "retrieval code) in the Vault")
    return {"schema": SCHEMA, "claimed_author": claimed_author,
            "seal_terms_verbatim": terms, "weighed_a1z26": weighed,
            "weighing_tier": "correspondence only",
            "provenance_tier": tier, "capture": capture,
            "failures": failures, "ok": tier == "attested capture"}


# ---------------------------------------------------------------------------
# B-SPEC-6 — Guest Witness Tongue fence
# ---------------------------------------------------------------------------

def validate_guest_annex(roster_12, guest_tongue, cells,
                         guest_reason="") -> dict:
    """Fence a guest tongue annex beside a named twelve.

    Cells: {concept, tongue, native, romanization, guest:true,
    bridge_claimed:false, reasoning?}. Count discipline is exact:
    the roster is twelve unique tongues, the guest is not among
    them, every guest cell carries its label and native script.
    """
    failures = []
    roster = list(roster_12 or ())
    if len(roster) != 12 or len(set(roster)) != 12:
        failures.append(f"roster must be exactly 12 unique tongues, "
                        f"got {len(roster)} ({len(set(roster))} unique) — "
                        "12 + guest, never 13-as-twelve")
    if guest_tongue in roster:
        failures.append(f"guest {guest_tongue!r} is inside the twelve; "
                        "a guest seat must be outside the count")
    if not str(guest_reason or "").strip():
        failures.append("guest_reason missing — the guest seat states "
                        "why it is seated (e.g. Italy in the bio)")
    for i, cell in enumerate(cells or (), 1):
        coord = f"cell[{i}] {cell.get('concept', '?')}"
        if cell.get("tongue") != guest_tongue:
            failures.append(f"{coord}: tongue {cell.get('tongue')!r} != "
                            f"guest {guest_tongue!r}")
        if cell.get("guest") is not True:
            failures.append(f"{coord}: guest label missing — removing "
                            "the label breaks the fence")
        if not str(cell.get("native") or "").strip():
            failures.append(f"{coord}: native script missing (mandatory; "
                            "romanization is secondary)")
        if cell.get("bridge_claimed"):
            failures.append(f"{coord}: bridge claimed for a guest cell "
                            "with no bank + reasoning seated")
    return {"schema": SCHEMA, "ok": not failures, "failures": failures,
            "roster_12": roster, "guest_tongue": guest_tongue,
            "guest_reason": guest_reason, "cell_count": len(cells or ()),
            "count_discipline": "12 + guest"}


def main(argv=None) -> int:
    p = argparse.ArgumentParser(
        prog="null_witness.py",
        description="Entry 00 / Author Seal / Guest Witness schema seats. "
                    "Exit 0 valid/attested, 1 invalid/NOT-SEATED, 2 missing input.")
    sub = p.add_subparsers(dest="command", required=True)
    sp = sub.add_parser("entry00", help="validate an Entry 00 JSON record")
    sp.add_argument("path")
    sp = sub.add_parser("author-seal", help="verify an author seal claim")
    sp.add_argument("--author", required=True)
    sp.add_argument("--term", action="append", default=[])
    sp.add_argument("--capture", help="source capture file")
    sp.add_argument("--capture-sha256")
    sp.add_argument("--retrieval-code")
    sp = sub.add_parser("guest", help="validate a guest annex JSON "
                        "{roster_12, guest_tongue, guest_reason, cells}")
    sp.add_argument("path")
    sp.add_argument("--roster", choices=("pontifex-core", "b3"),
                    help="use a seated roster instead of the file's")
    args = p.parse_args(argv)
    if args.command == "author-seal":
        result = verify_author_seal(args.author, args.term, args.capture,
                                    args.capture_sha256, args.retrieval_code)
    else:
        path = Path(args.path).expanduser()
        if not path.is_file():
            print(f"error: not found: {path}", file=sys.stderr)
            return 2
        data = json.loads(path.read_text(encoding="utf-8"))
        if args.command == "entry00":
            result = validate_entry00(data)
        else:
            roster = {"pontifex-core": PONTIFEX_CORE_12,
                      "b3": B3_ROSTER_12}.get(args.roster,
                                              data.get("roster_12"))
            result = validate_guest_annex(roster, data.get("guest_tongue"),
                                          data.get("cells"),
                                          data.get("guest_reason", ""))
    print(json.dumps(result, indent=1, sort_keys=True, ensure_ascii=False))
    return 0 if result.get("ok") else 1


if __name__ == "__main__":
    sys.exit(main())

# 93 — Live, Love, and let Love, Live.
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
