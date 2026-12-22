#!/usr/bin/env python3
# =============================================================================
# "No proof is not proof, and empty is not filled by invention."
#   — Null Witness / Tetragrammaton / Victory (B-3), via COURT-B
#
# Thelemic date: Mon 2026-12-21, Anno V:xii e.n. (2026 e.v.)
# 93.
#
# empty_share_auditor.py — the Empty Share Auditor (COURT-B B-SPEC-3).
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Method of Science, Aim of Religion.
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# SPDX: LicenseRef-EE-ARR-FR-1.2
#
# MECHANISM: measure, don't trust the name. Byte count, magic vs
#   extension, HTML visible-text length, PDF page/text/image
#   inventory, zip central directory. Exhibit A is B-2
#   BRANCH_PLATES_66...zip....html: 39 bytes of empty HTML shell
#   wearing a zip-of-plates name. The name promised; the bytes did
#   not deliver. This auditor is the seat that catches that on
#   arrival, before a court has to.
# DOCTRINE: classification is one of CONTENT / ATTESTED EMPTY
#   (measured empty AND the empty label seated by the depositor) /
#   SHELL (claims content, measures empty) / MISMATCH (name vs
#   magic). An unlabelled empty is a SHELL, never quietly CONTENT:
#   empty is attested or it is a failure, there is no third reading.
#   SHELL/MISMATCH auto-seat in the Vault blocked/ seat when
#   --vault is given, measurement as the note.
#
# CONTENT TEST: Inputs — any deposited file / share capture + its
#   claimed type. Processes — measure and classify, thresholds
#   printed. Outputs — verdict + measurements + hash.
#   Tolerances — exact counts; HTML visible text = 0 chars under a
#   content-claiming name is a SHELL.
# PROOF: B-2 -> SHELL; B-3 -> CONTENT with 4 uncaptioned-plate
#   warnings; FLAGS -> CONTENT. Kill: a measured-empty file
#   classified CONTENT.
#
# 93 — Live, Love, and let Love, Live.
# =============================================================================

import argparse
import hashlib
import html
import json
import re
import sys
import zipfile
from pathlib import Path

SCHEMA = 1
CONTENT, ATTESTED_EMPTY, SHELL, MISMATCH = (
    "CONTENT", "ATTESTED EMPTY", "SHELL", "MISMATCH")

# MECHANISM: magic sniffing by leading bytes — the file's own testimony,
# weighed against the name's claim. Order matters: zip and pdf first.
MAGICS = [
    ("pdf", lambda b: b.startswith(b"%PDF-")),
    ("zip", lambda b: b.startswith((b"PK\x03\x04", b"PK\x05\x06", b"PK\x07\x08"))),
    ("png", lambda b: b.startswith(b"\x89PNG\r\n\x1a\n")),
    ("jpeg", lambda b: b.startswith(b"\xff\xd8\xff")),
    ("gif", lambda b: b.startswith((b"GIF87a", b"GIF89a"))),
    ("html", lambda b: b.lstrip().lower().startswith(
        (b"<!doctype html", b"<html", b"<head", b"<body"))),
]
EXT_KIND = {".pdf": "pdf", ".zip": "zip", ".png": "png", ".jpg": "jpeg",
            ".jpeg": "jpeg", ".gif": "gif", ".html": "html", ".htm": "html",
            ".md": "text", ".txt": "text", ".json": "text", ".csv": "text"}


def sniff(data: bytes) -> str:
    if not data:
        return "empty"
    for kind, test in MAGICS:
        if test(data[:512]):
            return kind
    try:
        data.decode("utf-8")
        return "text"
    except UnicodeDecodeError:
        return "binary"


def claimed_kind(path: Path, claimed_type=None) -> str:
    """What the name (or the depositor) claims this file is.

    DOCTRINE: a name like BRANCH_PLATES_66...zip_21_iah8.html claims
    zip in its body even though .html is its extension — the claim
    rides in the whole name, so the whole name is read.
    """
    if claimed_type:
        return claimed_type.lower()
    name = path.name.lower()
    if ".zip" in name or name.endswith(".zip"):
        return "zip"
    return EXT_KIND.get(path.suffix.lower(), "unknown")


