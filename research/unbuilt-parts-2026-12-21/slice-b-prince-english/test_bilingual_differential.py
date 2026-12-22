#!/usr/bin/env python3
# 93
# Epigraph: "Method of Science, Aim of Religion."
# TEST_BILINGVAL_DIFFERENTIAL.PY — proof battery for the generalized
# bilingual differential instrument and the Prince English re-strikes.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XXI day of December, Dies Lunae, Sol in Sagittario, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
#
# MECHANISM: unittest over (1) filter/chi2/weigh units, (2) frozen
# constants unmoved, (3) reproduction of seated Ricci/Italian numbers,
# (4) 26-chapter parse of every new corpus, (5) verdict/failing-coordinate
# coherence in audit.json, (6) differential arithmetic.
# DOCTRINE: a test that cannot fail proves nothing; every assertion here
# names the seat it guards.
# Inputs: audit.json + data/ corpora. Outputs: unittest verdict.
# Tolerances: exact integers; floats to seated rounding.
import json
import pathlib
import unittest

from bilingual_differential import (
    CHI2_P_CEILING, FREQ, KEY_MODAL_SHARE_FLOOR, TVD_FLOOR,
    audit_chapters, chi2_p, differential, stream, weigh,
)
from prince_english_restrike import marriott_chapters, seated_chapters, split_marked

BASE = pathlib.Path(__file__).parent
AUDIT = json.loads((BASE / "audit.json").read_text())


class TestUnits(unittest.TestCase):
    def test_stream_filter(self):
        # A-G kept, H-Z dropped, case folded, accents dropped (seated law).
        self.assertEqual(stream("AbC dEfG hijz àù"), "ABCDEFG")

    def test_chi2_p_known_point(self):
        # df=6, chi2=22.458 is the p=0.001 critical value (standard table).
        self.assertAlmostEqual(chi2_p(22.458), 0.001, places=3)

    def test_weighings(self):
        self.assertEqual(weigh("VIRTV"), 91)
        self.assertEqual(weigh("FORTVNA"), 96)
        self.assertEqual(weigh("PRINCE"), 65)

    def test_frozen_constants_unmoved(self):
        # The floor is the founder's battery; this test is its lock.
        self.assertEqual(TVD_FLOOR, 0.05)
        self.assertEqual(KEY_MODAL_SHARE_FLOOR, 0.20)
        self.assertEqual(CHI2_P_CEILING, 0.001)
        self.assertEqual(FREQ["en"]["E"], 12.70)
        self.assertEqual(FREQ["it"]["E"], 11.79)


class TestReproduction(unittest.TestCase):
    def test_seated_numbers_reproduced(self):
        en_ch, it_ch = seated_chapters()
        ricci, italian = audit_chapters(en_ch, "en"), audit_chapters(it_ch, "it")
        self.assertEqual((ricci["notes"], ricci["tvd"]), (44377, 0.0368))
        self.assertEqual((italian["notes"], italian["tvd"]), (43909, 0.0575))
        self.assertFalse(ricci["composition_built"])
        self.assertTrue(italian["composition_built"])
        self.assertTrue(all(
            all(v.values()) for v in AUDIT["reproduction"].values()))


class TestCorpora(unittest.TestCase):
    def test_all_parse_26(self):
        self.assertEqual(len(marriott_chapters(True)), 26)
        self.assertEqual(len(marriott_chapters(False)), 26)
        for fname in ("prince-detmold-en.txt", "prince-thomson-en.txt"):
            text = (BASE / "data" / fname).read_text(encoding="utf-8")
            self.assertEqual(len(split_marked(text)), 26, fname)

    def test_footnote_strip_only_removes_apparatus(self):
        primary = AUDIT["corpora"]["marriott_1908"]
        raw = AUDIT["corpora"]["marriott_1908_raw_footnotes"]
        self.assertLess(primary["notes"], raw["notes"])
        # Verdict must not turn on apparatus either way.
        self.assertEqual(primary["composition_built"],
                         raw["composition_built"])

    def test_verdict_coherence(self):
        for name, a in AUDIT["corpora"].items():
            self.assertEqual(a["chapters"], 26, name)
            self.assertEqual(sum(a["counts"].values()), a["notes"], name)
            self.assertEqual(sum(a["chapter_notes"]), a["notes"], name)
            self.assertEqual(len(a["finalis"]), 26, name)
            built = (a["key_holds"] and a["musical_candidates"] > 0
                     and a["not_tongue_frequency"])
            self.assertEqual(a["composition_built"], built, name)
            if not built:
                self.assertTrue(a["failing_coordinates"], name)

    def test_english_all_part_at_tvd_floor(self):
        # The finding itself, seated as a test so a future corpus change
        # that moves a seat fails loud and gets re-courted, not drifted.
        for name in ("ricci_1909", "marriott_1908", "detmold_1882",
                     "thomson_1910"):
            a = AUDIT["corpora"][name]
            self.assertTrue(a["key_holds"], name)
            self.assertGreater(a["musical_candidates"], 0, name)
            self.assertEqual(a["failing_coordinates"], ["tvd_floor"], name)
            self.assertLess(a["tvd"], TVD_FLOOR, name)

    def test_differential_arithmetic(self):
        it = AUDIT["corpora"]["italian_reference"]
        for name, d in AUDIT["differential_vs_italian"].items():
            a = AUDIT["corpora"][name]
            self.assertEqual(d["delta_notes"], a["notes"] - it["notes"], name)
            self.assertTrue(d["same_modal"], name)
        # differential() unit: identical corpora part nowhere.
        zero = differential(it, it)
        self.assertEqual(zero["delta_tvd"], 0.0)
        self.assertTrue(zero["same_verdict"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
# 93 — Live, Love, and let Love, Live.
