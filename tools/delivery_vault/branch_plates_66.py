#!/usr/bin/env python3
# =============================================================================
# "A value without its reasoning is not shippable." — house 777 law
#
# Thelemic date: Mon 2026-12-21, Anno V:xii e.n. (2026 e.v.)
# 93.
#
# branch_plates_66.py — BRANCH_PLATES_66 manifest validator
#   (COURT-B B-SPEC-2, the acceptance gate for the re-deposit).
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Method of Science, Aim of Religion.
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# SPDX: LicenseRef-EE-ARR-FR-1.2
#
# MECHANISM: the 66 branches are the 66 pairings of the twelve
#   tongues (C(12,2) = 66), roster order as seated in the Lex
#   Stellarrvm Family-66 architecture (BR-01 Greek—Hebrew ...
#   BR-66 Cyrillic—Korean). A plate manifest joins three seated
#   instruments: the branch roster (family-66), the branch-offset
#   register (branch must exist there or print NOT-SEATED), and
#   codon756 (seat 1-64, bits = seat - 1). Tuning values are
#   RECOMPUTED from their stated formula by a safe arithmetic
#   evaluator — a printed value that its own formula does not
#   produce fails at its coordinate.
# DOCTRINE: reasoning is mandatory per plate (777 law). Orphan
#   branches and orphan codons are listed, never silently dropped.
#   The validator invents no tuning: B-2 as landed (39-byte empty
#   shell) must FAIL — that failure is the regression test.
#
# CONTENT TEST: Inputs — re-deposited zip/plates + manifest JSON,
#   per plate {branch, parent_tongue, codon_seat_01_64|null,
#   tuning:{value, unit, formula, tolerance?}, reasoning}.
#   Processes — roster join, register join, codon join, formula
#   recomputation. Outputs — PASS/FAIL per plate at coordinates,
#   plate count, orphans. Tolerances — count exact (66); tuning
#   exact rational, or float within the manifest's stated tolerance.
# LIFT: the real artifact + manifest, re-deposited (ideally through
#   the Vault, whose blocked/ seat exists for this failure mode).
#
# 93 — Live, Love, and let Love, Live.
# =============================================================================

import argparse
import ast
import csv
import itertools
import json
import sys
import zipfile
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from empty_share_auditor import audit as audit_share, SHELL, MISMATCH

SCHEMA = 1

# DOCTRINE: the twelve tongues in Family-66 roster order. The roster
# is data seated here so the validator needs no file outside itself;
# merging rosters is the pen's, never this instrument's.
TONGUES_12 = ["Greek", "Hebrew", "Arabic", "Latin", "Japanese", "Ge'ez",
              "Armenian", "Coptic", "Georgian", "Cyrillic",
              "Glagolitic", "Korean"]


def branch_roster():
    """66 branches: every pairing of the twelve, BR-01..BR-66."""
    roster = []
    for i, (a, b) in enumerate(itertools.combinations(TONGUES_12, 2), 1):
        roster.append({"branch_id": f"BR-{i:02d}", "tongue_a": a,
                       "tongue_b": b, "name": f"{a}—{b}",
                       "slug": f"{a.lower()}-{b.lower()}"})
    return roster


def _normalize_branch(value, roster):
    """Accept BR-01, 'Greek—Hebrew', 'greek-hebrew', 'Greek/Hebrew'."""
    if not isinstance(value, str):
        return None
    v = value.strip()
    for r in roster:
        if v.upper() == r["branch_id"] or v == r["name"] \
                or v.lower().replace("—", "-").replace("/", "-") == r["slug"]:
            return r
    return None


# ---------------------------------------------------------------------------
# MECHANISM: safe formula evaluation. Only arithmetic over the named
# variables seat / bits / index, in exact rationals (Fraction), so a
# tuning value is recomputed exactly or the tolerance is the
# manifest's own stated float tolerance. No eval(), no names beyond
# the three seats, no calls — a formula is arithmetic, not code.
# ---------------------------------------------------------------------------

def eval_formula(formula: str, variables: dict) -> Fraction:
    tree = ast.parse(formula, mode="eval")

    def walk(node):
        if isinstance(node, ast.Expression):
            return walk(node.body)
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return Fraction(str(node.value))
        if isinstance(node, ast.Name) and node.id in variables:
            return Fraction(variables[node.id])
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.UAdd, ast.USub)):
            val = walk(node.operand)
            return val if isinstance(node.op, ast.UAdd) else -val
        if isinstance(node, ast.BinOp):
            left, right = walk(node.left), walk(node.right)
            if isinstance(node.op, ast.Add):
                return left + right
            if isinstance(node.op, ast.Sub):
                return left - right
            if isinstance(node.op, ast.Mult):
                return left * right
            if isinstance(node.op, ast.Div):
                return left / right
            if isinstance(node.op, ast.Pow) and right.denominator == 1:
                return left ** int(right)
        raise ValueError(f"formula seat not arithmetic: {ast.dump(node)}")

    return walk(tree)