def html_visible_text(data: bytes) -> str:
    text = data.decode("utf-8", errors="replace")
    text = re.sub(r"(?is)<(script|style)\b.*?</\1>", " ", text)
    text = re.sub(r"(?s)<[^>]+>", " ", text)
    return re.sub(r"\s+", " ", html.unescape(text)).strip()


def pdf_inventory(data: bytes) -> dict:
    """Page/text/image inventory from the raw object markers.

    MECHANISM: /Type /Page (not /Pages) counts pages; /Subtype /Image
    counts plate images; Tj/TJ operators witness a text layer. This
    is an inventory, not a render — a plate with no caption in the
    text layer is warned, never invented a caption for.
    """
    pages = len(re.findall(rb"/Type\s*/Page(?![s\w])", data))
    # MECHANISM: a plate image with transparency carries an SMask
    # companion XObject (DeviceGray), also /Subtype /Image. Counting
    # raw markers double-counts plates (B-3: 8 markers, 4 plates).
    # Seat the SMask targets and exclude them; what remains is plates.
    smask_targets = {int(n) for n in re.findall(rb"/SMask\s+(\d+)\s+\d+\s+R", data)}
    image_objects = [int(n) for n in re.findall(
        rb"(\d+)\s+\d+\s+obj\b[^>]*?/Subtype\s*/Image", data, re.S)]
    if image_objects:
        images = len([n for n in image_objects if n not in smask_targets])
    else:  # compressed object streams: fall back to marker count
        images = len(re.findall(rb"/Subtype\s*/Image", data))
    text_ops = len(re.findall(rb"\b(Tj|TJ)\b", data))
    return {"pages": pages, "images": images, "text_operators": text_ops}


def zip_inventory(path: Path) -> dict:
    try:
        with zipfile.ZipFile(path) as zf:
            infos = zf.infolist()
            return {"entries": len(infos),
                    "names": [i.filename for i in infos],
                    "uncompressed_bytes": sum(i.file_size for i in infos),
                    "bad_entry": zf.testzip()}
    except zipfile.BadZipFile as err:
        return {"entries": 0, "names": [], "uncompressed_bytes": 0,
                "error": str(err)}


def audit(path, claimed_type=None, attested_empty=False) -> dict:
    """Measure one file and classify it. Pure: writes nothing."""
    path = Path(path)
    data = path.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    kind = sniff(data)
    claim = claimed_kind(path, claimed_type)
    measured = {"bytes": len(data), "sha256": digest, "magic": kind,
                "claimed": claim, "name": path.name}
    warnings = []

    if kind == "html":
        visible = html_visible_text(data)
        measured["html_visible_text_chars"] = len(visible)
    if kind == "pdf":
        inv = pdf_inventory(data)
        measured["pdf"] = inv
        for i in range(1, inv["images"] + 1):
            warnings.append(f"plate image {i}: caption not verified in "
                            "text layer (uncaptioned-plate warning)")
    if kind == "zip":
        measured["zip"] = zip_inventory(path)
    if kind == "text":
        measured["text_chars"] = len(data.decode("utf-8", "replace").strip())

    # -- classification, thresholds printed in the reasoning -----------
    def verdict(v, reasoning):
        return {"schema": SCHEMA, "verdict": v, "reasoning": reasoning,
                "measured": measured, "warnings": warnings,
                "thresholds": "html visible text = 0 chars under a "
                              "content claim -> SHELL; 0 bytes unlabelled "
                              "-> SHELL; magic != claimed kind -> MISMATCH"}

    empty_measured = (
        len(data) == 0
        or (kind == "html" and measured["html_visible_text_chars"] == 0)
        or (kind == "text" and measured["text_chars"] == 0)
        or (kind == "zip" and measured["zip"]["uncompressed_bytes"] == 0)
        or (kind == "pdf" and measured["pdf"]["pages"] == 0))
    if empty_measured:
        if attested_empty:
            return verdict(ATTESTED_EMPTY,
                           "measured empty and the empty label is seated "
                           "by the depositor; empty is not filled by invention")
        return verdict(SHELL,
                       f"claims {claim} but measures empty "
                       f"({len(data)} bytes, magic {kind}); unlabelled "
                       "empty is a shell, not content")
    if claim not in ("unknown", kind) and not (claim == "text" and kind == "html"):
        return verdict(MISMATCH,
                       f"name claims {claim}, magic measures {kind}; "
                       "the name and the bytes part company")
    if kind == "pdf" and measured["pdf"]["text_operators"] == 0 \
            and measured["pdf"]["images"] == 0:
        return verdict(SHELL, "PDF pages carry neither text nor images")
    return verdict(CONTENT,
                   f"magic {kind} agrees with claim {claim}; "
                   f"{len(data)} bytes measured")


