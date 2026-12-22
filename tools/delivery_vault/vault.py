#!/usr/bin/env python3
# =============================================================================
# "Measure, sign, verify — and verify still tells truth after force."
#   — FLAGS, the Delivery Vault spec (B-1), seated by COURT-B B-SPEC-1
#
# Thelemic date: Mon 2026-12-21, Anno V:xii e.n. (2026 e.v.)
# 93.
#
# vault.py — Bleats Gate Ledger + Delivery Vault CLI.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Method of Science, Aim of Religion.
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# SPDX: LicenseRef-EE-ARR-FR-1.2
#
# MECHANISM: protocol BUILD -> DEPOSIT -> HASH -> LEDGER -> DELIVER.
#   A deposit is hashed (SHA-256, streamed), copied write-once into
#   artifacts/ (the canonical copy) and again into its seat
#   (inbox/outbox/blocked/delivered), manifested at manifests/CODE.json,
#   and chained into ledger/chain.jsonl. index.json / index.md are
#   rebuilt atomically (temp file in the same directory + os.replace)
#   under an flock, so a crash leaves the old index or the new one,
#   never half of each.
# DOCTRINE: the Vault records artifact delivery state; the Gate Ledger
#   (~/workspace/gate-ledger/) records gate/refusal events. They are
#   synergy, not duplicates, and are never merged. --force proceeds
#   despite a refusal and notes itself in the entry; it NEVER edits a
#   hash to match. Verify tells truth after force.
#
# CHAIN (COURT-B B-SPEC-1, desk-seated; the pen may revise under
#   schema:2, the old chain marked never vanished):
#     hash = SHA256( bytes.fromhex(prev_hash)
#                    || canonical_json(entry_without_hash) )
#   canonical_json = UTF-8, sorted keys, separators (",", ":"),
#   ensure_ascii=False. Genesis prev_hash = 64 zeros. root_hash in
#   index.json = hash of the last ledger event. Deposit entries are
#   immutable in the chain; later seat changes (delivered, forced
#   re-deposit) append their own chained events, so the chain can be
#   recomputed forever without rewriting history.
#
# CONTENT TEST: Inputs — artifact path + note + seat; retrieval code
#   or file name; global flags exactly as FLAGS prints them.
#   Processes — hash, seat, manifest, chain, atomic index.
#   Outputs — seats + manifests + index; versioned --json per command;
#   exit codes 0 PASS / 1 not-found-or-verify-FAIL / 2 refused
#   without --force. Tolerances — zero: hash equality, or a named
#   failure at its coordinate. --dry-run writes nothing.
#
# 93 — Live, Love, and let Love, Live.
# =============================================================================

# MECHANISM: stdlib only — the vault must run anywhere the founder's
# phone or a bare VM can run python3. fcntl is POSIX; where it is
# absent the lock degrades to a no-op and atomic rename still holds.
import argparse
import hashlib
import json
import os
import shutil
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

try:
    import fcntl
except ImportError:  # pragma: no cover - non-POSIX seat
    fcntl = None

SCHEMA = 1
GENESIS = "0" * 64
SEATS = ("inbox", "outbox", "blocked", "delivered")
ALL_DIRS = SEATS + ("ledger", "manifests", "artifacts", "docs", "scripts")
EXIT_OK, EXIT_FAIL, EXIT_REFUSED = 0, 1, 2


# ---------------------------------------------------------------------------
# DOCTRINE: canonical form is the seal. One serialization, printed here,
# so two honest builds produce the same chain and verify is a proof.
# ---------------------------------------------------------------------------

def canonical_json(obj) -> bytes:
    """UTF-8, sorted keys, no insignificant whitespace."""
    return json.dumps(obj, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False).encode("utf-8")


def chain_hash(prev_hash: str, entry_without_hash: dict) -> str:
    """SHA256(prev_hash_bytes || canonical_json(entry_without_hash))."""
    return hashlib.sha256(
        bytes.fromhex(prev_hash) + canonical_json(entry_without_hash)
    ).hexdigest()


