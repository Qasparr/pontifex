#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93 — Do what thou wilt shall be the whole of the Law.

STVB39 Standalone Sandbox — Slice B test battery (test_slice_b.py)
A Scientific Illuminist audit of the sandbox, its mirror, and its face.

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice).
dies martis, Anno V:xii e.n. — civil coordinate 2026-12-29.
Sol/Luna face NOT-SEATED (house ephemeris could not run in this shell:
skyfield absent; no longitude guessed).
Classification: Enterprise • Educational • Research & Development
Method of Science, Aim of Religion.

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2
Label: Source-Available, NOT Open-Source.

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
Rights Reserved, Without Prejudice. Right of claim hereby reserved and
coined under the authority of the Living Man.

REBIS note: where REBIS SINVSYSV is mentioned in house work, credit is
owed to Carl Gustav Jung, not Freud; simulations suggest, never prove.

FOUR-ELEMENT CONTENT TEST
  Inputs:     lineage.json, attestation.py, build_html.py output
              index.html, Node (for JS parity, if present).
  Processes:  chain verification, tamper strikes, gate strikes,
              export strikes, single-file/external-reference scan,
              embedded-manifest parity, JS/Python parity under Node.
  Outputs:    unittest verdicts; every FAIL names its coordinate.
  Tolerances: exact equality everywhere; zero tolerance. The Node
              parity seat reports SKIPPED with proof if Node is
              absent — a skip is printed, never vanished.

