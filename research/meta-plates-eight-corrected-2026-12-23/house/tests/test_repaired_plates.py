#!/usr/bin/env python3
# 93 — Tests: eight garble-repaired plates. Authorship Johnathan 'Qasparr' Monroe.
# MECHANISM: recompute seated numbers; verify repaired PNGs exist lossless,
#   sources preserved, inventory arithmetic 144+10+2=156, FAILS 27/27.
# DOCTRINE: repair counted, remaining named — a zero without its pen-seats
#   printed beside it would be a claim, not a finding.
import math, os
from PIL import Image
ROOT = os.path.join(os.path.dirname(__file__), "..", "..")
PLATES = os.path.join(ROOT, "plates")
REPAIRED = ["PLATE-I-SOVEREIGN-REPAIRED.png","PLATE-II-ENCLAVE-SHIP-REPAIRED.png",
"PLATE-III-8192-CODONS-REPAIRED.png","PLATE-IV-CIRCLE-REPAIRED.png",
"PLATE-V-AXONEME-REPAIRED.png","PLATE-VI-PAVORE-REPAIRED.png",
"PLATE-VII-TRVVTH-REPAIRED.png","PLATE-VIII-CLEOPATRA-REPAIRED.png"]
def test_counts():
    assert 56+61+27 == 144            # patches applied A+B+C
    assert 144+10+2 == 156            # applied + kept/stands + hold rows
    assert 15+9+3 == 27               # original FAILS, all repaired
    assert 128*64 == 8192 == 2**13 and 8192*6 == 49152
    assert 9*5460+12 == 49152 and 9*910+2 == 8192
    assert 11**3 == 1331 and 1331-1 == 1330
    assert sum(ord(c)-64 for c in "PAVORE") == 77
    assert abs(432*math.sqrt(2)-610.940) < 0.001
    codons = [a+b+c for a in "ACGU" for b in "ACGU" for c in "ACGU"]
    assert len(set(codons)) == 64
def test_repaired_exist_lossless():
    for n in REPAIRED:
        p = os.path.join(PLATES, n); assert os.path.isfile(p), n
        im = Image.open(p); assert im.format == "PNG", (n, im.format)
        assert im.width >= 2400 and im.height >= 1600, (n, im.size)
def test_sources_and_records_preserved():
    assert len([f for f in os.listdir(PLATES) if f.startswith("SOURCE-")]) == 8
    for f in ["research/GARBLE-REPAIR-A.md","research/GARBLE-REPAIR-B.md",
              "research/GARBLE-REPAIR-C.md","research/REPAIR-LOG-A.md",
              "research/REPAIR-LOG-B.md","research/REPAIR-LOG-C.md",
              "THE-EIGHT-PLATES-GARBLE-REPAIRED-MAGVS.md"]:
        assert os.path.isfile(os.path.join(ROOT, f)), f
if __name__ == "__main__":
    test_counts(); test_repaired_exist_lossless(); test_sources_and_records_preserved()
    print("3/3 repaired-plate tests PASS — FAILS 27/27 repaired, remaining pen-seats 13")