def sha256_file(path: Path) -> str:
    """Streamed SHA-256 — a 100 MB kit never loads whole into memory."""
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def retrieval_code(sha256_hex: str) -> str:
    """FLAGS: first 12 hex of SHA-256, uppercase (48 bits)."""
    return sha256_hex[:12].upper()


def utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


# ---------------------------------------------------------------------------
# MECHANISM: atomic write = temp file in the SAME directory, fsync,
# os.replace. Same directory means same filesystem, so the rename is
# atomic; a crash leaves old or new, never a torn file.
# ---------------------------------------------------------------------------

def atomic_write_bytes(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=str(path.parent), prefix=".tmp-")
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(data)
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


def atomic_copy(src: Path, dst: Path) -> None:
    dst.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=str(dst.parent), prefix=".tmp-")
    try:
        with os.fdopen(fd, "wb") as out, open(src, "rb") as inp:
            shutil.copyfileobj(inp, out, 1024 * 1024)
            out.flush()
            os.fsync(out.fileno())
        os.replace(tmp, dst)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


class VaultLock:
    """Exclusive flock on <root>/.vault.lock for mutating commands.

    DOCTRINE: dry-run and read-only commands take no lock and create
    no file — writing nothing means writing NOTHING, lock included.
    """

    def __init__(self, root: Path):
        self.root = root
        self.fh = None

    def __enter__(self):
        self.root.mkdir(parents=True, exist_ok=True)
        if fcntl is not None:
            self.fh = open(self.root / ".vault.lock", "a+")
            fcntl.flock(self.fh.fileno(), fcntl.LOCK_EX)
        return self

    def __exit__(self, *exc):
        if self.fh is not None:
            fcntl.flock(self.fh.fileno(), fcntl.LOCK_UN)
            self.fh.close()
        return False


class VaultError(Exception):
    """A refusal or failure carrying its exit code and coordinates."""

    def __init__(self, message, exit_code=EXIT_FAIL, candidates=None):
        super().__init__(message)
        self.exit_code = exit_code
        self.candidates = candidates or []


# ---------------------------------------------------------------------------
# MECHANISM: the index is the current state; the chain is the history.
# load() never creates anything. save() rewrites index.json, index.md,
# every manifest, and appends new chain events — all atomically.
# ---------------------------------------------------------------------------

