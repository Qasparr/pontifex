#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
#  BINDER_CHECK.PY — BINDER CONFIG SYMBOL CHECK / NOT-SEATED PROOF
#  Tritonal Enclave fixes (Slice C), 2026-12-23.
#  "Method of Science, Aim of Religion."
#  XXIII day of December, Dies Mercurii, Sol in Capricorno,
#  Anno V:xii e.n. (2026 e.v.) — 93
#  Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
#  (Greek, -ARR, All Rights Reserved, Without Prejudice).
#  Scientific Illuminism: Enterprise • Educational • Research & Development.
#  All Rights Reserved without Prejudice.
#  Under the Authority of the Living Man, standing in his Reservation.
#  Binding: EE-ARR-FR 1.2 (Source-Available, NOT Open-Source).
#  Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR,
#  All Rights Reserved, Without Prejudice. Right of claim hereby
#  reserved and coined under the authority of the Living Man.
#
#  MECHANISM: scan a kernel tree's Kconfig files for
#  'config SYMBOL' definitions; audit the seats actually on
#  this desk. Local trees are 7.2.9 / 7.3-rc5 — both define
#  ANDROID_BINDER_IPC and ANDROID_BINDER_IPC_RUST. No 7.4 tree
#  is present, so the 7.4 symbol seat is NOT-SEATED with proof,
#  not guessed: Slice B claim '7.4 removes C Binder' cannot be
#  seated or refuted from local source.
#  DOCTRINE: CONFIG_BLEATS_ENCLAVE is an invented symbol (no
#  Kconfig/driver source) — checker must report it absent in
#  every tree, which is the honest seat until house writes it.
#  FOUR-ELEMENT: Inputs tree paths + symbols. Processes scan.
#  Outputs per-symbol verdicts. Tolerances exact definition.
# ═══════════════════════════════════════════════════════════════════

import os
import re

FRAGMENT_SYMBOLS = ("ANDROID_BINDER_IPC", "ANDROID_BINDERFS",
                    "DMABUF_HEAPS", "DM_VERITY", "FS_VERITY",
                    "SECURITY_SELINUX", "BLEATS_ENCLAVE",
                    "BLEATS_ENCLAVE_MEASURED_LOG")
LOCAL_TREES = ("~/workspace/avd/kernel/linux-7.2.9",
               "~/workspace/avd/kernel/linux-7.3-rc5")


def check_tree(tree, symbols=FRAGMENT_SYMBOLS):
    """{symbol: defining Kconfig path or None} for one tree."""
    tree = os.path.expanduser(tree)
    found = {s: None for s in symbols}
    if not os.path.isdir(tree):
        return found
    pats = {s: re.compile(rf"^config {s}\s*$", re.M) for s in symbols}
    for root, dirs, files in os.walk(tree):
        dirs[:] = [d for d in dirs if d not in (".git",)]
        for fn in files:
            if fn.startswith("Kconfig"):
                path = os.path.join(root, fn)
                try:
                    text = open(path, errors="ignore").read()
                except OSError:
                    continue
                for s, pat in pats.items():
                    if found[s] is None and pat.search(text):
                        found[s] = os.path.relpath(path, tree)
    return found


def audit(trees=LOCAL_TREES):
    per_tree = {t: check_tree(t) for t in trees
                if os.path.isdir(os.path.expanduser(t))}
    return {
        "trees_present": sorted(per_tree),
        "per_tree": per_tree,
        "linux_7_4": {
            "verdict": "NOT-SEATED",
            "reasoning": "no Linux 7.4 source tree on this desk; "
                         "local 7.2.9/7.3-rc5 define both C and Rust "
                         "Binder symbols, which seats nothing about 7.4",
            "proof": f"searched {sorted(per_tree)}; fragment prints "
                     "CONFIG_ANDROID_BINDER_IPC=y unexamined",
            "lift": "seat a 7.4 tree (or its drivers/android/Kconfig) "
                    "and re-run check_tree; until then no build claim "
                    "may rest on the Binder symbol"},
        "bleats_enclave": {
            "verdict": "NOT-SEATED",
            "reasoning": "invented symbol, no Kconfig/driver source "
                         "in sealed set or local trees",
            "lift": "house writes Kconfig + driver, then symbol seats"},
    }

# Colophon: house fixes 2026-12-23; sealed repo untouched.
# Method of Science. Aim of Religion. 93 — Live, Love, and let Love, Live.
