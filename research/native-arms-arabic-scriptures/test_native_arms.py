#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
    "Method of Science, Aim of Religion."
TESTS -- Native arms, Arabic-scriptures seats: proof, not claim
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
XVI day of December, Dies Mercurii, Sol in Sagittarius,
Anno V:xii e.n. (2026 e.v.)
Classification: Enterprise - Educational - Research & Development
Method of Science, Aim of Religion
Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
Rights Reserved, Without Prejudice. Right of claim hereby reserved
and coined under the authority of the Living Man.
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
Scientific Illuminism: uniqueness, losslessness, emphasis/
pharyngeal/long/shadda never folded -- measured here or not claimed.
Run: python3 -m unittest test_native_arms -v
93 -- Live, Love, and let Love, Live.
"""
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import arabic_arm as ar
import coptic_arm as co
import engine
import italian_arm as it
import latin_arm as la

HERE = Path(__file__).parent


def synthetic_text(arm):
    if arm is it:
        return " ".join(it.CHAIR_TEXT[c] +
                        ("e" if c in ("cʃ", "gʤ", "scʃ", "ccʃ", "ggʤ",
                                      "sscʃ", "ch", "gh")
                         else "a" if c == "gli" else "")
                        for c in it.CHAIR_INFO)
    return " ".join(arm.CHAIR_INFO.keys())


class TestUniqueness(unittest.TestCase):
    def test_all_arms_unique_tokens(self):
        for arm in (ar, co, it, la):
            notes = list(arm.CHAIR_TO_NOTE.values())
            self.assertEqual(len(notes), len(set(notes)), arm.__name__)

    def test_synthetic_roundtrip_every_chair(self):
        for arm in (ar, co, it, la):
            st = engine.stats(arm, synthetic_text(arm), "synthetic")
            self.assertTrue(st["roundtrip_sequence_identical"], arm.__name__)
            self.assertEqual(st["roundtrip_exact_percent"], 100.0)
            self.assertEqual(st["foreign_total"], 0, arm.__name__)


class TestArabicNeverFolded(unittest.TestCase):
    def test_emphatics_distinct_and_sunk(self):
        for plain, emph in (("ت", "ط"), ("س", "ص"), ("ذ", "ظ")):
            self.assertNotEqual(ar.CHAIR_TO_NOTE[plain],
                                ar.CHAIR_TO_NOTE[emph])
            self.assertTrue(ar.CHAIR_TO_NOTE[emph].endswith(","), emph)

    def test_pharyngeals_distinct(self):
        seats = {ar.CHAIR_TO_NOTE[c] for c in "حعهء"}
        self.assertEqual(len(seats), 4)

    def test_long_vowels_duration(self):
        self.assertEqual(ar.CHAIR_TO_NOTE["ا"], "A,,2")
        self.assertNotEqual(ar.CHAIR_TO_NOTE["ا"], ar.CHAIR_TO_NOTE["َ"])
        self.assertNotEqual(ar.CHAIR_TO_NOTE["ى"], ar.CHAIR_TO_NOTE["ا"])
        self.assertNotEqual(ar.CHAIR_TO_NOTE["ٰ"], ar.CHAIR_TO_NOTE["ا"])

    def test_shadda_gemination_duration(self):
        self.assertEqual(ar.CHAIR_TO_NOTE["بّ"], "C2")
        st = engine.stats(ar, "ٱللَّهِ", "allah")
        self.assertIn("لّ", st["chairs_present"])
        self.assertTrue(st["roundtrip_sequence_identical"])

    def test_hamza_carriers_distinct(self):
        seats = {ar.CHAIR_TO_NOTE[c] for c in "ءأإؤئ"}
        self.assertEqual(len(seats), 5)

    def test_foreign_counted(self):
        st = engine.stats(ar, "سلام 123 پ", "foreign")
        self.assertEqual(st["foreign_total"], 4)  # 1,2,3, peh


class TestCoptic(unittest.TestCase):
    def test_demotic_chairs_seated(self):
        for c in "ϣϥϩϧϫϭϯ":
            self.assertIn(c, co.CHAIR_TO_NOTE)

    def test_long_vowels_and_stroke(self):
        self.assertEqual(co.CHAIR_TO_NOTE["ⲱ"], "E,,2")
        self.assertNotEqual(co.CHAIR_TO_NOTE["ⲛ̅"], co.CHAIR_TO_NOTE["ⲛ"])
        st = engine.stats(co, "ⲛ̅ϣⲁϫⲉ ⲓ̈ⲟⲩⲇⲁⲥ", "thomas")
        self.assertTrue(st["roundtrip_sequence_identical"])


class TestItalianLatinInstrument(unittest.TestCase):
    def test_italian_gemination_and_digraphs(self):
        chairs = engine.chairs_of(it.tokenize("palla chiesa gnomi gli amici scende")["phrases"])
        for c in ("ll", "ch", "gn", "gli", "scʃ"):
            self.assertIn(c, chairs)
        self.assertEqual(it.CHAIR_TO_NOTE["ll"], "B2")

    def test_latin_quantity_and_diphthong(self):
        self.assertEqual(la.CHAIR_TO_NOTE["ā"], "A,,2")
        self.assertIn("ae", la.CHAIR_TO_NOTE)
        self.assertNotEqual(la.CHAIR_TO_NOTE["u"], la.CHAIR_TO_NOTE["v"])


class TestBatteryRecord(unittest.TestCase):
    def test_summary_verdicts_consistent(self):
        summary = json.loads((HERE / "battery-summary.json").read_text())
        self.assertEqual(set(summary), {
            "quran", "hadith", "arabic-bible", "shams-al-maarif",
            "nag-hammadi", "suhuf", "gospel-of-barnabas", "picatrix"})
        for seat in ("quran", "hadith", "arabic-bible",
                     "shams-al-maarif", "nag-hammadi", "suhuf"):
            res = json.loads((HERE / f"battery-{seat}.json").read_text())
            self.assertEqual(res["notes"], summary[seat]["notes"], seat)
            self.assertTrue(
                res["roundtrip_first_unit"]["identical"], seat)
        self.assertIn("NOT-SEATED", summary["picatrix"]["verdict"])
        self.assertIn("NOT-SEATED", summary["gospel-of-barnabas"]["verdict"])
        self.assertIn("NO CORPUS", summary["suhuf"]["verdict"])

    def test_samples_decode(self):
        arms = {"sample-quran-surah1-arabic.abc": ar,
                "sample-thomas-prologue-coptic.abc": co,
                "sample-italian-SYNTHETIC-inventory.abc": it,
                "sample-latin-SYNTHETIC-inventory.abc": la}
        for name, arm in arms.items():
            abc = (HERE / "samples" / name).read_text()
            self.assertTrue(abc.rstrip().endswith("|]"), name)
            self.assertGreater(
                len(engine.chairs_of(engine.decode(arm, abc))), 0, name)

    def test_decode_rejects_unseated(self):
        with self.assertRaises(ValueError):
            engine.decode(ar, "X:1\nT:t\nM:none\nL:1/8\nK:C\n^C' D |]\n")


if __name__ == "__main__":
    unittest.main()
