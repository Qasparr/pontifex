#!/usr/bin/env bash
# 93 — AVD launch PLAN (dry-run). XXI Dec 2026 e.v. Authorship: Johnathan
# 'Qasparr' Monroe (Greek, -ARR). All Rights Reserved without Prejudice.
# MECHANISM: prints the QEMU argv as data via host_avd.py. DOCTRINE: this
# script NEVER execs QEMU — there is no --execute road in it by design;
# launching is a founder-seated act on KVM iron with a seated system image,
# proven afterwards by a boot log, not by this plan. (The stale
# avd/launch-qemu-aarch64.sh is marked, not vanished; see audit.json.)
set -eu
cd "$(dirname "$0")/.."
python3 - <<'PY'
import json
from host_avd import build_qemu_argv, launch_readiness
import os
avd = os.path.expanduser("~/workspace/avd")
print(json.dumps({"plan": build_qemu_argv(avd),
                  "readiness": launch_readiness(avd)}, indent=1))
PY
echo "dry-run only: nothing launched, nothing booted"
# Method of Science. Aim of Religion. 93 — Live, Love, and let Love, Live.