class Vault:
    def __init__(self, root: Path):
        self.root = Path(root)
        self.index_path = self.root / "index.json"
        self.chain_path = self.root / "ledger" / "chain.jsonl"
        self.entries = []          # current-state entry dicts
        self.root_hash = GENESIS
        self._pending_events = []  # chain events not yet appended
        self._load()

    def _load(self):
        if self.index_path.is_file():
            data = json.loads(self.index_path.read_text(encoding="utf-8"))
            if data.get("schema") != SCHEMA:
                raise VaultError(
                    f"index schema {data.get('schema')!r} != {SCHEMA}; "
                    "refusing to guess (lift: migrate under a new schema, "
                    "old chain marked never vanished)", EXIT_REFUSED)
            self.entries = data.get("entries", [])
            self.root_hash = data.get("root_hash", GENESIS)

    # -- seats -------------------------------------------------------------
    def ensure_seats(self):
        for name in ALL_DIRS:
            (self.root / name).mkdir(parents=True, exist_ok=True)

    def seat_path(self, entry) -> Path:
        return self.root / entry["seat"]

    def artifact_path(self, entry) -> Path:
        return self.root / "artifacts" / entry["file"]

    # -- lookup ------------------------------------------------------------
    # DOCTRINE (B-SPEC-1 gap 4): exact code first, then unique file
    # name / name-stem. Ambiguity exits 2 listing candidate codes —
    # the vault never guesses which artifact a man meant.
    def lookup(self, query: str) -> dict:
        q = query.strip()
        for e in self.entries:
            if e["retrieval_code"].upper() == q.upper():
                return e
        for e in self.entries:
            if e["sha256"].upper() == q.upper():
                return e
        matches = [e for e in self.entries
                   if e["file"] == q or Path(e["file"]).stem == q]
        if len(matches) == 1:
            return matches[0]
        if len(matches) > 1:
            codes = [e["retrieval_code"] for e in matches]
            raise VaultError(
                f"ambiguous name {q!r}: {len(matches)} deposits share it; "
                f"retrieve by code: {', '.join(codes)}",
                EXIT_REFUSED, candidates=codes)
        raise VaultError(f"not found: {q!r}", EXIT_FAIL)

    # -- chain -------------------------------------------------------------
    def _append_event(self, event: dict) -> dict:
        """Chain one event: stamp prev_hash, compute hash, queue append."""
        event = dict(event)
        event["prev_hash"] = self.root_hash
        event["hash"] = chain_hash(self.root_hash, event)
        self.root_hash = event["hash"]
        self._pending_events.append(event)
        return event

    def chain_events(self):
        if not self.chain_path.is_file():
            return []
        return [json.loads(line) for line in
                self.chain_path.read_text(encoding="utf-8").splitlines()
                if line.strip()]

    # -- persistence -------------------------------------------------------
    def save(self):
        self.ensure_seats()
        if self._pending_events:
            # MECHANISM: rewrite chain whole via atomic replace rather
            # than append-in-place, so a crash cannot tear the last line.
            existing = (self.chain_path.read_bytes()
                        if self.chain_path.is_file() else b"")
            addition = b"".join(canonical_json(e) + b"\n"
                                 for e in self._pending_events)
            atomic_write_bytes(self.chain_path, existing + addition)
            self._pending_events = []
        index = {"schema": SCHEMA, "root_hash": self.root_hash,
                 "entries": self.entries}
        atomic_write_bytes(
            self.index_path,
            json.dumps(index, indent=1, sort_keys=True,
                       ensure_ascii=False).encode("utf-8") + b"\n")
        atomic_write_bytes(self.root / "index.md",
                           self.render_index_md().encode("utf-8"))
        for e in self.entries:
            atomic_write_bytes(
                self.root / "manifests" / f"{e['retrieval_code']}.json",
                json.dumps(e, indent=1, sort_keys=True,
                           ensure_ascii=False).encode("utf-8") + b"\n")

    def render_index_md(self) -> str:
        lines = ["# Delivery Vault Index", "",
                 f"schema: {SCHEMA}  ", f"root_hash: `{self.root_hash}`", "",
                 "| Code | File | Seat | Bytes | SHA-256 | Note |",
                 "|---|---|---|---|---|---|"]
        for e in self.entries:
            note = e["note"].replace("|", "\\|")
            lines.append(f"| {e['retrieval_code']} | {e['file']} | "
                         f"{e['seat']} | {e['bytes']} | `{e['sha256']}` "
                         f"| {note} |")
        lines += ["", "All Rights Reserved without Prejudice.",
                  "Under the Authority of the Living Man, standing in "
                  "his Reservation.", ""]
        return "\n".join(lines)


# ---------------------------------------------------------------------------
# Commands. Each returns (exit_code, payload_dict, human_lines).
# MECHANISM: one payload shape for --json ({schema, command, ok, ...})
# and human lines derived from it, so the two mouths cannot diverge.
# ---------------------------------------------------------------------------

class Ctx:
    def __init__(self, args):
        self.args = args
        self.verbose = 0 if args.quiet else min(args.verbose, 3)
        self.root = Path(args.vault).expanduser()

    def log(self, level, line):
        if self.verbose >= level and not self.args.json:
            print(line, file=sys.stderr)

    def thought(self, thought, intent, expectation):
        # DOCTRINE: -vvv prints THOUGHT / INTENT / EXPECTATION so the
        # reasoning rides with the act, per the ultra-verbose doctrine.
        self.log(3, f"THOUGHT: {thought}")
        self.log(3, f"INTENT: {intent}")
        self.log(3, f"EXPECTATION: {expectation}")


