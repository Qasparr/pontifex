#!/usr/bin/env python3
# =============================================================================
# "Prove all things; hold fast that which is good." — 1 Thessalonians 5:21
#
# Thelemic date: Mon 2026-12-21, Anno V:xii e.n. (2026 e.v.)
# 93.
#
# test_delivery_vault.py — parity battery for COURT-B B-SPEC-1..6.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Method of Science, Aim of Religion.
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# SPDX: LicenseRef-EE-ARR-FR-1.2
#
# MECHANISM: every proof COURT-B prints is a test here — round-trip,
#   tamper-one-byte, force-still-tells-truth, duplicate warning,
#   dry-run tree-hash, B-2 shell regression, Marchesi NOT-SEATED,
#   guest-label removal. Real exhibits (B-1/B-2/B-3) are used when
#   present in ~/workspace/user/files and skipped honestly when not.
# DOCTRINE: a gate without proof is a claim; this battery is the proof.
#
# 93 — Live, Love, and let Love, Live.
# =============================================================================

import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent
sys.path.insert(0, str(TOOL))

import branch_plates_66 as bp
import empty_share_auditor as auditor
import null_witness as nw
import vault as vault_mod

FILES = Path.home() / "workspace/user/files"
B1 = FILES / "FLAGS_19_myh7.md"
B2 = FILES / "BRANCH_x5f_PLATES_x5f_66_x5f_CODON_x5f_TUNING_x5f_ARR.zip_21_iah8.html"
B3 = FILES / "MAGVS_x5f_Expanded_x5f_Null_x5f_Tetragrammaton_x5f_Victory_24_y09s.pdf"
B4 = FILES / "downloadfile_11__23_4isy.PDF"


def run_cli(script, *argv):
    return subprocess.run([sys.executable, str(TOOL / script), *argv],
                          capture_output=True, text=True)


def tree_hash(root: Path) -> str:
    h = hashlib.sha256()
    for p in sorted(root.rglob("*")):
        if p.is_file():
            h.update(str(p.relative_to(root)).encode())
            h.update(p.read_bytes())
    return h.hexdigest()


class VaultCase(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name) / "vault"
        self.work = Path(self.tmp.name) / "work"
        self.work.mkdir()

    def tearDown(self):
        self.tmp.cleanup()

    def vault_cli(self, *argv):
        return run_cli("vault.py", "--vault", str(self.root), *argv)

    def make(self, name, data=b"kit bytes\n"):
        p = self.work / name
        p.write_bytes(data)
        return p

    def deposit(self, name="kit.zip", data=b"kit bytes\n", *extra):
        src = self.make(name, data)
        r = run_cli("vault.py", "--vault", str(self.root), "--json",
                    *extra, "deposit", str(src), "--note", "built, awaiting")
        return r