Love is the law, love under will. — 93
"""

# MECHANISM: tests import the mirror instrument and read the built
# face; they never execute payload text and never touch a network.
# The one subprocess is Node running the extracted PURE functions of
# index.html — our own code, extracted between markers, fed JSON.
# DOCTRINE: proof-enough rule — what proof can settle, proof settles.
# These tests settle chain integrity, denial, export gating, and
# cross-bank parity; judgment seats (verbatim dictation, stub bytes)
# stay NOT-SEATED on the face, outside the test court's reach.

from __future__ import annotations

import copy
import json
import re
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLICE = HERE.parent
sys.path.insert(0, str(SLICE))
import attestation  # noqa: E402

INDEX = SLICE / "index.html"


def embedded_manifest() -> dict:
    html = INDEX.read_text(encoding="utf-8")
    m = re.search(
        r'<script type="application/json" id="embedded-manifest">(.*?)</script>',
        html, re.S,
    )
    assert m, "embedded manifest script block not found in index.html"
    return json.loads(m.group(1).replace("<\\/", "</"))


class TestLineageChain(unittest.TestCase):
    def setUp(self):
        self.manifest = attestation.sealed_manifest()
        self.entries = self.manifest["entries"]

    def test_chain_verifies_against_pin(self):
        ok, reasons = attestation.verify_sealed(self.entries)
        self.assertTrue(ok, reasons)
        self.assertEqual(self.entries[-1]["hash"], attestation.PINNED_HEAD)

    def test_five_entries_in_order(self):
        self.assertEqual(
            [e["id"] for e in self.entries],
            ["founder-dictation-2026-12-29", "stub39",
             "sealed-repo-tritonal-enclave-magvs", "gate-ledger-chain",
             "slice-b-sandbox"],
        )
        self.assertEqual([e["seq"] for e in self.entries], [0, 1, 2, 3, 4])

    def test_stub_coordinate_carried_exactly(self):
        stub = self.entries[1]
        self.assertEqual(stub["bytes"], 39)
        self.assertEqual(
            stub["sha256"],
            "a7fe83ec64bb23eb28090598db3d166ed98e52e39d1afbbfd74c579553f93e4e",
        )

    def test_sealed_repo_commit_prefix(self):
        commit = self.entries[2]["commit"]
        self.assertTrue(commit.startswith("7ce5f35"), commit)
        self.assertEqual(len(commit), 40)

    def test_gate_ledger_head_and_count(self):
        gate = self.entries[3]
        self.assertEqual(gate["entry_count"], 21)
        self.assertEqual(len(gate["as_filed"]), 21)
        self.assertEqual(gate["as_filed"][0][0], "ENTRY-001-meta-ai-claims.md")
        self.assertEqual(gate["as_filed"][-1][0],
                         "ENTRY-021-exhibit-e-policy-safety.md")
        self.assertEqual(gate["head_sha256"], gate["as_filed"][-1][1])
        self.assertEqual(
            gate["head_sha256"],
            "06a85301152144268729b637206f42eddfc3c52395fd1d0d7a6e95b978e68d51",
        )

    def test_tamper_any_field_breaks_verify(self):
        for i in range(len(self.entries)):
            tampered = copy.deepcopy(self.entries)
            tampered[i]["detail"] += " [tampered]"
            ok, reasons = attestation.verify_sealed(tampered)
            self.assertFalse(ok, f"tamper at seq {i} went undetected")
            self.assertTrue(any("hash break" in r for r in reasons), reasons)

    def test_reorder_breaks_verify(self):
        tampered = copy.deepcopy(self.entries)
        tampered[1], tampered[2] = tampered[2], tampered[1]
        ok, _ = attestation.verify_sealed(tampered)
        self.assertFalse(ok)

    def test_resealed_foreign_chain_fails_pin(self):
        raw = attestation.load_lineage()["entries"]
        raw[1] = dict(raw[1], detail="forged stub story")
        foreign = attestation.seal_entries(raw)
        # Internally consistent, but not the pinned lineage.
        ok_unpinned, _ = attestation.verify_sealed(foreign, pinned_head=None)
        self.assertTrue(ok_unpinned)
        ok_pinned, reasons = attestation.verify_sealed(foreign)
        self.assertFalse(ok_pinned)
        self.assertTrue(any("head break" in r for r in reasons), reasons)


class TestPrivilegeGate(unittest.TestCase):
    def test_deny_by_default_table(self):
        for cap in ["network", "external_load", "auto_exec", "payload_exec",
                    "privilege_escalation", "export_unsigned"]:
            self.assertEqual(attestation.PRIVILEGE_POLICY[cap], "DENY", cap)
            allowed, reasoning, proof, lift = attestation.gate(cap)
            self.assertFalse(allowed, cap)
            self.assertTrue(reasoning and proof and lift, cap)

    def test_unknown_capability_denied(self):
        allowed, _, proof, _ = attestation.gate("teleport_to_moon")
        self.assertFalse(allowed)
        self.assertIn("DENY", proof)

    def test_inspection_allowed(self):
        for cap in ["inspect_manifest", "verify_chain"]:
            allowed, *_ = attestation.gate(cap)
            self.assertTrue(allowed, cap)

    def test_export_attested_is_not_standing_grant(self):
        allowed, _, _, lift = attestation.gate("export_attested")
        self.assertFalse(allowed)
        self.assertIn("attestor", lift)


class TestAttestedExport(unittest.TestCase):
    def setUp(self):
        self.entries = attestation.sealed_manifest()["entries"]

    def test_unsigned_export_refused(self):
        export, reasons = attestation.make_attested_export(self.entries, "  ")
        self.assertIsNone(export)
        self.assertIn("attestor unnamed", reasons[0])

    def test_tampered_chain_export_refused(self):
        tampered = copy.deepcopy(self.entries)
        tampered[0]["detail"] = "rewritten history"
        export, reasons = attestation.make_attested_export(tampered, "Witness")
        self.assertIsNone(export)
        self.assertIn("does not verify", reasons[0])

    def test_attested_export_round_trips(self):
        export, reasons = attestation.make_attested_export(
            self.entries, "Slice B Witness", note="parity strike")
        self.assertEqual(reasons, [])
        self.assertEqual(export["chain_head"], attestation.PINNED_HEAD)
        ok, vreasons = attestation.verify_export(export)
        self.assertTrue(ok, vreasons)

    def test_edited_export_breaks(self):
        export, _ = attestation.make_attested_export(self.entries, "Witness")
        export["attestor"] = "Impostor"
        ok, reasons = attestation.verify_export(export)
        self.assertFalse(ok)
        self.assertTrue(any("export_sha256" in r for r in reasons), reasons)


class TestSingleFileFace(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = INDEX.read_text(encoding="utf-8")

    def test_no_external_references(self):
        # MECHANISM: the face must carry no road out — no web URLs, no
        # external script/style/image loads (the embedded logo data URI
        # is the sole permitted src), no network or dynamic-code calls.
        for token in ["http://", "https://", "<link", "fetch(",
                      "XMLHttpRequest", "WebSocket", "eval(", "Function(",
                      "innerHTML", "document.write", "import("]:
            self.assertNotIn(token, self.html, f"forbidden token present: {token}")
        for src in re.findall(r'src="([^"]*)"', self.html):
            self.assertTrue(src.startswith("data:image/"),
                            f"non-data src present: {src[:60]}")
        self.assertNotIn('href="', self.html)

    def test_csp_denies_by_default(self):
        self.assertIn("default-src 'none'", self.html)
        self.assertIn("connect-src 'none'", self.html)

    def test_no_auto_exec_hooks(self):
        for token in ["onload=", "DOMContentLoaded", "setTimeout", "setInterval"]:
            self.assertNotIn(token, self.html, token)
        # Verification/export are button acts, wired by id.
        for btn in ["btn-verify", "btn-tamper", "btn-export", "btn-echo"]:
            self.assertIn(f'id="{btn}"', self.html)

    def test_embedded_manifest_matches_mirror(self):
        embedded = embedded_manifest()
        mirror = attestation.sealed_manifest()
        self.assertEqual(embedded, mirror)
        ok, reasons = attestation.verify_sealed(embedded["entries"])
        self.assertTrue(ok, reasons)

    def test_doctrine_face_present(self):
        for phrase in [
            "All Rights Reserved without Prejudice.",
            "Under the Authority of the Living Man, standing in his Reservation.",
            "EE-ARR-FR 1.2",
            "Flagpole of Claim and Coinage",
            "Method of Science",
            "93 — Live, Love, and let Love, Live.",
            "NOT-SEATED",
        ]:
            self.assertIn(phrase, self.html, phrase)


class TestJsParity(unittest.TestCase):
    """MECHANISM: extract the PURE functions from the built face and run
    them under Node on the embedded manifest plus tamper/export strikes.
    DOCTRINE: parity measured across banks, or the bridge is a claim."""

    def test_js_mirror_parity(self):
        node = shutil.which("node")
        if node is None:
            self.skipTest("Node absent in this shell — JS parity seat "
                          "SKIPPED with proof, not vanished; Python "
                          "mirror verdicts above stand on their own.")
        html = INDEX.read_text(encoding="utf-8")
        m = re.search(r"/\*PURE-BEGIN\*/(.*?)/\*PURE-END\*/", html, re.S)
        self.assertIsNotNone(m, "PURE markers not found in index.html")
        harness = m.group(1) + """
