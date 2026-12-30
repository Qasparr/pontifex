#!/usr/bin/env python3
# verify_fragments.py — Kconfig symbol court for the house kernel lanes.
# A Scientific Illuminist instrument of the Enclave kernel lanes.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XXX day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
# Classification: Enterprise · Educational · Research & Development
# Method of Science, Aim of Religion.  93
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# SPDX: LicenseRef-EE-ARR-FR-1.2
#
# MECHANISM: build a symbol index from every Kconfig* file in the
#   7.3-rc5 tree (both `config X` and `menuconfig X` seats — a
#   menuconfig is a real symbol; counting only `config` would print
#   false absences for NET, DRM, USB_GADGET and their kin), then
#   court every CONFIG_ line in both house fragments against it.
# DOCTRINE: a symbol listed from memory is a claim, not a seat.
#   Every symbol proves itself at the Anchorage (the tree) or prints
#   as MISSING with its reasoning. 7.4 delta seats carry a
#   SEAT-PENDING-7.4 marker in the fragment and are reported in
#   their own court: present-in-7.3 is recorded, but their 7.4
#   standing stays source-verification-pending until a 7.4 tree
#   lands on this desk. Nothing is silently passed.
# Inputs:  house-7.3.fragment, house-7.4.fragment, 7.3-rc5 Kconfig tree.
# Processes: index -> parse -> court -> JSON + Markdown proof.
# Outputs: verify-proof.json, verify-proof.md (beside this script).
# Tolerances: exit 0 only if zero unmarked symbols are missing from
#   the 7.3 tree. Pending-7.4 seats never fail this court and never
#   pass it either — they are printed as pending, with their lift.
#
# Chamber boundary: read-only over the kernel tree. No handset, no
# flash, no root, no Knox spend is touched or implied by this court.

import json
import pathlib
import re
import sys
from collections import defaultdict

HERE = pathlib.Path(__file__).resolve().parent
KERNEL_TREE = pathlib.Path.home() / "workspace/avd/kernel/linux-7.3-rc5"
FRAGMENTS = ["house-7.3.fragment", "house-7.4.fragment"]

CONFIG_LINE = re.compile(r"^CONFIG_([A-Z0-9_]+)=(.*)$")
NOT_SET_LINE = re.compile(r"^# CONFIG_([A-Z0-9_]+) is not set$")
PENDING_LINE = re.compile(r"^# SEAT-PENDING-7\.4: CONFIG_([A-Z0-9_]+)")
KCONFIG_DEF = re.compile(r"^(?:menu)?config\s+([A-Za-z0-9_]+)\s*$")


def build_index(tree: pathlib.Path) -> dict:
    """MECHANISM: one pass over every Kconfig* file; symbol -> [files].
    DOCTRINE: the index is the Anchorage — grep over the whole tree,
    never a remembered list."""
    index = defaultdict(list)
    files = 0
    for path in tree.rglob("Kconfig*"):
        if not path.is_file():
            continue
        files += 1
        try:
            text = path.read_text(errors="replace")
        except OSError:
            continue
        for line in text.splitlines():
            m = KCONFIG_DEF.match(line)
            if m:
                index[m.group(1)].append(str(path.relative_to(tree)))
    return {"symbols": dict(index), "kconfig_files": files}


def court_fragment(name: str, index: dict) -> dict:
    """MECHANISM: parse requested seats + pending markers, court each.
    DOCTRINE: duplicates print as duplicates; missing prints as
    missing; pending prints as pending. No seat vanishes."""
    text = (HERE / name).read_text()
    pending = set()
    requested = []
    for line in text.splitlines():
        pm = PENDING_LINE.match(line)
        if pm:
            pending.add(pm.group(1))
        cm = CONFIG_LINE.match(line)
        if cm:
            requested.append((cm.group(1), cm.group(2)))
            continue
        nm = NOT_SET_LINE.match(line)
        if nm:
            requested.append((nm.group(1), "not set"))

    seen = defaultdict(int)
    for sym, _ in requested:
        seen[sym] += 1
    duplicates = sorted(s for s, n in seen.items() if n > 1)

    rows = []
    for sym, val in requested:
        homes = index["symbols"].get(sym, [])
        if sym in pending:
            standing = "PENDING-7.4-SOURCE"
        elif homes:
            standing = "SEATED-IN-7.3-TREE"
        else:
            standing = "MISSING-FROM-7.3-TREE"
        rows.append({
            "symbol": sym, "requested": val, "standing": standing,
            "kconfig_homes": homes[:3],
        })
    return {
        "fragment": name,
        "requested_count": len(requested),
        "seated": sum(1 for r in rows if r["standing"] == "SEATED-IN-7.3-TREE"),
        "pending_7_4": [r for r in rows if r["standing"] == "PENDING-7.4-SOURCE"],
        "missing": [r for r in rows if r["standing"] == "MISSING-FROM-7.3-TREE"],
        "duplicates": duplicates,
        "rows": rows,
    }