class TestVaultRoundTrip(VaultCase):
    def test_deposit_verify_retrieve_delivered_export(self):
        r = self.deposit()
        self.assertEqual(r.returncode, 0, r.stderr)
        payload = json.loads(r.stdout)
        code = payload["retrieval_code"]
        self.assertEqual(len(code), 12)
        self.assertEqual(code, payload["sha256"][:12].upper())
        # seats + manifest + index all seated
        for seat in ("blocked/kit.zip", "artifacts/kit.zip",
                     f"manifests/{code}.json", "index.json", "index.md",
                     "ledger/chain.jsonl"):
            self.assertTrue((self.root / seat).is_file(), seat)
        self.assertEqual(self.vault_cli("verify").returncode, 0)
        r = self.vault_cli("--json", "show", "kit.zip")
        self.assertEqual(json.loads(r.stdout)["entry"]["retrieval_code"], code)
        out = Path(self.tmp.name) / "got.zip"
        r = self.vault_cli("retrieve", code, "--copy-to", str(out))
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(out.read_bytes(), b"kit bytes\n")
        # copy-to overwrite refused without force
        self.assertEqual(self.vault_cli(
            "retrieve", code, "--copy-to", str(out)).returncode, 2)
        r = self.vault_cli("delivered", code)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertTrue((self.root / "delivered/kit.zip").is_file())
        self.assertFalse((self.root / "blocked/kit.zip").exists())
        self.assertTrue((self.root / "artifacts/kit.zip").is_file())
        self.assertEqual(self.vault_cli("verify").returncode, 0)
        r = self.vault_cli("export", "--format", "json")
        self.assertEqual(r.returncode, 0)
        exported = json.loads(r.stdout)
        self.assertEqual(exported["entries"][0]["seat"], "delivered/kit.zip")
        self.assertEqual(len(exported["chain"]), 2)  # deposit + delivered

    def test_chain_recomputes_from_genesis(self):
        self.deposit()
        self.deposit("second.txt", b"second\n")
        events = [json.loads(l) for l in
                  (self.root / "ledger/chain.jsonl").read_text().splitlines()]
        prev = vault_mod.GENESIS
        for e in events:
            self.assertEqual(e["prev_hash"], prev)
            body = {k: v for k, v in e.items() if k != "hash"}
            self.assertEqual(vault_mod.chain_hash(prev, body), e["hash"])
            prev = e["hash"]
        index = json.loads((self.root / "index.json").read_text())
        self.assertEqual(index["root_hash"], prev)

    def test_tamper_one_byte_verify_fails_naming_seat(self):
        code = json.loads(self.deposit().stdout)["retrieval_code"]
        seat = self.root / "blocked/kit.zip"
        data = bytearray(seat.read_bytes()); data[0] ^= 1
        seat.write_bytes(bytes(data))
        r = self.vault_cli("--json", "verify")
        self.assertEqual(r.returncode, 1)
        failures = json.loads(r.stdout)["failures"]
        self.assertTrue(any(code in f and "blocked/kit.zip" in f
                            for f in failures), failures)
        # retrieve refused without force, proceeds with, verify still truth
        self.assertEqual(self.vault_cli("retrieve", code).returncode, 2)
        self.assertEqual(run_cli("vault.py", "--vault", str(self.root),
                                 "--force", "retrieve", code).returncode, 0)
        self.assertEqual(self.vault_cli("verify").returncode, 1)

    def test_duplicate_and_ambiguous_name(self):
        self.deposit("a.txt", b"same\n")
        r = self.deposit("b.txt", b"same\n")  # same bytes, new name
        self.assertEqual(r.returncode, 2)  # already deposited
        r = run_cli("vault.py", "--vault", str(self.root), "--json",
                    "--force", "deposit", str(self.work / "b.txt"))
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertTrue(json.loads(r.stdout)["warnings"])
        # two deposits, one file name, different bytes -> ambiguous show
        self.deposit("dup.txt", b"one\n")
        r = self.deposit("dup.txt", b"two\n")
        self.assertEqual(r.returncode, 2)  # seat exists
        r = run_cli("vault.py", "--vault", str(self.root), "--json",
                    "--force", "deposit", str(self.work / "dup.txt"))
        self.assertEqual(r.returncode, 0, r.stderr)
        r = self.vault_cli("--json", "show", "dup.txt")
        self.assertEqual(r.returncode, 2)
        self.assertEqual(len(json.loads(r.stdout)["candidates"]), 2)

    def test_dry_run_writes_nothing(self):
        self.deposit()
        before = tree_hash(self.root)
        src = self.make("new.txt", b"new\n")
        r = run_cli("vault.py", "--vault", str(self.root), "--dry-run",
                    "deposit", str(src))
        self.assertEqual(r.returncode, 0)
        code = json.loads(self.vault_cli("--json", "list").stdout)["entries"][0]["retrieval_code"]
        r = run_cli("vault.py", "--vault", str(self.root), "--dry-run",
                    "delivered", code)
        self.assertEqual(r.returncode, 0)
        self.assertEqual(tree_hash(self.root), before)

    def test_code_collision_force_full_hash(self):
        src = self.make("collide.txt", b"collide\n")
        digest = hashlib.sha256(b"collide\n").hexdigest()
        # seed an index entry squatting on the 12-hex code, other bytes
        self.root.mkdir(parents=True)
        fake = {"schema": 1, "retrieval_code": digest[:12].upper(),
                "file": "other.txt", "seat": "blocked/other.txt",
                "bytes": 1, "sha256": "f" * 64, "note": "seed",
                "deposited_utc": "2026-12-21T00:00:00Z", "actor": "test",
                "force": False, "prev_hash": vault_mod.GENESIS,
                "hash": vault_mod.GENESIS}
        (self.root / "index.json").write_text(json.dumps(
            {"schema": 1, "root_hash": vault_mod.GENESIS, "entries": [fake]}))
        r = self.vault_cli("deposit", str(src))
        self.assertEqual(r.returncode, 2)
        r = run_cli("vault.py", "--vault", str(self.root), "--json",
                    "--force", "deposit", str(src))
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(json.loads(r.stdout)["retrieval_code"],
                         digest.upper())

    def test_not_found_and_verbose_doctrine(self):
        self.assertEqual(self.vault_cli("show", "NOPE").returncode, 1)
        self.deposit()
        r = run_cli("vault.py", "--vault", str(self.root), "-vvv", "verify")
        self.assertEqual(r.returncode, 0)
        for word in ("THOUGHT:", "INTENT:", "EXPECTATION:"):
            self.assertIn(word, r.stderr)
        r = run_cli("vault.py", "--vault", str(self.root), "-q", "list")
        self.assertEqual(r.stdout, "")