def public_entry(e, full_hash=False):
    out = dict(e)
    if not full_hash:
        out["sha256"] = e["sha256"][:12] + "…"
    return out


def cmd_init(ctx, args):
    ctx.thought("seats must exist before a deposit can land",
                "create the nine FLAGS seats", "nine directories, no index yet")
    if args.dry_run:
        return EXIT_OK, {"dry_run": True, "would_create": list(ALL_DIRS)}, \
            [f"dry-run: would create seats under {ctx.root}"]
    with VaultLock(ctx.root):
        Vault(ctx.root).ensure_seats()
    return EXIT_OK, {"root": str(ctx.root), "seats": list(ALL_DIRS)}, \
        [f"vault seats ready at {ctx.root}"]


def cmd_deposit(ctx, args):
    src = Path(args.path).expanduser()
    # Path safety (B-SPEC-1 gap 7): the seat file is the BASENAME only;
    # a deposit can never write outside its seat via ../ in the name.
    if not src.is_file():
        raise VaultError(f"not found: {src}", EXIT_FAIL)
    name = src.name
    if name in ("", ".", "..") or "/" in name or "\\" in name:
        raise VaultError(f"refused unsafe file name: {name!r}", EXIT_REFUSED)
    seat = args.seat
    digest = sha256_file(src)
    code = retrieval_code(digest)
    size = src.stat().st_size
    ctx.thought(f"{name} hashes to {digest}",
                f"deposit into {seat}/ under code {code}",
                "canonical + seat copies hash-identical to source")
    vault = Vault(ctx.root)
    ctx.log(1, f"deposit {name} -> {seat}/ ({size} bytes, {len(vault.entries)} entries)")
    ctx.log(2, f"note: {args.note or '(none)'}")
    ctx.log(3, f"sha256={digest} code={code} prev_hash={vault.root_hash}")

    same_hash = [e for e in vault.entries if e["sha256"] == digest]
    same_code = [e for e in vault.entries
                 if e["retrieval_code"] == code and e["sha256"] != digest]
    seat_file = ctx.root / seat / name
    warnings = []
    if same_hash:
        warnings.append(
            f"duplicate content: sha256 already deposited as "
            f"{same_hash[0]['retrieval_code']} ({same_hash[0]['file']})")
    if args.dry_run:
        return EXIT_OK, {"dry_run": True, "retrieval_code": code,
                         "file": name, "seat": f"{seat}/{name}",
                         "bytes": size, "sha256": digest,
                         "warnings": warnings}, \
            [f"dry-run: would deposit {name} as {code} in {seat}/"] + warnings
    if same_code and not args.force:
        raise VaultError(
            f"retrieval-code collision: {code} already seats a different "
            f"artifact ({same_code[0]['file']}); --force seats this one "
            "under its full-hash code", EXIT_REFUSED)
    if same_hash and not args.force:
        raise VaultError(
            f"already deposited: {name} is {same_hash[0]['retrieval_code']} "
            f"in {same_hash[0]['seat']}; --force re-seats it and notes force",
            EXIT_REFUSED)
    if seat_file.exists() and not args.force and not same_hash:
        raise VaultError(
            f"seat file exists: {seat}/{name}; --force overwrites the seat "
            "copy (hashes in the ledger are never edited)", EXIT_REFUSED)

    with VaultLock(ctx.root):
        vault = Vault(ctx.root)  # re-read under lock; state may have moved
        vault.ensure_seats()
        if same_code:  # forced collision: full-hash code, per B-SPEC-1
            code = digest.upper()
            warnings.append(f"code collision forced: seated as {code}")
        note = args.note or ""
        if args.force:
            note = (note + " [force]").strip()
        # Canonical copy is write-once: an existing artifacts/ file with
        # a different hash is never silently replaced, even under force.
        canonical = ctx.root / "artifacts" / name
        if canonical.exists() and sha256_file(canonical) != digest:
            canonical = ctx.root / "artifacts" / f"{code}-{name}"
            warnings.append(f"artifacts/{name} holds different bytes; "
                            f"canonical copy seated as {canonical.name}")
        atomic_copy(src, canonical)
        atomic_copy(src, seat_file)
        if same_hash:
            entry = same_hash[0]
            entry["seat"] = f"{seat}/{name}"
            entry["note"] = note or entry["note"]
            entry["force"] = True
            vault._append_event({
                "schema": SCHEMA, "event": "force-redeposit",
                "retrieval_code": entry["retrieval_code"], "file": name,
                "seat": entry["seat"], "sha256": digest,
                "deposited_utc": utc_now(), "actor": args.actor,
                "force": True, "note": note})
        else:
            entry = {
                "schema": SCHEMA, "retrieval_code": code, "file": name,
                "seat": f"{seat}/{name}", "bytes": size, "sha256": digest,
                "note": note, "deposited_utc": utc_now(),
                "actor": args.actor, "force": bool(args.force),
            }
            chained = vault._append_event(dict(entry, event="deposit"))
            entry["prev_hash"] = chained["prev_hash"]
            entry["hash"] = chained["hash"]
            vault.entries.append(entry)
        vault.save()
    payload = {"retrieval_code": entry["retrieval_code"], "file": name,
               "seat": entry["seat"], "bytes": size, "sha256": digest,
               "root_hash": vault.root_hash, "warnings": warnings}
    return EXIT_OK, payload, \
        [f"deposited {name} as {entry['retrieval_code']} in {entry['seat']}"] \
        + [f"warning: {w}" for w in warnings]


