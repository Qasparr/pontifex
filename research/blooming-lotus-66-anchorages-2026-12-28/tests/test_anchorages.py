#!/usr/bin/env python3
# 93 — Blooming Lotus 66 Anchorages tests.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# MECHANISM: register counts, weighings, MD binding, manifest, boundary.
# DOCTRINE: a verdict softened in assembly fails here, at its coordinate.
import hashlib, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
sys.path.insert(0, ROOT)
from anchorages import STATIONS, TABVLA, audit, ordinal

def test_sixty_six_counted():
    assert audit() == []
    assert len(STATIONS) == 66
    assert [s[0] for s in STATIONS] == list(range(1, 67))
    assert all(sum(1 for s in STATIONS if s[1] == c) == 11 for c in range(1, 7))
    assert 6 * 11 == 66 == 12 * 11 // 2

def test_tabvla_recomputes():
    assert ordinal("BLOOMING") == ordinal("LOTUS") == ordinal("TWELVE") == 87
    assert ordinal("NOTHING") == 87 and ordinal("ANCHORAGES") == 91
    assert ordinal("JANVS") == 66 and ordinal("VIRTIO") == 93
    assert TABVLA["SEAL"] == 37 and TABVLA["MAGVS"] == 62

def test_reasoning_every_station():
    assert all(len(s[4]) >= 20 for s in STATIONS)

def test_md_binds_all_stations():
    md = open(os.path.join(ROOT, "MAGVS-TEACHERS-REVISION.md")).read()
    for n, _c, name, verdict, _why in STATIONS:
        assert name in md, (n, name)
        assert verdict in md, (n, verdict)
    assert "SM-S166V" in md and "Knox is unspent" in md
    assert "All Rights Reserved without Prejudice." in md
    assert "93 — Live, Love, and let Love, Live." in md

def test_clusters_present():
    for i in range(1, 7):
        p = os.path.join(ROOT, f"cluster{i}.md")
        assert os.path.getsize(p) > 1000, p

def test_manifest_twelve_tongues():
    m = json.load(open(os.path.join(ROOT, "SEAL-MANIFEST.json")))
    assert len(m["tongues"]) == 12
    assert m["stations"] == 66 and m["cmap_guard"]["missing"] == 0
    assert m["rtl_tongues"] == ["Hebrew", "Arabic"]
    for t in m["tongues"]:
        assert t["counted_labels"] == list(range(1, 67))
        p = os.path.join(ROOT, t["file"])
        assert hashlib.sha256(open(p, "rb").read()).hexdigest() == t["sha256"]
    cs = os.path.join(ROOT, m["contact_sheet"]["file"])
    assert hashlib.sha256(open(cs, "rb").read()).hexdigest() == m["contact_sheet"]["sha256"]

def test_pdf_and_announcement():
    assert os.path.getsize(os.path.join(ROOT, "MAGVS-TEACHERS-REVISION.pdf")) > 100000
    ann = open(os.path.join(ROOT, "ANNOUNCEMENT-STAGED.md")).read()
    assert "STAGED, NOT POSTED" in ann and "SM-S166V excluded" in ann

if __name__ == "__main__":
    for name, fn in sorted(dict(globals()).items()):
        if name.startswith("test_"):
            fn(); print("PASS", name)
    print("7/7")
# 93 — Live, Love, and let Love, Live.