class TestAuditor(VaultCase):
    def test_shell_mismatch_content_attested(self):
        shell = self.make("PLATES.zip_1.html",
                          b"<html><head></head><body></body></html>")
        self.assertEqual(auditor.audit(shell)["verdict"], "SHELL")
        self.assertEqual(auditor.audit(shell, attested_empty=True)["verdict"],
                         "ATTESTED EMPTY")
        fake_zip = self.make("real.zip", b"plain text wearing a zip name\n")
        self.assertEqual(auditor.audit(fake_zip)["verdict"], "MISMATCH")
        good = self.make("notes.md", b"# content\n")
        self.assertEqual(auditor.audit(good)["verdict"], "CONTENT")
        empty_zip = self.work / "empty.zip"
        with zipfile.ZipFile(empty_zip, "w"):
            pass
        self.assertEqual(auditor.audit(empty_zip)["verdict"], "SHELL")

    def test_shell_auto_seats_blocked(self):
        shell = self.make("PLATES.zip_1.html",
                          b"<html><head></head><body></body></html>")
        r = run_cli("empty_share_auditor.py", "--vault", str(self.root),
                    str(shell))
        self.assertEqual(r.returncode, 1)
        self.assertTrue((self.root / "blocked/PLATES.zip_1.html").is_file())
        self.assertEqual(self.vault_cli("verify").returncode, 0)

    @unittest.skipUnless(B2.is_file(), "B-2 exhibit not landed")
    def test_b2_exhibit_is_shell(self):
        result = auditor.audit(B2)
        self.assertEqual(result["verdict"], "SHELL")
        self.assertEqual(result["measured"]["bytes"], 39)

    @unittest.skipUnless(B1.is_file(), "B-1 exhibit not landed")
    def test_flags_is_content(self):
        self.assertEqual(auditor.audit(B1)["verdict"], "CONTENT")

    @unittest.skipUnless(B3.is_file(), "B-3 exhibit not landed")
    def test_b3_content_four_plate_warnings(self):
        result = auditor.audit(B3)
        self.assertEqual(result["verdict"], "CONTENT")
        self.assertEqual(result["measured"]["pdf"]["images"], 4)
        self.assertEqual(len(result["warnings"]), 4)

    @unittest.skipUnless(B3.is_file() and B4.is_file(), "B-3/B-4 not landed")
    def test_b3_b4_two_codes_in_vault(self):
        codes = set()
        for f in (B3, B4):
            r = run_cli("vault.py", "--vault", str(self.root), "--json",
                        "deposit", str(f), "--note", "Null Witness")
            self.assertEqual(r.returncode, 0, r.stderr)
            codes.add(json.loads(r.stdout)["retrieval_code"])
        self.assertEqual(len(codes), 2)  # one work, two dresses, two codes
        self.assertEqual(self.vault_cli("verify").returncode, 0)


def valid_manifest():
    plates = []
    for i, branch in enumerate(bp.branch_roster(), 1):
        seat = (i - 1) % 64 + 1
        plates.append({
            "branch": branch["branch_id"],
            "parent_tongue": branch["tongue_a"],
            "codon_seat_01_64": seat, "bits": seat - 1,
            "tuning": {"value": str(seat * 2), "unit": "Hz",
                       "formula": "seat * 2"},
            "reasoning": f"plate {i} seats {branch['name']} at codon "
                         f"{seat} because the join is the assignment"})
    return {"schema": 1, "plates": plates}


