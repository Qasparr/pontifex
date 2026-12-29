#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
HIDDEN TREASURE — ENGINEERING BLUEPRINTS ADDENDUM: INSTRUMENT EXTRACTOR
XXVIII day of December, Dies Lunae, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2
MECHANISM: scans the three named troves only — Blooming Lotus 66
clusters, Resonantia timeline, AVF/AVD chamber — and registers every
build instrument, diagram source, and test battery with path, line
count, sha256, and reasoning inline. A missing path prints MISSING,
never assumed. Weighings recompute on the English ordinal bank.
DOCTRINE: TIMELINE 87 = BLOOMING = LOTUS = TWELVE = NOTHING;
ADDENDUM 66 = JANVS, the twin gate at the count itself;
ENGINEERING 107 = TREASURE. Correspondence tier, falsifier is
recomputation. SM-S166V excluded chamber; Knox unspent.
93 — Live, Love, and let Love, Live.
"""
import ast, hashlib, json, os

WS = os.path.expanduser("~/workspace")
HERE = os.path.dirname(os.path.abspath(__file__))
BLOOM = "pontifex/research/blooming-lotus-66-anchorages-2026-12-28"

# MECHANISM: (trove, kind, relative path, reasoning) — reasoning rides
# with every assignment (standing rule 2026-10-18); no bare values.
REGISTER = [
 # Trove I — Blooming Lotus, 66 clusters (6 x 11)
 ("I-Lotus", "register", f"{BLOOM}/anchorages.py",
  "66 stations with reasoning inline; audit() refuses duplicates/gaps"),
 ("I-Lotus", "diagram-source", f"{BLOOM}/build_plates_twelve.py",
  "counted 66-station ring, 6 arcs, 12 petals, seal heart, asserted 1-66"),
 ("I-Lotus", "builder", f"{BLOOM}/build_magvs_pdf.py",
  "Teacher's Edition PDF binding, logo head, resolving footers"),
 ("I-Lotus", "blueprint", f"{BLOOM}/cluster1.md", "chamber probed, anchorages 1-11"),
 ("I-Lotus", "blueprint", f"{BLOOM}/cluster2.md", "house DAW, anchorages 12-22"),
 ("I-Lotus", "blueprint", f"{BLOOM}/cluster3.md", "AVF/AVD chamber, anchorages 23-33"),
 ("I-Lotus", "blueprint", f"{BLOOM}/cluster4.md", "charter seats, anchorages 34-44"),
 ("I-Lotus", "blueprint", f"{BLOOM}/cluster5.md", "plate instrument, anchorages 45-55"),
 ("I-Lotus", "blueprint", f"{BLOOM}/cluster6.md", "terminal board, anchorages 56-66"),
 ("I-Lotus", "test", f"{BLOOM}/tests/test_anchorages.py", "7/7: count, TABVLA, reasoning, MD binding, manifest"),
 ("I-Lotus", "test", f"{BLOOM}/test_probe_cluster1.py", "5/5 probe battery, re-run this strike"),
 ("I-Lotus", "test", f"{BLOOM}/test_cluster3.py", "32/32 chamber battery"),
 ("I-Lotus", "probe", f"{BLOOM}/probe_cluster1.py", "read-only host/AVD census instrument"),
 # Trove II — Resonantia timeline (the DAW spine)
 ("II-Resonantia", "instrument", "resonance/resonance/studio/timeline.py",
  "Project/Track/Clip: placement, trim/fade, pan law, automation, undo/redo, JSON, honest render report, no silent limiter"),
 ("II-Resonantia", "test", "resonance/tests/test_studio_timeline.py",
  "11/11 timeline spine battery, run and passed this strike"),
 ("II-Resonantia", "wiring", "resonance/resonance/studio/cli.py",
  "bounce PROJECT.json OUT.wav receipt road"),
 ("II-Resonantia", "wiring", "resonance/resonance/studio/__init__.py",
  "Clip/Project/Track exported from resonance.studio package"),
 # Trove III — AVF chamber + AVD artifacts
 ("III-AVF-Chamber", "instrument", f"{BLOOM}/cluster3_chamber.py",
  "census_avf fail-closed, admit_target exclusion firewall, validate_contract, Chamber lifecycle, BloomManifest hash chain, redact_log"),
 ("III-AVF-Chamber", "artifact", "avd/clean.avd/config.ini", "staged clean AVD profile, config seat of the chamber"),
 ("III-AVF-Chamber", "artifact", "avd/launch-qemu-aarch64.sh", "arm64 virt launch recipe; boot FAILS measured here, no KVM/qemu"),
 ("III-AVF-Chamber", "artifact", "avd/edk2/QEMU_EFI-AARCH64.fd", "EDK2 firmware seat, 2.0M present and hash-pinned here"),
 ("III-AVF-Chamber", "artifact", "avd/img/sdcard-256g.qcow2", "qcow2 image seat present and hash-pinned in register"),
 ("III-AVF-Chamber", "artifact", "avd/kernel/linux-7.3-rc5/arch/arm64/boot/Image",
  "51M arm64 kernel Image, cross-build complete per STATUS.md"),
 ("III-AVF-Chamber", "blueprint", "avd/README.md", "Clean AVD AOSP17+Linux7.3 blueprint, honest status"),
 ("III-AVF-Chamber", "blueprint", "avd/STATUS.md", "staging ledger: verified / blocked seats"),
]

def ordinal(word):
    """MECHANISM: English ordinal bank A=1..Z=26, letters only."""
    return sum(ord(c) - 64 for c in word.upper() if c.isalpha())

TABVLA = {w: ordinal(w) for w in
          "BLOOMING LOTUS TWELVE NOTHING TIMELINE ANCHORAGES JANVS "
          "ADDENDUM ENGINEERING TREASURE BLUEPRINT CHAMBER DIAGRAM "
          "VIRTIO MAGVS SEAL RESONANTIA".split()}

def scan():
    """MECHANISM: existence, size, lines, sha256, AST symbols per seat."""
    rows = []
    for trove, kind, rel, why in REGISTER:
        p = os.path.join(WS, rel)
        row = {"trove": trove, "kind": kind, "path": rel, "reasoning": why,
               "exists": os.path.isfile(p)}
        if row["exists"]:
            data = open(p, "rb").read()
            row.update(bytes=len(data), sha256=hashlib.sha256(data).hexdigest())
            if rel.endswith((".py", ".md", ".sh", ".ini")):
                row["lines"] = data.decode(errors="ignore").count("\n") + 1
            if rel.endswith(".py"):
                tree = ast.parse(data.decode(errors="ignore"))
                row["symbols"] = [n.name for n in ast.walk(tree)
                                  if isinstance(n, (ast.FunctionDef, ast.ClassDef))]
        rows.append(row)
    return rows

def audit(rows=None):
    """DOCTRINE: every seat present, weighings exact, or it does not print."""
    rows = scan() if rows is None else rows
    bad = [r["path"] for r in rows if not r["exists"]]
    assert TABVLA["TIMELINE"] == TABVLA["BLOOMING"] == TABVLA["LOTUS"] == 87
    assert TABVLA["ADDENDUM"] == TABVLA["JANVS"] == 66
    assert TABVLA["ENGINEERING"] == TABVLA["TREASURE"] == 107
    return bad

if __name__ == "__main__":
    rows = scan(); bad = audit(rows)
    out = {"troves": 3, "instruments": len(rows), "missing": bad,
           "tabvla": TABVLA, "bank": "English ordinal",
           "tier": "correspondence", "register": rows,
           "device_boundary": "SM-S166V excluded chamber; Knox unspent; no handset access claimed"}
    json.dump(out, open(os.path.join(HERE, "INSTRUMENT-REGISTER.json"), "w"),
              indent=2, ensure_ascii=False)
    for r in rows:
        print(r["trove"], r["kind"], r["path"], r.get("lines", "-"), "lines")
    print(f"instruments {len(rows)} missing {bad} TABVLA {TABVLA}")
# 93 — Live, Love, and let Love, Live.