def cmd_list(ctx, args):
    vault = Vault(ctx.root)
    entries = [e for e in vault.entries
               if not args.seat or e["seat"].split("/")[0] == args.seat]
    ctx.thought("list current state from index.json",
                f"seat filter: {args.seat or 'all'}",
                f"{len(entries)} entries")
    ctx.log(1, f"list seat={args.seat or 'all'} count={len(entries)}")
    lines = []
    for e in entries:
        shown = e["sha256"] if args.full_hash else e["sha256"][:12] + "…"
        lines.append(f"{e['retrieval_code']}  {e['seat']}  {e['bytes']}B  "
                     f"{shown}  {e['note']}")
        ctx.log(2, f"  {e['retrieval_code']} {e['file']} {e['bytes']}B {e['note']}")
        ctx.log(3, f"  prev_hash={e.get('prev_hash')} hash={e.get('hash')}")
    return EXIT_OK, {"count": len(entries), "root_hash": vault.root_hash,
                     "entries": [public_entry(e, args.full_hash)
                                 for e in entries]}, lines or ["(empty vault)"]


def cmd_show(ctx, args):
    vault = Vault(ctx.root)
    entry = vault.lookup(args.query)
    ctx.log(1, f"show {entry['retrieval_code']} seat={entry['seat']}")
    lines = [f"{k}: {entry[k]}" for k in
             ("retrieval_code", "file", "seat", "bytes", "sha256", "note",
              "deposited_utc", "actor", "force", "prev_hash", "hash")
             if k in entry]
    return EXIT_OK, {"entry": entry}, lines


