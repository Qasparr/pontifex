#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93 — Do what thou wilt shall be the whole of the Law.

STVB39 Standalone Sandbox — Slice B builder (build_html.py)
A Scientific Illuminist builder of the single-file sandbox face.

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
This builder mentions REBIS only in this credit line.

FOUR-ELEMENT CONTENT TEST
  Inputs:     lineage.json; attestation.py (sealing + pinned head);
              doctrine logo bytes (embedded as a data URI so the
              output stays a single file with zero external loads).
  Processes:  seal the lineage chain; assert head == pinned head
              (build refuses a re-sealed foreign chain); render
              index.html with the sealed manifest embedded as JSON.
  Outputs:    index.html — one file, no external dependencies,
              no network references.
  Tolerances: build FAILS, writing nothing, if the sealed head does
              not equal the pin. Zero tolerance.

Love is the law, love under will. — 93
"""

# MECHANISM: the builder is the only writer of index.html. Hand-editing
# index.html breaks parity with lineage.json + attestation.py, and the
# test suite measures that parity — so the face cannot drift silently
# from the instrument.
# DOCTRINE: built is not wired, and wired is not verified. This builder
# wires; tests/test_slice_b.py verifies; README.md reports each seat
# separately.

from __future__ import annotations

import base64
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import attestation  # noqa: E402

LOGO_PATH = Path.home() / "workspace" / "templates" / "doctrine-logo.png"

TEMPLATE = r"""<!DOCTYPE html>
<!--
93 — Do what thou wilt shall be the whole of the Law.
STVB39 Standalone Sandbox — Slice B: Privilege by Lineage and Attestation
A Scientific Illuminist sandbox of lineage, attestation, and denied privilege.
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice).
dies martis, Anno V:xii e.n. — civil coordinate 2026-12-29.
Sol/Luna face NOT-SEATED: house ephemeris (DE421 via skyfield) could not
run in the build shell; no longitude is guessed.
Classification: Enterprise - Educational - Research and Development
Method of Science, Aim of Religion.
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2 — Source-Available, NOT Open-Source.
Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
Rights Reserved, Without Prejudice. Right of claim hereby reserved and
coined under the authority of the Living Man.
REBIS note: where REBIS SINVSYSV is mentioned in house work, credit is
owed to Carl Gustav Jung, not Freud; simulations suggest, never prove.
MECHANISM: this file is the whole sandbox. No external loads, no
network, deny-by-default privilege, no auto-exec of payload text,
export only as a named attestation after the hash chain verifies.
DOCTRINE: privilege is preserved by lineage and attestation, never by
presence. What cannot prove where it came from does not travel.
Love is the law, love under will. — 93
-->
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; img-src data:; connect-src 'none'; base-uri 'none'; form-action 'none'">
<title>STVB39 Slice B — Privilege by Lineage and Attestation</title>
<style>
  body{font-family:Georgia,serif;margin:2rem auto;max-width:56rem;padding:0 1rem;line-height:1.55;background:#101014;color:#e8e2d4}
  h1,h2{line-height:1.2} code,pre,textarea,input{font-family:ui-monospace,Menlo,Consolas,monospace}
  pre{white-space:pre-wrap;word-break:break-all;background:#1a1a21;padding:1rem;border:1px solid #444}
  textarea{width:100%;min-height:7rem;background:#1a1a21;color:#e8e2d4;border:1px solid #444;padding:.6rem;box-sizing:border-box}
  input{background:#1a1a21;color:#e8e2d4;border:1px solid #444;padding:.45rem;width:100%;box-sizing:border-box}
  button{background:#2a2a35;color:#e8e2d4;border:1px solid #888;padding:.55rem 1rem;margin:.3rem .3rem .3rem 0;cursor:pointer}
  button:disabled{opacity:.4;cursor:not-allowed}
  table{border-collapse:collapse;width:100%} td,th{border:1px solid #444;padding:.4rem;text-align:left;vertical-align:top}
  .deny{color:#ff9c9c}.allow{color:#a8e6a1}.pass{color:#a8e6a1}.fail{color:#ff9c9c}
  img.logo{width:7rem;height:7rem;object-fit:contain;display:block}
  footer{margin-top:3rem;border-top:1px solid #444;padding-top:1rem;font-size:.92rem}
</style>
</head>
<body>
<header>
__LOGO__
<h1>STVB39 Standalone Sandbox — Slice B</h1>
<p><em>Privilege by Lineage and Attestation.</em> A Scientific Illuminist sandbox of lineage, attestation, and denied privilege.</p>
<p>Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice).<br>
dies martis, Anno V:xii e.n. — civil coordinate 2026-12-29. Sol/Luna face NOT-SEATED (house ephemeris could not run in the build shell; no longitude guessed).<br>
Classification: Enterprise • Educational • Research &amp; Development — Method of Science, Aim of Religion.</p>
<p>All Rights Reserved without Prejudice.<br>
Under the Authority of the Living Man, standing in his Reservation.<br>
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause. Source-Available, NOT Open-Source.</p>
<p><strong>Flagpole of Claim and Coinage:</strong> Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.</p>
</header>

<section>
<h2>I. The privilege model — deny by default</h2>
<p>MECHANISM: the table below is rendered from the same policy object the gate enforces. A capability not listed as allowed is denied; there is no escalation path in this file. DOCTRINE: Oz × Duty — the right of export travels only multiplied by the duty of attestation.</p>
<div id="policy"></div>
<p>Nothing executes on load beyond rendering this page's own text. Payload text typed below is inert: it is only ever shown back as text, never run, never parsed as markup, never sent anywhere. Verification and export happen only when you press their buttons.</p>
</section>

<section>
<h2>II. The lineage chain — embedded manifest</h2>
<p>MECHANISM: five entries, hash-chained with SHA-256 over canonical JSON (sorted keys, tight separators, UTF-8). Each entry's hash covers all its fields plus the previous hash; the chain head is pinned. Editing any field, reordering, or re-sealing a changed lineage breaks verification. DOCTRINE: lineage is a chain, not a list — each link answers for the one before it.</p>
<p>Pinned head: <code id="pinned"></code></p>
<div id="manifest"></div>
</section>

<section>
<h2>III. Attestation verifier</h2>
<p><button id="btn-verify" type="button">Verify chain</button>
<button id="btn-tamper" type="button">Tamper a copy and verify (must FAIL)</button></p>
<pre id="verify-out">Not yet verified. Press Verify chain — verification is an act, not an ambience.</pre>
</section>

<section>
<h2>IV. Inert payload seat (no auto-exec, no exec at all)</h2>
<label for="payload">Payload text — held as text only:</label>
<textarea id="payload" placeholder="Type anything. It will not run. It will not be sent. It can only be echoed as text."></textarea>
<p><button id="btn-echo" type="button">Echo as text</button></p>
<pre id="echo-out"></pre>
</section>

<section>
<h2>V. Attested export — the only door out</h2>
<p>MECHANISM: export requires (1) the chain verifying against the pinned head in this session and (2) a named attestor. The export carries its full chain and an attestation hash over its canonical body. Honest label: that hash is an attestation seal, not a PKI signature — no key exists in this slice and none is pretended. DOCTRINE: unsigned export is privilege leaking without lineage. Denied, with reasoning, proof, and lift printed.</p>
<label for="attestor">Attestor name (required):</label>
<input id="attestor" type="text" autocomplete="off" placeholder="Name the witness">
<p><button id="btn-export" type="button">Make attested export</button></p>
<pre id="export-out">No export made. Export is refused until the chain verifies and an attestor is named.</pre>
</section>

<section>
<h2>VI. Four-element content test</h2>
<table>
<tr><th>Element</th><th>This slice</th></tr>
<tr><td>Inputs</td><td>Embedded sealed manifest (founder dictation coordinate, 39-byte stub hash, sealed-repo commit, Gate Ledger chain index, this build); attestor name; inert payload text.</td></tr>
<tr><td>Processes</td><td>Canonical JSON; SHA-256 hash-chain verification against stored hashes and the pinned head; deny-by-default gate; attested export sealing.</td></tr>
<tr><td>Outputs</td><td>Verify verdict with break coordinates; attested export object or a refusal with reasoning, proof, and lift.</td></tr>
<tr><td>Tolerances</td><td>Exact byte equality of canonical form; any single-bit change breaks verification. Zero tolerance. No network, no payload execution, ever.</td></tr>
</table>
<h2>VII. Table of authorities (condensed)</h2>
<table>
<tr><th>Authority</th><th>Seat in this slice</th></tr>
<tr><td>Founder dictation, 2026-12-29</td><td>Commission of Slice B; verbatim wording NOT-SEATED inside the slice, never reconstructed.</td></tr>
<tr><td>39-byte stub, SHA-256 a7fe83ec…f93e4e</td><td>Carried as assigned; stub bytes not supplied in-slice, byte re-measurement NOT-SEATED.</td></tr>
<tr><td>Tritonal-Enclave-MAGVS commit 7ce5f35…</td><td>Sealed-repo lineage; verified by plain read of the main ref, full commit in the manifest.</td></tr>
<tr><td>Gate Ledger CHAIN.md, ENTRY-001…021</td><td>Gate lineage recorded as printed; head ENTRY-021; ledger byte re-verification not claimed.</td></tr>
<tr><td>SP-ARR-001 v1.2 / EE-ARR-FR 1.2</td><td>Rights invocation and license binding, byte-exact in header and footer.</td></tr>
<tr><td>Gate-with-proof order, 2026-12-14</td><td>Every denial prints reasoning, proof, and lift.</td></tr>
</table>
</section>

<footer>
<p>Colophon: generated by build_html.py from lineage.json and attestation.py in this slice; the Python mirror recomputes the identical chain and the test suite measures JS/Python parity. Exclusive authorship as above. Method of Science. Aim of Religion.</p>
<p>Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.</p>
<p>93 — Live, Love, and let Love, Live.</p>
</footer>

<script type="application/json" id="embedded-manifest">__MANIFEST_JSON__</script>
<script>
"use strict";
/* MECHANISM: pure functions between the PURE markers are extracted by
   the test suite and run under Node against the Python mirror, so
   parity is measured, not asserted. DOCTRINE: two banks, one bridge —
   JS and Python weigh the same bytes or there is no proof. */
/*PURE-BEGIN*/
var GENESIS_PREV = "0000000000000000000000000000000000000000000000000000000000000000";
var PRIVILEGE_POLICY = {
  "network": "DENY",
  "external_load": "DENY",
  "auto_exec": "DENY",
  "payload_exec": "DENY",
  "privilege_escalation": "DENY",
  "export_unsigned": "DENY",
  "inspect_manifest": "ALLOW",
  "verify_chain": "ALLOW",
  "export_attested": "ALLOW_AFTER_VERIFY_AND_NAMED_ATTESTOR"
};
function utf8Bytes(str) {
  var out = [];
  for (var i = 0; i < str.length; i++) {
    var c = str.codePointAt(i);
    if (c > 0xffff) i++;
    if (c < 0x80) out.push(c);
    else if (c < 0x800) { out.push(0xc0 | (c >> 6)); out.push(0x80 | (c & 0x3f)); }
    else if (c < 0x10000) { out.push(0xe0 | (c >> 12)); out.push(0x80 | ((c >> 6) & 0x3f)); out.push(0x80 | (c & 0x3f)); }
    else { out.push(0xf0 | (c >> 18)); out.push(0x80 | ((c >> 12) & 0x3f)); out.push(0x80 | ((c >> 6) & 0x3f)); out.push(0x80 | (c & 0x3f)); }
  }
  return out;
}
function sha256Hex(str) {
  /* MECHANISM: self-contained SHA-256 (FIPS 180-4) over the UTF-8
     bytes of the input string. No platform crypto is required, so
     the sandbox verifies identically from a local file anywhere.
     DOCTRINE: the instrument carries its own scale; it borrows no
     authority from the host. */
  var K = [0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2];
  var bytes = utf8Bytes(str);
  var bitLen = bytes.length * 8;
  bytes.push(0x80);
  while (bytes.length % 64 !== 56) bytes.push(0);
  var hi = Math.floor(bitLen / 4294967296), lo = bitLen >>> 0;
  bytes.push((hi >>> 24) & 255, (hi >>> 16) & 255, (hi >>> 8) & 255, hi & 255);
  bytes.push((lo >>> 24) & 255, (lo >>> 16) & 255, (lo >>> 8) & 255, lo & 255);
  var H = [0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19];
  function rotr(x, n) { return (x >>> n) | (x << (32 - n)); }
  var w = new Array(64);
  for (var block = 0; block < bytes.length; block += 64) {
    var t;
    for (t = 0; t < 16; t++) {
      var j = block + t * 4;
      w[t] = ((bytes[j] << 24) | (bytes[j+1] << 16) | (bytes[j+2] << 8) | bytes[j+3]) >>> 0;
    }
    for (t = 16; t < 64; t++) {
      var s0 = (rotr(w[t-15], 7) ^ rotr(w[t-15], 18) ^ (w[t-15] >>> 3)) >>> 0;
      var s1 = (rotr(w[t-2], 17) ^ rotr(w[t-2], 19) ^ (w[t-2] >>> 10)) >>> 0;
      w[t] = (w[t-16] + s0 + w[t-7] + s1) >>> 0;
    }
    var a=H[0],b=H[1],c=H[2],d=H[3],e=H[4],f=H[5],g=H[6],h=H[7];
    for (t = 0; t < 64; t++) {
      var S1 = (rotr(e,6) ^ rotr(e,11) ^ rotr(e,25)) >>> 0;
      var ch = ((e & f) ^ (~e & g)) >>> 0;
      var temp1 = (h + S1 + ch + K[t] + w[t]) >>> 0;
      var S0 = (rotr(a,2) ^ rotr(a,13) ^ rotr(a,22)) >>> 0;
      var maj = ((a & b) ^ (a & c) ^ (b & c)) >>> 0;
      var temp2 = (S0 + maj) >>> 0;
      h=g; g=f; f=e; e=(d+temp1)>>>0; d=c; c=b; b=a; a=(temp1+temp2)>>>0;
    }
    H[0]=(H[0]+a)>>>0; H[1]=(H[1]+b)>>>0; H[2]=(H[2]+c)>>>0; H[3]=(H[3]+d)>>>0;
    H[4]=(H[4]+e)>>>0; H[5]=(H[5]+f)>>>0; H[6]=(H[6]+g)>>>0; H[7]=(H[7]+h)>>>0;
  }
  return H.map(function (x) { return ("00000000" + x.toString(16)).slice(-8); }).join("");
}
function canonical(obj) {
  /* MECHANISM: identical canonical form to the Python mirror —
     sorted keys, tight separators. Strings and integers only in the
     manifest, so no float formatting seam exists between banks. */
  if (obj === null) return "null";
  if (Array.isArray(obj)) return "[" + obj.map(canonical).join(",") + "]";
  if (typeof obj === "object") {
    var keys = Object.keys(obj).sort();
    return "{" + keys.map(function (k) { return JSON.stringify(k) + ":" + canonical(obj[k]); }).join(",") + "}";
  }
  return JSON.stringify(obj);
}
function verifySealed(sealed, pinnedHead) {
  /* MECHANISM: recompute every hash, check prev linkage, seq order,
     and the pinned head. Reasons name the exact break coordinate.
     DOCTRINE: a FAIL provides its proof or it is merely an objection. */
  var reasons = [];
  if (!sealed || sealed.length === 0) return { ok: false, reasons: ["empty chain: no entries to verify"] };
  var prev = GENESIS_PREV;
  for (var i = 0; i < sealed.length; i++) {
    var entry = sealed[i];
    var label = "seq=" + entry.seq + " id=" + entry.id;
    if (entry.seq !== i) reasons.push(label + ": seq out of order, expected " + i);
    if (entry.prev !== prev) reasons.push(label + ": prev break, expected " + prev + ", got " + entry.prev);
    var body = {};
    Object.keys(entry).forEach(function (k) { if (k !== "hash") body[k] = entry[k]; });
    var recomputed = sha256Hex(canonical(body));
    if (recomputed !== entry.hash) reasons.push(label + ": hash break, stored " + entry.hash + ", recomputed " + recomputed + " (tamper or corruption)");
    prev = entry.hash;
  }
  if (pinnedHead && sealed[sealed.length - 1].hash !== pinnedHead) {
    reasons.push("head break: chain head " + sealed[sealed.length - 1].hash + " != pinned head " + pinnedHead + " (re-sealed or foreign chain)");
  }
  return { ok: reasons.length === 0, reasons: reasons };
}
function gate(capability) {
  /* MECHANISM: unknown capability is denied; export_attested is not a
     standing grant. DOCTRINE: every gate prints reasoning, proof, lift. */
  var verdict = Object.prototype.hasOwnProperty.call(PRIVILEGE_POLICY, capability) ? PRIVILEGE_POLICY[capability] : "DENY";
  if (verdict === "ALLOW") return { allowed: true, reasoning: capability + " is read-only inspection/verification.", proof: "PRIVILEGE_POLICY table in index.html / attestation.py.", lift: "n/a — allowed." };
  if (verdict.indexOf("ALLOW_AFTER") === 0) return { allowed: false, reasoning: capability + " opens only through the attested-export act after verification.", proof: "PRIVILEGE_POLICY: ALLOW_AFTER_VERIFY_AND_NAMED_ATTESTOR.", lift: "Verify the chain, name an attestor, then export." };
  return { allowed: false, reasoning: capability + " is denied by default. The sandbox preserves privilege by lineage and attestation; it does not execute, load, connect, or escalate.", proof: "PRIVILEGE_POLICY[" + capability + "] = " + verdict + " (deny-by-default).", lift: "No lift inside this slice. A new slice, separately attested, would be required." };
}
function makeAttestedExport(sealed, pinnedHead, attestor) {
  /* MECHANISM: export exists only as an attested object — chain
     verified against the pin, attestor named, export hash sealing the
     canonical body. Attestation hash, honestly labeled; not a PKI
     signature. DOCTRINE: unsigned export leaks privilege without
     lineage; denied with proof and lift. */
  attestor = (attestor || "").trim();
  if (!attestor) return { ok: false, reasons: ["export refused: attestor unnamed. Reasoning: export without a named witness severs duty from right. Proof: PRIVILEGE_POLICY export_unsigned=DENY. Lift: name the attestor."] };
  var v = verifySealed(sealed, pinnedHead);
  if (!v.ok) return { ok: false, reasons: ["export refused: chain does not verify. Proof: " + v.reasons.join("; ") + ". Lift: restore the sealed manifest byte-for-byte; re-sealing a changed lineage does not lift this gate (pinned head)."] };
  var body = {
    schema: "stub39-slice-b-attested-export/1",
    attestor: attestor,
    note: "",
    chain_head: sealed[sealed.length - 1].hash,
    pinned_head: pinnedHead,
    entries: sealed,
    signature_kind: "attestation-hash (SHA-256 over canonical body); not a PKI signature — no key in this slice"
  };
  body.export_sha256 = sha256Hex(canonical(body));
  return { ok: true, export: body };
}
/*PURE-END*/

/* MECHANISM: page wiring below renders text only. Every dynamic string
   reaches the page through textContent; payload text is never parsed
   as markup and never executed. Buttons are the only triggers.
   DOCTRINE: no auto-exec — acts are willed, witnessed, and named. */
var manifest = JSON.parse(document.getElementById("embedded-manifest").textContent);
var verifiedInSession = false;

function el(tag, text) { var n = document.createElement(tag); n.textContent = text; return n; }

(function renderPolicy() {
  var table = document.createElement("table");
  var head = document.createElement("tr");
  head.appendChild(el("th", "Capability")); head.appendChild(el("th", "Verdict"));
  table.appendChild(head);
  Object.keys(PRIVILEGE_POLICY).sort().forEach(function (cap) {
    var row = document.createElement("tr");
    row.appendChild(el("td", cap));
    var cell = el("td", PRIVILEGE_POLICY[cap]);
    cell.className = PRIVILEGE_POLICY[cap] === "ALLOW" ? "allow" : "deny";
    row.appendChild(cell);
    table.appendChild(row);
  });
  document.getElementById("policy").appendChild(table);
})();

(function renderManifest() {
  document.getElementById("pinned").textContent = manifest.pinned_head;
  var table = document.createElement("table");
  var head = document.createElement("tr");
  ["Seq", "Entry", "Kind", "Standing", "Hash"].forEach(function (h) { head.appendChild(el("th", h)); });
  table.appendChild(head);
  manifest.entries.forEach(function (entry) {
    var row = document.createElement("tr");
    row.appendChild(el("td", String(entry.seq)));
    row.appendChild(el("td", entry.id));
    row.appendChild(el("td", entry.kind));
    row.appendChild(el("td", entry.standing));
    row.appendChild(el("td", entry.hash));
    table.appendChild(row);
  });
  document.getElementById("manifest").appendChild(table);
})();

document.getElementById("btn-verify").addEventListener("click", function () {
  var v = verifySealed(manifest.entries, manifest.pinned_head);
  verifiedInSession = v.ok;
  var out = document.getElementById("verify-out");
  out.className = v.ok ? "pass" : "fail";
  out.textContent = (v.ok ? "VERIFY: PASS" : "VERIFY: FAIL") +
    "\nentries: " + manifest.entries.length +
    "\nhead: " + manifest.entries[manifest.entries.length - 1].hash +
    "\npinned: " + manifest.pinned_head +
    (v.reasons.length ? "\n" + v.reasons.map(function (r) { return " - " + r; }).join("\n") : "\nchain intact; export door may open for a named attestor.");
});

document.getElementById("btn-tamper").addEventListener("click", function () {
  /* MECHANISM: tamper acts on a deep copy only; the embedded manifest
     is never mutated by the demonstration. */
  var copy = JSON.parse(JSON.stringify(manifest.entries));
  copy[1].detail = copy[1].detail + " [tampered]";
  var v = verifySealed(copy, manifest.pinned_head);
  var out = document.getElementById("verify-out");
  out.className = v.ok ? "pass" : "fail";
  out.textContent = "TAMPERED COPY VERIFY: " + (v.ok ? "PASS (UNEXPECTED)" : "FAIL (as required)") +
    "\n" + v.reasons.map(function (r) { return " - " + r; }).join("\n") +
    "\nThe embedded manifest itself was not mutated.";
});

document.getElementById("btn-echo").addEventListener("click", function () {
  document.getElementById("echo-out").textContent =
    document.getElementById("payload").value;
});

document.getElementById("btn-export").addEventListener("click", function () {
  var out = document.getElementById("export-out");
  if (!verifiedInSession) {
    var g = gate("export_attested");
    out.className = "fail";
    out.textContent = "export refused: chain not verified in this session.\nReasoning: " + g.reasoning +
      "\nProof: " + g.proof + "\nLift: " + g.lift;
    return;
  }
  var result = makeAttestedExport(manifest.entries, manifest.pinned_head,
    document.getElementById("attestor").value);
  if (!result.ok) {
    out.className = "fail";
    out.textContent = result.reasons.join("\n");
    return;
  }
  out.className = "pass";
  out.textContent = JSON.stringify(result.export, null, 2);
});
</script>
</body>
</html>
"""


def logo_markup() -> str:
    """MECHANISM: embed the Doctrine logo as a data URI so the output
    is one file with zero external loads. The seated logo file carries
    JPEG bytes under a .png name (measured at build time in-slice);
    the data URI therefore declares image/jpeg. If the logo is absent
    the slot prints NOT-SEATED rather than borrowing a foreign mark.
    DOCTRINE: the seal heads the document, or its absence is confessed
    on the face — never silently substituted."""
    if not LOGO_PATH.exists():
        return "<p>[Doctrine logo slot: NOT-SEATED — logo file absent at build]</p>"
    data = base64.b64encode(LOGO_PATH.read_bytes()).decode("ascii")
    return (
        '<img class="logo" alt="TVRRIS VERITATIS — Doctrine seal" '
        f'src="data:image/jpeg;base64,{data}">'
    )


def build() -> Path:
    manifest = attestation.sealed_manifest()
    head = manifest["entries"][-1]["hash"]
    if head != attestation.PINNED_HEAD:
        raise SystemExit(
            "BUILD REFUSED: sealed head "
            f"{head} != pinned head {attestation.PINNED_HEAD}. "
            "Reasoning: re-sealing a changed lineage must not launder "
            "it into the face. Proof: attestation.PINNED_HEAD. Lift: "
            "restore lineage.json, or re-pin deliberately in a new "
            "attested slice — never silently."
        )
    ok, reasons = attestation.verify_sealed(manifest["entries"])
    if not ok:
        raise SystemExit("BUILD REFUSED: chain does not verify: " + "; ".join(reasons))
    manifest_json = json.dumps(
        manifest, ensure_ascii=False, sort_keys=True, separators=(",", ":")
    ).replace("</", "<\\/")
    html = TEMPLATE.replace("__MANIFEST_JSON__", manifest_json)
    html = html.replace("__LOGO__", logo_markup())
    out = HERE / "index.html"
    out.write_text(html, encoding="utf-8")
    return out


if __name__ == "__main__":
    path = build()
    print(f"built: {path} ({path.stat().st_size} bytes)")
    print(f"pinned head: {attestation.PINNED_HEAD}")

# Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
# Rights Reserved, Without Prejudice. Right of claim hereby reserved and
# coined under the authority of the Living Man.
# Method of Science. Aim of Religion. — 93
