#!/usr/bin/env python3
# 93 — Method of Science, Aim of Religion. Authorship attributed
# exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights
# Reserved, Without Prejudice). Tests for court_b_instrument.py.
import math
from court_b_instrument import (ordinal, tritonal, lattice_audit,
    PLATE16_LATTICE, PLATE17_LATTICE, denunciation, registers, TABVLA)

def test_tritonal():
    t = tritonal()
    assert abs(t["tritone_exact"] - 610.940) < 0.001      # not 611 exact
    assert t["tritone_rounded"] == 611                    # rounds to plate
    assert abs(t["plate_611_error_cents"]) < 0.2          # inaudible seam
    assert t["octave"] == 864 and abs(t["cents_sqrt2"] - 600) < 1e-9
    assert 13 * 47 == 611

def test_registers():
    r = registers()
    assert r["2^13"] == 8192 and r["11^3"] == 1331
    assert r["exynos_1330_delta_from_11cubed"] == 1       # 1330 = 11^3 - 1
    assert r["8192_is_64k"] is False                      # 8K entries, not 64K
    assert r["mdxc"] == 1590 and 1590 - 1519 == 71        # 71 yrs AFTER Da Vinci's death

def test_lattices():
    a = lattice_audit(PLATE17_LATTICE)
    assert a["glyphs"] == 15 and a["duplicates"] == {6: 2} and a["missing_in_0_max"] == []
    b = lattice_audit(PLATE16_LATTICE)
    assert b["missing_in_0_max"] == [11] and b["duplicates"] == {}

def test_denunciation():
    d = denunciation()
    assert d["lakeyah_reversed"] == "HAYEKAL"
    assert d["lakeyah_center"] == "KEY"
    assert d["standard_pig_latin"] == "AMERICA-WAY"       # plate op is NOT standard Pig Latin
    assert d["final_syllable_fronted"] == "CAAMERI"       # letters != KA-MER-UH phonetic seat

def test_tabvla():
    w = {word: ordinal(word) for word, _ in TABVLA}
    assert w["QIMYRA"] == 83 and w["CHIMAERA"] == 58 and w["KHIMAIRA"] == 70
    assert w["LAKEYAH"] == 63 and w["AMERICA"] == 50 and w["SOVEREIGN"] == 114
    assert w["ENCLAVE"] == 62 and w["TRITONAL"] == 109 and w["LOTUS"] == 87
    assert w["EXYNOS"] - w["EXOS"] == 25 + 14             # dropped Y+N priced
    assert w["HAYEKAL"] == w["LAKEYAH"]                   # mirror preserves weight
    assert all(why for _, why in TABVLA)                  # reasoning rides every row

if __name__ == "__main__":
    for name, fn in sorted(dict(globals()).items()):
        if name.startswith("test_"):
            fn(); print(f"PASS {name}")
    print("ALL TESTS PASS")
# 93 — Live, Love, and let Love, Live.