def load_register_slugs(csv_path):
    """Branch slugs present in the branch-offset register, if given."""
    if not csv_path:
        return None
    with open(csv_path, newline="", encoding="utf-8") as fh:
        return {row["branch"] for row in csv.DictReader(fh) if row.get("branch")}


def validate_manifest(manifest, expected_count=66, register_slugs=None,
                      artifact_names=None):
    """Validate a manifest dict/list. Returns the full report dict."""
    plates = manifest.get("plates") if isinstance(manifest, dict) else manifest
    failures, warnings, per_plate = [], [], []
    if not isinstance(plates, list):
        return {"schema": SCHEMA, "ok": False, "plate_count": 0, "expected_count": expected_count,
                "failures": ["manifest has no plates list"],
                "warnings": [], "plates": [], "orphan_branches": [],
                "orphan_codons": []}
    roster = branch_roster()
    if len(plates) != expected_count:
        failures.append(f"plate count {len(plates)} != {expected_count} "
                        "(count is exact; 66 = C(12,2))")
    seen_branches, used_codons = {}, set()
    for idx, plate in enumerate(plates, 1):
        coord = f"plate[{idx}]"
        plate_failures = []
        if not isinstance(plate, dict):
            failures.append(f"{coord}: not an object")
            continue
        branch = _normalize_branch(plate.get("branch"), roster)
        if branch is None:
            plate_failures.append(f"branch {plate.get('branch')!r} not in "
                                  "the 66-branch roster")
        else:
            coord = f"plate[{idx}] {branch['branch_id']} {branch['name']}"
            if branch["branch_id"] in seen_branches:
                plate_failures.append(
                    f"duplicate branch (first at plate"
                    f"[{seen_branches[branch['branch_id']]}])")
            seen_branches[branch["branch_id"]] = idx
            parent = plate.get("parent_tongue")
            if parent not in (branch["tongue_a"], branch["tongue_b"]):
                plate_failures.append(
                    f"parent_tongue {parent!r} is not one of the branch "
                    f"pair ({branch['tongue_a']}, {branch['tongue_b']})")
            if register_slugs is not None and branch["slug"] not in register_slugs:
                warnings.append(f"{coord}: NOT-SEATED in branch-offset "
                                "register (no offset rows for this pairing)")
        # 777 law: reasoning rides with the assignment, or it does not ship.
        if not str(plate.get("reasoning") or "").strip():
            plate_failures.append("reasoning missing (house 777 law: a "
                                  "value without its reasoning is not shippable)")
        seat = plate.get("codon_seat_01_64")
        if seat is not None:
            if not isinstance(seat, int) or not 1 <= seat <= 64:
                plate_failures.append(f"codon_seat_01_64 {seat!r} outside 1-64")
            else:
                used_codons.add(seat)
                if "bits" in plate and plate["bits"] != seat - 1:
                    plate_failures.append(
                        f"bits {plate['bits']} != seat-1 ({seat - 1}) "
                        "per codon756")
        tuning = plate.get("tuning")
        if not isinstance(tuning, dict):
            plate_failures.append("tuning missing {value, unit, formula}")
        else:
            if not str(tuning.get("unit") or "").strip():
                plate_failures.append("tuning.unit missing")
            formula = tuning.get("formula")
            if not str(formula or "").strip():
                plate_failures.append("tuning.formula missing — a value "
                                      "without its derivation is a claim")
            elif seat is None and ("seat" in str(formula) or "bits" in str(formula)):
                plate_failures.append("tuning.formula uses seat/bits but "
                                      "codon seat is null")
            else:
                try:
                    computed = eval_formula(str(formula), {
                        "seat": seat or 0, "bits": (seat - 1) if seat else 0,
                        "index": idx})
                    stated = Fraction(str(tuning.get("value")))
                    tolerance = tuning.get("tolerance")
                    if tolerance is None:
                        if computed != stated:
                            plate_failures.append(
                                f"tuning value {stated} != formula "
                                f"{formula!r} recomputed {computed} "
                                "(exact rational; state a tolerance for floats)")
                    elif abs(float(computed) - float(stated)) > float(tolerance):
                        plate_failures.append(
                            f"tuning value {stated} outside tolerance "
                            f"{tolerance} of formula {formula!r} "
                            f"recomputed {float(computed)}")
                except (ValueError, ZeroDivisionError, SyntaxError) as err:
                    plate_failures.append(f"tuning formula not recomputable: {err}")
        if artifact_names is not None and plate.get("file"):
            if plate["file"] not in artifact_names:
                plate_failures.append(f"plate file {plate['file']!r} not in artifact")
        per_plate.append({"index": idx, "coordinate": coord,
                          "ok": not plate_failures,
                          "failures": plate_failures})
        failures += [f"{coord}: {f}" for f in plate_failures]
    orphan_branches = [r["branch_id"] + " " + r["name"] for r in roster
                       if r["branch_id"] not in seen_branches] \
        if expected_count == 66 else []
    orphan_codons = sorted(set(range(1, 65)) - used_codons)
    if orphan_branches and len(plates) == expected_count:
        failures.append(f"orphan branches (in roster, no plate): "
                        f"{', '.join(orphan_branches)}")
    return {"schema": SCHEMA, "ok": not failures,
            "plate_count": len(plates), "expected_count": expected_count,
            "failures": failures, "warnings": warnings, "plates": per_plate,
            "orphan_branches": orphan_branches,
            "orphan_codons": orphan_codons}