def verify_vault(vault: Vault):
    """Return (failures, warnings, checked). Zero tolerance.

    MECHANISM: recompute the chain event by event, check root_hash,
    then hash every seat copy AND canonical copy against the index.
    A failure names its coordinate (code, seat, expected vs actual).
    """
    failures, warnings = [], []
    prev = GENESIS
    for i, event in enumerate(vault.chain_events()):
        body = {k: v for k, v in event.items() if k != "hash"}
        if event.get("prev_hash") != prev:
            failures.append(f"chain[{i}] prev_hash mismatch: "
                            f"expected {prev}, found {event.get('prev_hash')}")
        recomputed = chain_hash(event.get("prev_hash", GENESIS), body)
        if recomputed != event.get("hash"):
            failures.append(f"chain[{i}] hash mismatch: expected "
                            f"{recomputed}, found {event.get('hash')}")
        prev = event.get("hash", prev)
    if vault.entries and prev != vault.root_hash:
        failures.append(f"root_hash mismatch: chain ends {prev}, "
                        f"index claims {vault.root_hash}")
    seen_hashes = {}
    for e in vault.entries:
        if e["sha256"] in seen_hashes:
            warnings.append(f"duplicate content: {e['retrieval_code']} and "
                            f"{seen_hashes[e['sha256']]} share sha256")
        seen_hashes[e["sha256"]] = e["retrieval_code"]
        for label, path in (("seat", vault.seat_path(e)),
                            ("artifacts", vault.artifact_path(e))):
            # artifacts/ may seat a collision copy as CODE-name; accept
            # either coordinate, but one of them must hash true.
            candidates = [path]
            if label == "artifacts":
                candidates.append(vault.root / "artifacts" /
                                  f"{e['retrieval_code']}-{e['file']}")
            present = [p for p in candidates if p.is_file()]
            if not present:
                failures.append(f"{e['retrieval_code']} {label} missing: "
                                f"{path.relative_to(vault.root)}")
                continue
            actual = sha256_file(present[0])
            if actual != e["sha256"]:
                failures.append(
                    f"{e['retrieval_code']} {label} hash mismatch at "
                    f"{present[0].relative_to(vault.root)}: expected "
                    f"{e['sha256']}, actual {actual}")
        manifest = vault.root / "manifests" / f"{e['retrieval_code']}.json"
        if not manifest.is_file():
            failures.append(f"{e['retrieval_code']} manifest missing: "
                            f"manifests/{e['retrieval_code']}.json")
    return failures, warnings, len(vault.entries)


def cmd_verify(ctx, args):
    vault = Vault(ctx.root)
    ctx.thought("recompute chain and every seat hash",
                "verify tells truth, force or no force",
                "PASS only on exact equality everywhere")
    failures, warnings, checked = verify_vault(vault)
    ctx.log(1, f"verify checked={checked} failures={len(failures)}")
    for e in vault.entries:
        ctx.log(2, f"  {e['retrieval_code']} {e['seat']} {e['bytes']}B")
        ctx.log(3, f"  expected={e['sha256']} prev_hash={e.get('prev_hash')}")
    ok = not failures
    lines = [f"verify {'PASS' if ok else 'FAIL'}: {checked} entries, "
             f"root_hash {vault.root_hash}"]
    lines += [f"FAIL: {f}" for f in failures]
    lines += [f"warning: {w}" for w in warnings]
    return (EXIT_OK if ok else EXIT_FAIL), \
        {"ok": ok, "checked": checked, "root_hash": vault.root_hash,
         "failures": failures, "warnings": warnings}, lines


def _check_entry_hash(ctx, vault, entry, args, verb):
    """Shared mismatch gate for retrieve/delivered. Returns actual hash."""
    path = vault.seat_path(entry)
    if not path.is_file():
        raise VaultError(f"{entry['retrieval_code']} seat file missing: "
                        f"{entry['seat']}", EXIT_FAIL)
    actual = sha256_file(path)
    if actual != entry["sha256"] and not args.force:
        raise VaultError(
            f"hash mismatch at {entry['seat']}: expected {entry['sha256']}, "
            f"actual {actual}; {verb} refused without --force "
            "(force proceeds, it never edits the hash)", EXIT_REFUSED)
    return path, actual


def cmd_retrieve(ctx, args):
    vault = Vault(ctx.root)
    entry = vault.lookup(args.query)
    path, actual = _check_entry_hash(ctx, vault, entry, args, "retrieve")
    match = actual == entry["sha256"]
    ctx.thought(f"{entry['retrieval_code']} seated at {entry['seat']}",
                "retrieve by code, hash checked first",
                f"match={match}")
    lines = [f"path: {path}", f"sha256: {actual}",
             f"match: {'yes' if match else 'NO (forced)'}"]
    payload = {"retrieval_code": entry["retrieval_code"], "path": str(path),
               "sha256": actual, "expected_sha256": entry["sha256"],
               "match": match, "forced": bool(args.force and not match)}
    if args.copy_to:
        dst = Path(args.copy_to).expanduser()
        if dst.exists() and not args.force:
            raise VaultError(f"copy target exists: {dst}; --force overwrites",
                             EXIT_REFUSED)
        if not dst.parent.is_dir():
            raise VaultError(f"copy target directory missing: {dst.parent}",
                             EXIT_FAIL)
        if args.dry_run:
            lines.append(f"dry-run: would copy to {dst}")
            payload.update(dry_run=True, copy_to=str(dst))
        else:
            atomic_copy(path, dst)
            lines.append(f"copied to: {dst}")
            payload["copy_to"] = str(dst)
    return EXIT_OK, payload, lines


