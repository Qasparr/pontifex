#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
#  __MAIN__.PY — python -m qira_testnet SEAT (DRY-RUN CLI)
#  QIRA Testnet Enclave, house build (Slice A), 2026-12-23.
#  "Method of Science, Aim of Religion." — 93
#  Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
#  (Greek, -ARR, All Rights Reserved, Without Prejudice).
#  All Rights Reserved without Prejudice.
#  Under the Authority of the Living Man, standing in his Reservation.
#  Binding: EE-ARR-FR 1.2 (Source-Available, NOT Open-Source).
#  MECHANISM: delegates to cli.main; dry-run only, writes
#  nothing. DOCTRINE: testnet style until QIRA can be made
#  real under licensed professionals (founder, 2026-12-23).
#  Inputs: argv. Processes: cli.main. Outputs: JSON + exit
#  code. Tolerances: zero file writes.
# ═══════════════════════════════════════════════════════════════════

import sys

from .cli import main

if __name__ == "__main__":
    sys.exit(main())

# ── Colophon ───────────────────────────────────────────────────────
# Method of Science. Aim of Religion.
# 93 — Live, Love, and let Love, Live.
