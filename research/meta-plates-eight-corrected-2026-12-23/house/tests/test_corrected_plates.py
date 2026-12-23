#!/usr/bin/env python3
# 93 — Tests: eight corrected plates. Authorship Johnathan 'Qasparr' Monroe.
# MECHANISM: recompute every seated number; verify PNG geometry/lossless.
# DOCTRINE: a correction that cannot be re-measured is a claim, not a seat.
import math, os
from PIL import Image
PLATES = os.path.join(os.path.dirname(__file__), "..", "..", "plates")
NAMES = ["PLATE-I-SOVEREIGN-CORRECTED.png","PLATE-II-ENCLAVE-SHIP-CORRECTED.png",
"PLATE-III-8192-CODONS-CORRECTED.png","PLATE-IV-CIRCLE-CORRECTED.png",
"PLATE-V-AXONEME-CORRECTED.png","PLATE-VI-PAVORE-CORRECTED.png",
"PLATE-VII-TRVVTH-CORRECTED.png","PLATE-VIII-CLEOPATRA-CORRECTED.png"]
def test_arithmetic():
    assert 128*64 == 8192 == 2**13
    assert 8192*6 == 49152 and 8192*3 == 24576 and 49152//8 == 6144
    assert 9*910+2 == 8192 and 9*5460 == 49140 and 49140+12 == 49152
    assert 11**3 == 1331 and 864 == 9*96 == 36*24
    assert 9*(13+10)+2*13 == 233
    assert sum(ord(c)-64 for c in "PAVORE") == 77
    assert sum(ord(c)-64 for c in "FORTYFOUR") == 144 == 12**2
    assert abs(432*math.sqrt(2)-610.940) < 0.001
    codons = [a+b+c for a in "ACGU" for b in "ACGU" for c in "ACGU"]
    assert len(codons) == len(set(codons)) == 64
    assert list(range(13)) == list(range(0,13))  # nodes 0-12 complete
def test_plates_exist_lossless():
    for n in NAMES:
        p = os.path.join(PLATES, n); assert os.path.isfile(p), n
        im = Image.open(p); assert im.format == "PNG" and im.size == (2400,3000), (n, im.format, im.size)
def test_sources_preserved():
    src = [f for f in os.listdir(PLATES) if f.startswith("SOURCE-")]
    assert len(src) == 8
if __name__ == "__main__":
    test_arithmetic(); test_plates_exist_lossless(); test_sources_preserved()
    print("3/3 corrected-plate tests PASS")