def validate_artifact(path, expected_count=66, register_slugs=None):
    """Validate a manifest JSON, or a zip carrying manifest + plates.

    MECHANISM: the Empty Share Auditor measures first. A SHELL or
    MISMATCH artifact fails before any manifest is read — B-2's
    39-byte shell is the regression seat.
    """
    path = Path(path)
    audit = audit_share(path)
    if audit["verdict"] in (SHELL, MISMATCH):
        return {"schema": SCHEMA, "ok": False, "plate_count": 0, "expected_count": expected_count,
                "failures": [f"artifact is {audit['verdict']}: "
                             f"{audit['reasoning']}"],
                "warnings": audit["warnings"], "plates": [],
                "orphan_branches": [], "orphan_codons": [],
                "audit": audit}
    if audit["measured"]["magic"] == "zip":
        with zipfile.ZipFile(path) as zf:
            names = zf.namelist()
            manifest_name = next(
                (n for n in names if Path(n).name in
                 ("manifest.json", "BRANCH_PLATES_66.json")), None)
            if manifest_name is None:
                return {"schema": SCHEMA, "ok": False, "plate_count": 0, "expected_count": expected_count,
                        "failures": ["zip carries no manifest.json / "
                                     "BRANCH_PLATES_66.json"],
                        "warnings": [], "plates": [], "orphan_branches": [],
                        "orphan_codons": [], "audit": audit}
            manifest = json.loads(zf.read(manifest_name).decode("utf-8"))
        report = validate_manifest(manifest, expected_count,
                                   register_slugs, artifact_names=set(names))
    else:
        manifest = json.loads(path.read_text(encoding="utf-8"))
        report = validate_manifest(manifest, expected_count, register_slugs)
    report["audit"] = audit
    return report


def main(argv=None) -> int:
    p = argparse.ArgumentParser(
        prog="branch_plates_66.py",
        description="Validate a BRANCH_PLATES_66 manifest (JSON) or "
                    "artifact zip against the 66-branch roster, the "
                    "branch-offset register, and codon756 seats. "
                    "Exit 0 PASS, 1 FAIL, 2 missing input.")
    p.add_argument("path", help="manifest JSON or artifact zip")
    p.add_argument("--expected-count", type=int, default=66)
    p.add_argument("--branch-offsets", metavar="CSV",
                   help="branch_offsets.csv register to join against")
    p.add_argument("--json", action="store_true")
    args = p.parse_args(argv)
    path = Path(args.path).expanduser()
    if not path.is_file():
        print(f"error: not found: {path}", file=sys.stderr)
        return 2
    register = load_register_slugs(args.branch_offsets)
    try:
        report = validate_artifact(path, args.expected_count, register)
    except (json.JSONDecodeError, UnicodeDecodeError) as err:
        print(f"error: manifest not readable JSON: {err}", file=sys.stderr)
        return 1
    if args.json:
        print(json.dumps(report, indent=1, sort_keys=True, ensure_ascii=False))
    else:
        print(f"BRANCH_PLATES_66 {'PASS' if report['ok'] else 'FAIL'}: "
              f"{report['plate_count']}/{report['expected_count']} plates")
        for f in report["failures"]:
            print(f"FAIL: {f}")
        for w in report["warnings"]:
            print(f"warning: {w}")
        if report["orphan_codons"]:
            print(f"orphan codons (no plate seats them): "
                  f"{report['orphan_codons']}")
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())

# 93 — Live, Love, and let Love, Live.
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
