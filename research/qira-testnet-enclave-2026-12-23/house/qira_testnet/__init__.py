#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
#  __INIT__.PY — QIRA TESTNET ENCLAVE, PUBLIC SEATS
#  QIRA Testnet Enclave, house build (Slice A), 2026-12-23.
#
#  "Method of Science, Aim of Religion."
#  XXIII day of December, Dies Mercurii, Sol in Capricorno,
#  Anno V:xii e.n. (2026 e.v.) — 93
#  Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
#  (Greek, -ARR, All Rights Reserved, Without Prejudice).
#  Scientific Illuminism: Enterprise • Educational •
#  Research & Development.
#  All Rights Reserved without Prejudice.
#  Under the Authority of the Living Man, standing in his Reservation.
#  Binding: EE-ARR-FR 1.2 (Source-Available, NOT Open-Source).
#  Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR,
#  All Rights Reserved, Without Prejudice. Right of claim hereby
#  reserved and coined under the authority of the Living Man.
#
#  MECHANISM: one import surface for the enclave core —
#  ledger, plan, gate refusal, Crown Stop seal seats, and
#  the rehearsal parameters. DOCTRINE: tQIRA testnet units
#  only, $0 token-revenue, licensed professionals before
#  real value; the symbol's t is load-bearing and exported
#  so no caller has to guess it.
#
#  FOUR-ELEMENT CONTENT TEST:
#    Inputs:     import of qira_testnet.
#    Processes:  re-export of core/ledger seats.
#    Outputs:    the names in __all__, nothing else moves.
#    Tolerances: zero side effects at import.
# ═══════════════════════════════════════════════════════════════════

from .core import (  # noqa: F401
    CROWN_STOP_CODON, CROWN_STOP_SEAT, CROWN_STOP_SEATS,
    GENESIS_HASH, NETWORK, SYMBOL, GateRefusal, canonical_bytes,
    crown_stop_seal, verify_crown_stop_seal)
from .ledger import (  # noqa: F401
    EARMARK_DISCLAIMER, EARMARK_PURPOSES, ISSUANCE_ACCOUNT,
    SCHEMA, TESTNET_CAP_TQIRA, Plan, QiraTestnetLedger)

__all__ = [
    "CROWN_STOP_CODON", "CROWN_STOP_SEAT", "CROWN_STOP_SEATS",
    "EARMARK_DISCLAIMER", "EARMARK_PURPOSES", "GENESIS_HASH",
    "ISSUANCE_ACCOUNT", "NETWORK", "SCHEMA", "SYMBOL",
    "TESTNET_CAP_TQIRA", "GateRefusal", "Plan",
    "QiraTestnetLedger", "canonical_bytes", "crown_stop_seal",
    "verify_crown_stop_seal",
]

# ── Colophon ───────────────────────────────────────────────────────
# QIRA Testnet Enclave, Slice A, 2026-12-23.
# Method of Science. Aim of Religion.
# 93 — Live, Love, and let Love, Live.
