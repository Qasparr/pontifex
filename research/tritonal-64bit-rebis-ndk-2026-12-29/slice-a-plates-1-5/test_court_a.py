#!/usr/bin/env python3
# 93 — Court A tests. Authorship: Johnathan 'Qasparr' Monroe, -ARR, WP.
# MECHANISM: HOLDS assert plate==recomputed; FAILS assert the measured gap,
# so the failure itself is pinned and cannot silently heal.
import unittest
from court_a import weigh, addends, frame, axoneme, chord_iv_c_major, stradella_order, scalar, CODONS

class Holds(unittest.TestCase):
    def test_frame(self):
        f = frame()
        self.assertEqual((f["codons"], f["bits"], f["bases"], f["bytes"]), (8192, 49152, 24576, 6144))
        self.assertEqual((f["addr_bits"], f["addresses"]), (13, 8192))
        self.assertAlmostEqual(f["ms"], 1.0)            # only at 1 bit/sample
        self.assertEqual(f["nyquist_mhz"], 24.576)
        self.assertEqual(f["audio_clock"], 49_152_000)  # 48 kHz x 1024
    def test_axoneme(self):
        a = axoneme()
        self.assertEqual((a["codons"], a["per_doublet_bit"], a["protofilaments"]), (8192, 5460, 233))
        self.assertEqual((a["seg_864_a"], a["seg_864_b"]), (864, 864))
    def test_weighings(self):
        self.assertEqual(weigh("PAVORE"), 77); self.assertEqual(weigh("AXONEME"), 77)
        self.assertEqual(weigh("FORTYFOUR"), 144); self.assertEqual(weigh("TRVVTH"), 110)
        self.assertEqual(addends("PAVORE"), [16,1,22,15,18,5])
    def test_chord_and_codons(self):
        c = chord_iv_c_major(); self.assertEqual((c["third"], c["fifth"]), (4, 7))
        self.assertEqual(len(set(CODONS)), 64); self.assertEqual(360/64, 5.625)
    def test_scalar(self):
        s = scalar(); self.assertEqual(s["octave"], 864)
        self.assertAlmostEqual(s["tritone_exact"], 610.94, places=2)

class FailsPinned(unittest.TestCase):
    def test_plate3_total(self):  # printed 49,152 = 9 x 5,460
        self.assertEqual(axoneme()["nine_channels"], 49140)
        self.assertEqual(49152 - axoneme()["nine_channels"], 12)  # central pair omitted
    def test_pavore_proof_line(self):  # printed 16+1+22+15+15+3 = 77
        self.assertEqual(16+1+22+15+15+3, 72)
    def test_754_segment(self):
        self.assertNotEqual(axoneme()["drawn_754_repeats"], round(axoneme()["drawn_754_repeats"]))
    def test_matrix_grid(self): self.assertEqual(9*7, 63)  # drawn cells, captioned 64 types
    def test_favore_garble(self): self.assertEqual(weigh("FAVORE"), 67)  # != 77, not cosmetic
    def test_stradella(self):
        o = stradella_order(); self.assertEqual(abs(o.index("F")-o.index("G")), 2)
    def test_11_cubed_vs_exynos(self): self.assertEqual(11**3, 1331)  # plate seat 1330, off by one

if __name__ == "__main__":
    unittest.main(verbosity=2)
# Method of Science. Aim of Religion. — 93