def cmd_delivered(ctx, args):
    vault = Vault(ctx.root)
    entry = vault.lookup(args.query)
    path, actual = _check_entry_hash(ctx, vault, entry, args, "delivered")
    match = actual == entry["sha256"]
    dst = ctx.root / "delivered" / entry["file"]
    ctx.thought(f"{entry['retrieval_code']} at {entry['seat']}, match={match}",
                "move seat copy to delivered/, chain the event",
                "delivered/ holds the bytes; artifacts/ keeps canonical")
    if args.dry_run:
        return EXIT_OK, {"dry_run": True,
                         "retrieval_code": entry["retrieval_code"],
                         "from": entry["seat"],
                         "to": f"delivered/{entry['file']}", "match": match}, \
            [f"dry-run: would move {entry['seat']} -> delivered/{entry['file']}"]
    if dst.exists() and dst.resolve() != path.resolve() and not args.force:
        raise VaultError(f"delivered seat file exists: delivered/{entry['file']}; "
                         "--force overwrites", EXIT_REFUSED)
    with VaultLock(ctx.root):
        vault = Vault(ctx.root)
        entry = vault.lookup(args.query)
        vault.ensure_seats()
        if path.resolve() != dst.resolve():
            atomic_copy(path, dst)
            path.unlink()  # seat copy moves; canonical copy stays
        note = entry["note"]
        if args.force and not match:
            note = (note + " [force: delivered despite mismatch]").strip()
        entry["seat"] = f"delivered/{entry['file']}"
        entry["note"] = note
        if args.force:
            entry["force"] = True
        vault._append_event({
            "schema": SCHEMA, "event": "delivered",
            "retrieval_code": entry["retrieval_code"], "file": entry["file"],
            "seat": entry["seat"], "sha256": entry["sha256"],
            "actual_sha256": actual, "deposited_utc": utc_now(),
            "actor": args.actor, "force": bool(args.force), "note": note})
        vault.save()
    return EXIT_OK, {"retrieval_code": entry["retrieval_code"],
                     "seat": entry["seat"], "match": match,
                     "root_hash": vault.root_hash}, \
        [f"delivered {entry['retrieval_code']} -> {entry['seat']}"]


def cmd_export(ctx, args):
    vault = Vault(ctx.root)
    if args.format == "json":
        text = json.dumps({"schema": SCHEMA, "root_hash": vault.root_hash,
                           "entries": vault.entries,
                           "chain": vault.chain_events()},
                          indent=1, sort_keys=True, ensure_ascii=False) + "\n"
    else:
        text = vault.render_index_md()
    if args.output:
        dst = Path(args.output).expanduser()
        if dst.exists() and not args.force:
            raise VaultError(f"export target exists: {dst}; --force overwrites",
                             EXIT_REFUSED)
        if args.dry_run:
            return EXIT_OK, {"dry_run": True, "output": str(dst),
                             "format": args.format}, \
                [f"dry-run: would export {args.format} to {dst}"]
        atomic_write_bytes(dst, text.encode("utf-8"))
        return EXIT_OK, {"output": str(dst), "format": args.format,
                         "root_hash": vault.root_hash}, \
            [f"exported {args.format} ledger to {dst}"]
    return EXIT_OK, {"format": args.format, "root_hash": vault.root_hash,
                     "export": text}, [text.rstrip("\n")]