def main(argv=None) -> int:
    p = argparse.ArgumentParser(
        prog="empty_share_auditor.py",
        description="Measure a share/deposit and classify it: CONTENT / "
                    "ATTESTED EMPTY / SHELL / MISMATCH. Exit 0 for "
                    "CONTENT/ATTESTED EMPTY, 1 for SHELL/MISMATCH, "
                    "2 for missing input.")
    p.add_argument("path")
    p.add_argument("--claimed-type", help="override the name's claim (zip/pdf/html/text/...)")
    p.add_argument("--attested-empty", action="store_true",
                   help="seat the ATTESTED EMPTY label for a measured-empty share")
    p.add_argument("--json", action="store_true")
    p.add_argument("--vault", metavar="ROOT",
                   help="auto-seat SHELL/MISMATCH in this vault's blocked/ seat")
    args = p.parse_args(argv)
    path = Path(args.path).expanduser()
    if not path.is_file():
        print(f"error: not found: {path}", file=sys.stderr)
        return 2
    result = audit(path, args.claimed_type, args.attested_empty)
    if args.vault and result["verdict"] in (SHELL, MISMATCH):
        # MECHANISM: the auditor seats its own exhibit — blocked/,
        # measurement as note — through the vault's own deposit path,
        # so the chain records why the artifact is held.
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import vault as vault_mod
        v = vault_mod.Vault(Path(args.vault).expanduser())
        note = (f"Empty Share Auditor: {result['verdict']} — "
                f"{result['reasoning']} sha256={result['measured']['sha256']}")
        if not any(e["sha256"] == result["measured"]["sha256"]
                   for e in v.entries):
            ns = argparse.Namespace(
                vault=args.vault, actor="empty-share-auditor", verbose=0,
                quiet=True, json=False, force=False, dry_run=False,
                path=str(path), note=note, seat="blocked")
            code, payload, _ = vault_mod.cmd_deposit(
                vault_mod.Ctx(ns), ns)
            result["seated_blocked"] = payload if code == 0 else None
        else:
            result["seated_blocked"] = "already in vault"
    if args.json:
        print(json.dumps(result, indent=1, sort_keys=True, ensure_ascii=False))
    else:
        m = result["measured"]
        print(f"{result['verdict']}: {m['name']} ({m['bytes']} bytes, "
              f"magic {m['magic']}, claimed {m['claimed']})")
        print(f"sha256: {m['sha256']}")
        print(f"reasoning: {result['reasoning']}")
        for w in result["warnings"]:
            print(f"warning: {w}")
        if result.get("seated_blocked"):
            print(f"seated in blocked/: {result['seated_blocked']}")
    return 0 if result["verdict"] in (CONTENT, ATTESTED_EMPTY) else 1


if __name__ == "__main__":
    sys.exit(main())

# 93 — Live, Love, and let Love, Live.
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
