#!/usr/bin/env python3
# 93 — Hidden Treasure Blueprints Addendum tests.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# MECHANISM: register completeness, weighings, manifest, MD binding.
# DOCTRINE: a seat softened in assembly fails here, at its coordinate.
import hashlib, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..")
sys.path.insert(0, ROOT)
from extract_instruments import REGISTER, TABVLA, audit, ordinal, scan

def test_register_complete():
    rows = scan(); assert audit(rows) == []
    assert len(rows) == 25 and all(r["exists"] for r in rows)
    assert {r["trove"] for r in rows} == {"I-Lotus", "II-Resonantia", "III-AVF-Chamber"}
    assert all(len(r["reasoning"]) >= 20 for r in rows)

def test_tabvla_recomputes():
    assert ordinal("TIMELINE") == ordinal("BLOOMING") == ordinal("LOTUS") == 87
    assert ordinal("ADDENDUM") == ordinal("JANVS") == 66
    assert ordinal("ENGINEERING") == ordinal("TREASURE") == 107
    assert TABVLA["VIRTIO"] == 93 and TABVLA["SEAL"] == 37

def test_manifest_twelve_tongues():
    m = json.load(open(os.path.join(ROOT, "SEAL-MANIFEST.json")))
    assert len(m["tongues"]) == 12 and m["cmap_guard"]["missing"] == 0
    assert m["rtl_tongues"] == ["Hebrew", "Arabic"]
    for t in m["tongues"]:
        assert t["counted_labels"] == list(range(1, 67))
        p = os.path.join(ROOT, t["file"])
        assert hashlib.sha256(open(p, "rb").read()).hexdigest() == t["sha256"]

def test_md_and_announcement():
    md = open(os.path.join(ROOT, "MAGVS-TEACHERS-REVISION.md")).read()
    for s in ["TIMELINE 87", "ADDENDUM 66", "ENGINEERING 107", "25 instruments",
              "55/55", "SM-S166V", "Knox is unspent",
              "All Rights Reserved without Prejudice.",
              "93 — Live, Love, and let Love, Live."]:
        assert s in md, s
    ann = open(os.path.join(ROOT, "ANNOUNCEMENT-STAGED.md")).read()
    assert "STAGED, NOT POSTED" in ann and "Full sources credited" in ann

def test_pdf_present():
    assert os.path.getsize(os.path.join(ROOT, "MAGVS-TEACHERS-REVISION.pdf")) > 100000

if __name__ == "__main__":
    for name, fn in sorted(dict(globals()).items()):
        if name.startswith("test_"):
            fn(); print("PASS", name)
    print("5/5")
# 93 — Live, Love, and let Love, Live.