const manifest = JSON.parse(process.argv[1]);
const out = {};
out.sha_empty = sha256Hex("");
out.sha_abc = sha256Hex("abc");
out.verify = verifySealed(manifest.entries, manifest.pinned_head);
const tampered = JSON.parse(JSON.stringify(manifest.entries));
tampered[1].detail += " [tampered]";
out.tamper = verifySealed(tampered, manifest.pinned_head);
out.gate_network = gate("network");
out.gate_unknown = gate("teleport_to_moon");
out.export_unsigned = makeAttestedExport(manifest.entries, manifest.pinned_head, "  ");
out.export_attested = makeAttestedExport(manifest.entries, manifest.pinned_head, "Slice B Witness");
console.log(JSON.stringify(out));
"""
        manifest = embedded_manifest()
        proc = subprocess.run(
            [node, "-e", harness, json.dumps(manifest)],
            capture_output=True, text=True, timeout=30,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        out = json.loads(proc.stdout)
        # FIPS 180-4 known vectors.
        self.assertEqual(
            out["sha_empty"],
            "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855")
        self.assertEqual(
            out["sha_abc"],
            "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad")
        self.assertTrue(out["verify"]["ok"], out["verify"])
        self.assertFalse(out["tamper"]["ok"])
        self.assertFalse(out["gate_network"]["allowed"])
        self.assertFalse(out["gate_unknown"]["allowed"])
        self.assertFalse(out["export_unsigned"]["ok"])
        self.assertTrue(out["export_attested"]["ok"])
        # Cross-bank export parity: JS export hash == Python export hash
        # for the same attestor and empty note.
        py_export, _ = attestation.make_attested_export(
            manifest["entries"], "Slice B Witness")
        self.assertEqual(out["export_attested"]["export"]["export_sha256"],
                         py_export["export_sha256"])


if __name__ == "__main__":
    unittest.main(verbosity=2)

# Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
# Rights Reserved, Without Prejudice. Right of claim hereby reserved and
# coined under the authority of the Living Man.
# Method of Science. Aim of Religion. — 93