def main() -> int:
    if not KERNEL_TREE.is_dir():
        print(f"KERNEL TREE ABSENT: {KERNEL_TREE}", file=sys.stderr)
        return 2
    index = build_index(KERNEL_TREE)
    courts = [court_fragment(name, index) for name in FRAGMENTS]
    proof = {
        "court": "house kernel fragment symbol court",
        "date": "2026-12-30",
        "kernel_tree": str(KERNEL_TREE),
        "kconfig_files_indexed": index["kconfig_files"],
        "distinct_symbols_indexed": len(index["symbols"]),
        "fragments": courts,
    }
    (HERE / "verify-proof.json").write_text(json.dumps(proof, indent=2) + "\n")

    md = [
        "# Fragment symbol court — proof",
        "",
        "All Rights Reserved without Prejudice.",
        "Under the Authority of the Living Man, standing in his Reservation.",
        "EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause",
        "",
        f"- Kernel tree courted: `{KERNEL_TREE}` (7.3-rc5, read-only)",
        f"- Kconfig files indexed: {index['kconfig_files']}",
        f"- Distinct symbols indexed (config + menuconfig): {len(index['symbols'])}",
        "",
    ]
    failures = 0
    for c in courts:
        md += [
            f"## {c['fragment']}",
            "",
            f"- Requested seats: {c['requested_count']}",
            f"- Seated in 7.3-rc5 tree: {c['seated']}",
            f"- Pending 7.4 source verification: {len(c['pending_7_4'])}",
            f"- Missing from 7.3-rc5 tree: {len(c['missing'])}",
            f"- Duplicate requests: {c['duplicates'] or 'none'}",
            "",
        ]
        if c["pending_7_4"]:
            md.append("Pending seats (present-in-7.3 recorded; 7.4 standing "
                      "unproven until a 7.4 tree lands — lift: court against "
                      "7.4 source):")
            md.append("")
            for r in c["pending_7_4"]:
                homes = ", ".join(r["kconfig_homes"]) or "ABSENT EVEN IN 7.3"
                md.append(f"- `CONFIG_{r['symbol']}={r['requested']}` — 7.3 home: {homes}")
            md.append("")
        if c["missing"]:
            failures += len(c["missing"])
            md.append("MISSING seats (objections with proof — the tree itself):")
            md.append("")
            for r in c["missing"]:
                md.append(f"- `CONFIG_{r['symbol']}={r['requested']}` — no "
                          f"`config`/`menuconfig` definition in the 7.3-rc5 tree")
            md.append("")
    md += [
        "## Verdict",
        "",
        ("PASS — zero unmarked symbols missing from the 7.3-rc5 tree. "
         "Pending-7.4 seats stand printed above, neither passed nor failed."
         if failures == 0 else
         f"FAIL — {failures} unmarked symbol(s) missing; see courts above."),
        "",
        "93 — Live, Love, and let Love, Live.",
        "",
    ]
    (HERE / "verify-proof.md").write_text("\n".join(md))
    for c in courts:
        print(f"{c['fragment']}: requested={c['requested_count']} "
              f"seated={c['seated']} pending7.4={len(c['pending_7_4'])} "
              f"missing={len(c['missing'])} duplicates={c['duplicates']}")
        for r in c["missing"]:
            print(f"  MISSING CONFIG_{r['symbol']}={r['requested']}")
    print(f"index: {index['kconfig_files']} Kconfig files, "
          f"{len(index['symbols'])} distinct symbols")
    return 0 if failures == 0 else 1


if __name__ == "__main__":
    sys.exit(main())

# Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
# Rights Reserved, Without Prejudice. Right of claim hereby reserved and
# coined under the authority of the Living Man.
# Method of Science. Aim of Religion.