# ---------------------------------------------------------------------------
# CLI. DOCTRINE: global flags go BEFORE the subcommand, exactly as
# FLAGS prints them. -v/-vv/-vvv count; --ultra-verbose = level 3;
# -q overrides verbose; --json is machine-readable and versioned.
# ---------------------------------------------------------------------------

def build_parser():
    p = argparse.ArgumentParser(
        prog="vault.py",
        description="Bleats Delivery Vault — BUILD -> DEPOSIT -> HASH "
                    "-> LEDGER -> DELIVER. Exit 0 PASS, 1 not found / "
                    "verify FAIL, 2 refused without --force.")
    p.add_argument("--vault", default=os.environ.get("VAULT_ROOT", "delivery-vault"),
                   help="vault root (default: $VAULT_ROOT or ./delivery-vault)")
    p.add_argument("--actor", default=os.environ.get("VAULT_ACTOR", "desk"),
                   help="actor recorded in entries (default: $VAULT_ACTOR or desk)")
    p.add_argument("-v", "--verbose", action="count", default=0,
                   help="verbose level; repeat up to -vvv")
    p.add_argument("--ultra-verbose", action="store_true",
                   help="level 3: full hashes, chain, THOUGHT/INTENT/EXPECTATION")
    p.add_argument("-q", "--quiet", action="store_true",
                   help="errors only; overrides verbose")
    p.add_argument("--json", action="store_true", help="machine-readable JSON")
    p.add_argument("--force", action="store_true",
                   help="proceed despite refusal; noted in entry; never edits hash")
    p.add_argument("--dry-run", action="store_true",
                   help="show what would happen; write nothing, move nothing")
    sub = p.add_subparsers(dest="command", required=True)

    sub.add_parser("init", help="create the nine seats")
    sp = sub.add_parser("list", help="list entries")
    sp.add_argument("--seat", choices=SEATS + ("artifacts",))
    sp.add_argument("--full-hash", action="store_true")
    sp = sub.add_parser("show", help="show one entry by code, file name, or name")
    sp.add_argument("query")
    sub.add_parser("verify", help="verify chain + every seat hash (0 PASS, 1 FAIL)")
    sp = sub.add_parser("retrieve", help="retrieve by code or file name")
    sp.add_argument("query")
    sp.add_argument("--copy-to", metavar="PATH")
    sp = sub.add_parser("deposit", help="deposit an artifact (default seat blocked)")
    sp.add_argument("path")
    sp.add_argument("--note", default="")
    sp.add_argument("--seat", choices=SEATS, default="blocked")
    sp = sub.add_parser("delivered", help="mark delivered; moves file to delivered/")
    sp.add_argument("query")
    sp = sub.add_parser("export", help="export ledger")
    sp.add_argument("--format", choices=("md", "json"), default="md")
    sp.add_argument("-o", "--output", metavar="PATH")
    return p


COMMANDS = {"init": cmd_init, "list": cmd_list, "show": cmd_show,
            "verify": cmd_verify, "retrieve": cmd_retrieve,
            "deposit": cmd_deposit, "delivered": cmd_delivered,
            "export": cmd_export}


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    if args.ultra_verbose:
        args.verbose = 3
    ctx = Ctx(args)
    try:
        code, payload, lines = COMMANDS[args.command](ctx, args)
    except VaultError as err:
        if args.json:
            print(json.dumps({"schema": SCHEMA, "command": args.command,
                              "ok": False, "error": str(err),
                              "candidates": err.candidates},
                             sort_keys=True))
        elif not args.quiet or True:  # errors print even under -q (FLAGS)
            print(f"error: {err}", file=sys.stderr)
        return err.exit_code
    if args.json:
        print(json.dumps({"schema": SCHEMA, "command": args.command,
                          "ok": code == EXIT_OK, **payload}, sort_keys=True,
                         ensure_ascii=False))
    elif not args.quiet:
        for line in lines:
            print(line)
    return code


if __name__ == "__main__":
    sys.exit(main())

# 93 — Live, Love, and let Love, Live.
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