class TestBranchPlates(VaultCase):
    def test_valid_66_passes(self):
        report = bp.validate_manifest(valid_manifest())
        self.assertTrue(report["ok"], report["failures"])
        self.assertEqual(report["plate_count"], 66)
        self.assertEqual(report["orphan_branches"], [])

    def test_failures_at_coordinates(self):
        m = valid_manifest()
        m["plates"][0]["reasoning"] = ""
        m["plates"][1]["tuning"]["value"] = "999"
        m["plates"][2]["codon_seat_01_64"] = 65
        m["plates"][3]["parent_tongue"] = "Klingon"
        report = bp.validate_manifest(m)
        self.assertFalse(report["ok"])
        joined = "\n".join(report["failures"])
        for needle in ("reasoning missing", "recomputed", "outside 1-64",
                       "parent_tongue"):
            self.assertIn(needle, joined)

    def test_count_exact_and_orphans(self):
        m = valid_manifest()
        m["plates"] = m["plates"][:65]
        report = bp.validate_manifest(m)
        self.assertFalse(report["ok"])
        self.assertTrue(any("plate count 65 != 66" in f
                            for f in report["failures"]))
        self.assertEqual(len(report["orphan_branches"]), 1)

    def test_zip_artifact_and_shell_regression(self):
        zpath = self.work / "BRANCH_PLATES_66.zip"
        with zipfile.ZipFile(zpath, "w") as zf:
            zf.writestr("manifest.json", json.dumps(valid_manifest()))
        self.assertTrue(bp.validate_artifact(zpath)["ok"])
        shell = self.make("BRANCH_PLATES_66.zip_21.html",
                          b"<html><head></head><body></body></html>")
        report = bp.validate_artifact(shell)
        self.assertFalse(report["ok"])
        self.assertIn("SHELL", report["failures"][0])

    @unittest.skipUnless(B2.is_file(), "B-2 exhibit not landed")
    def test_b2_as_landed_fails(self):
        self.assertFalse(bp.validate_artifact(B2)["ok"])


class TestNullWitness(VaultCase):
    def test_entry00_roundtrip_and_fabrication_fails(self):
        measured = {"bytes": 0, "sha256": "a" * 64, "magic": "empty"}
        record = nw.make_entry00(measured, author_seal_ref="CODE123")
        self.assertTrue(nw.validate_entry00(record)["ok"])
        self.assertEqual(nw.audit_line(record),
                         "00 NULL — attested empty, not filled.")
        fabricated = dict(record, caption="invented gloss")
        result = nw.validate_entry00(fabricated)
        self.assertFalse(result["ok"])
        self.assertIn("zero invention", result["failures"][0])

    def test_author_seal_marchesi_not_seated_then_attested(self):
        # COURT-B arithmetic recomputed: NICHOLAS 81, MARCHESI 76.
        result = nw.verify_author_seal("Nicholas Marchesi",
                                       ["Victorist"])
        self.assertEqual(result["provenance_tier"], "NOT-SEATED")
        self.assertEqual(result["weighed_a1z26"]["Nicholas Marchesi"], 157)
        capture = self.make("capture.txt", b"bio capture\n")
        digest = hashlib.sha256(b"bio capture\n").hexdigest()
        result = nw.verify_author_seal("Nicholas Marchesi", ["Victorist"],
                                       capture_path=capture,
                                       capture_sha256=digest)
        self.assertEqual(result["provenance_tier"], "attested capture")
        result = nw.verify_author_seal("Nicholas Marchesi", [],
                                       capture_sha256=digest,
                                       retrieval_code="ABC123")
        self.assertEqual(result["provenance_tier"], "asserted")

    def test_guest_fence(self):
        cells = [{"concept": "VICTORY", "tongue": "Italian",
                  "native": "vittoria", "romanization": "vittoria",
                  "guest": True, "bridge_claimed": False}]
        result = nw.validate_guest_annex(nw.B3_ROSTER_12, "Italian",
                                         cells, "Italy in the bio")
        self.assertTrue(result["ok"], result["failures"])
        unlabelled = [dict(cells[0], guest=False)]
        self.assertFalse(nw.validate_guest_annex(
            nw.B3_ROSTER_12, "Italian", unlabelled, "Italy")["ok"])
        no_native = [dict(cells[0], native="")]
        self.assertFalse(nw.validate_guest_annex(
            nw.B3_ROSTER_12, "Italian", no_native, "Italy")["ok"])
        thirteen = nw.B3_ROSTER_12 + ["Italian"]
        self.assertFalse(nw.validate_guest_annex(
            thirteen, "Italian", cells, "Italy")["ok"])


if __name__ == "__main__":
    unittest.main(verbosity=2)

# 93 — Live, Love, and let Love, Live.
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
