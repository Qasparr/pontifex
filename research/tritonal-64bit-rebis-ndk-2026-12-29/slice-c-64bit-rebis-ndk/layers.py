#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
MULTILAYER ARCHITECTURE — COUNTED LAYERS (Slice C)
XXIX day of December, Dies Martis, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2
MECHANISM: the architecture as data — 7 layers, each with its seat,
its mechanism, its gate, and what it may never do. The diagram in
DESIGN-C.md is rendered from this register; a layer not here does
not print, and a count that drifts fails the tests.
DOCTRINE: Knox is the boundary, never the accelerator and never the
foundation to spend; the word format is the contract every layer
speaks; REBIS coordinates, VESTIGATOR proves, JANVS gates.
93 — Live, Love, and let Love, Live.
"""
LAYERS = [
 # (index, name, seat, mechanism, gate, never)
 (0, "Device boundary", "Knox fuse / Vault (unspent)",
  "deny-first device_gate: SM-S166V excluded by name first",
  "EXCLUDE-SM-S166V / REFUSE-KNOX-SPENT / REFUSE-ROOTED",
  "flash, root, unlock, or impersonate signing on any handset"),
 (1, "NDK core", "src/tritonal64.hpp (C++17, portable)",
  "encode/decode/CRC-8/device_gate mirroring the Python canon",
  "fail-closed ranges + checksum, golden-vector parity",
  "call Knox privileged APIs or spend the fuse"),
 (2, "JNI seat", "src/jni_stub.cpp",
  "thin Java<->native bridge over the core; host stub off-Android",
  "compiles chamber-side; Android seat is a stub, not a claim",
  "smuggle policy into the bridge — policy lives in the core"),
 (3, "Word format", "tritonal64.py (64-bit counted fields)",
  "version/anchor/tonvs/matrix/scalar/vector/seat/verb/reserved/CRC-8",
  "whole-word refusal with reasoning/proof/lift",
  "decode partially or patch a checksum by hand"),
 (4, "REBIS environment", "rebis_env.py (7 seats + coordinator)",
  "route encoded words by seat field to the seven seats",
  "route only inside an invoked run; devoked seats refuse",
  "seat law by coordinator fiat — REBIS coordinates both poles"),
 (5, "Vocare + proof", "rebis_env.py lifecycle + ProofLog",
  "six verbs as outer law; SHA-256 hash-chained append-only log",
  "INVOKE on proof only; CONVOKE seals no witness outside",
  "rewrite a sealed/revoked record — seat a new run"),
 (6, "Application", "caller (chamber now; B/E/M test unit later)",
  "composes words, advokes witnesses, invokes on proof, convokes",
  "test-unit B/E/M only; founder handset excluded by construction",
  "present chamber proof as handset proof"),
]
assert len(LAYERS) == 7 and [l[0] for l in LAYERS] == list(range(7))

def diagram():
    """MECHANISM: ASCII stack rendered from the register, top layer first."""
    lines = []
    for i, name, seat, *_ in reversed(LAYERS):
        lines.append(f"| L{i} {name:<20} {seat:<44} |")
    bar = "+" + "-" * 72 + "+"
    return "\n".join([bar] + lines + [bar])
# 93 — Live, Love, and let Love, Live.
