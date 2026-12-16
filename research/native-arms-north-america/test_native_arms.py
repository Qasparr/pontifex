#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
    "Method of Science, Aim of Religion."
TEST_NATIVE_ARMS.PY -- Vestigator court for the 12 native arms
==============================================================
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
SPDX: LicenseRef-EE-ARR-FR-1.2

MECHANISM: uniqueness, phonemic-contrast seats (tone/length/
nasalization/ejective never folded), digraph tokenization,
foreign counted, decode rejects unseated notes, roundtrip exact
on every seated corpus unit and word seat. DOCTRINE: a gate
without proof is a claim -- these tests are the proof seat for
"instrument BUILT"; composition verdicts live in the battery.
Inputs: arms + corpora_native. Outputs: unittest verdict.
Tolerances: exact equality, no approximate seats.
93 -- Live, Love, and let Love, Live.
"""
from __future__ import annotations

import pathlib
import unittest

import battery_native
import corpora_native

ARMS = battery_native.ARMS
HERE = pathlib.Path(__file__).resolve().parent


def chairs(arm, text):
    return arm.chairs_of(arm.tokenize(text)["phrases"])


class TestUniqueness(unittest.TestCase):
    def test_every_chair_unique_token(self):
        for name, arm in ARMS.items():
            with self.subTest(arm=name):
                self.assertEqual(len(set(arm.chairs.values())),
                                 len(arm.chairs))

    def test_chair_counts(self):
        expected = {"cherokee": 86, "dine": 49, "ojibwe": 25,
                    "mohawk": 21, "inuit-ike": 111, "inuit-kal": 37,
                    "lakota": 49, "kiche": 27, "nahuatl": 27,
                    "tlingit": 90, "haida": 54, "mikmaq": 26}
        for name, count in expected.items():
            self.assertEqual(len(ARMS[name].chairs), count, name)


class TestContrastsNeverFolded(unittest.TestCase):
    """Phonemic tone/length/nasalization/ejective seats distinct."""

    def distinct(self, arm_name, texts):
        arm = ARMS[arm_name]
        notes = [arm.chairs[chairs(arm, t)[0]] for t in texts]
        self.assertEqual(len(set(notes)), len(notes),
                         f"{arm_name} {texts} -> {notes}")

    def test_dine_tone_nasal_length(self):
        self.distinct("dine", ["a", "á", "ą", "ą́"])
        arm = ARMS["dine"]
        self.assertEqual(chairs(arm, "áa"), ["á", "a"])  # falling
        self.assertEqual(chairs(arm, "aá"), ["a", "á"])  # rising
        self.assertEqual(chairs(arm, "tł'"), ["tł'"])     # digraph
        self.assertIn("'", chairs(arm, "daʼ"))            # glottal

    def test_ojibwe_length_minimal_pair(self):
        arm = ARMS["ojibwe"]
        self.assertNotEqual(chairs(arm, "agim"),
                            chairs(arm, "aagim"))
        self.assertEqual(arm.chairs["aa"], "A,,,2")

    def test_mohawk_nasal_and_length(self):
        self.distinct("mohawk", ["e", "en", "e:", "en:"])

    def test_lakota_nasal_stress_ejective(self):
        self.distinct("lakota", ["a", "aŋ", "á", "áŋ"])
        self.distinct("lakota", ["k", "kh", "kȟ", "k'"])

    def test_kiche_ejective_not_collapsed(self):
        # VALUE collisions CH=CH' K=K' Q=Q' T=T' TZ=TZ' B'=B refused.
        self.distinct("kiche", ["ch", "ch'", "k", "k'", "q", "q'",
                                "t", "t'", "tz", "tz'", "p", "b'"])

    def test_nahuatl_length_saltillo_kw_w(self):
        self.distinct("nahuatl", ["a", "ā", "á"])
        arm = ARMS["nahuatl"]
        self.assertEqual(chairs(arm, "tlahtolli"),
                         ["tl", "a", "h", "t", "o", "l", "l", "i"])
        self.assertEqual(chairs(arm, "huēhueh"),
                         ["w", "ē", "w", "e", "h"])

    def test_inuit_length_and_allophone(self):
        self.distinct("inuit-kal", ["a", "aa", "i", "e", "u", "o",
                                    "n", "nn", "ng", "nng"])
        arm = ARMS["inuit-ike"]
        self.assertNotEqual(arm.chairs["ᐃ"], arm.chairs["ᐄ"])

    def test_tlingit_laryngeal_series(self):
        self.distinct("tlingit", ["d", "t", "t'", "g", "k", "k'",
                                  "g̱", "ḵ", "ḵ'", "gw", "kw", "k'w"])
        self.distinct("tlingit", ["a", "aa", "á", "áa"])

    def test_haida_uvular_nasal_pair(self):
        self.distinct("haida", ["n", "ng", "ñ", "ñ'", "a", "aa", "áa"])

    def test_mikmaq_length_apostrophe(self):
        arm = ARMS["mikmaq"]
        self.assertEqual(chairs(arm, "a'pi"), ["a'", "p", "i"])
        self.assertEqual(arm.chairs["a'"], "A,,,2")
        self.distinct("mikmaq", ["k", "kw", "q", "qw", "w"])

    def test_cherokee_mv_and_bare_s(self):
        arm = ARMS["cherokee"]
        self.assertEqual(arm.chairs["Ᏽ"], "_F,,")   # archaic mv
        self.assertEqual(arm.chairs["Ꮝ"], "^G,,")   # bare s
        self.assertNotEqual(arm.chairs["Ꭰ"], arm.chairs["Ꭵ"])  # a/v


class TestRoundtrip(unittest.TestCase):
    def test_corpus_units_exact(self):
        for name, units in corpora_native.all_units().items():
            arm = ARMS[name]
            for label, text in units:
                with self.subTest(arm=name, unit=label):
                    original = chairs(arm, text)
                    abc, _ = arm.encode(text)
                    self.assertEqual(
                        arm.chairs_of(arm.decode(abc)), original)

    def test_word_seats_exact(self):
        for name, words in [("ojibwe", corpora_native.OJIBWE_WORDS),
                            ("mohawk", corpora_native.MOHAWK_WORDS)]:
            arm = ARMS[name]
            text = "\n".join(words)
            abc, _ = arm.encode(text)
            self.assertEqual(arm.chairs_of(arm.decode(abc)),
                             chairs(arm, text))

    def test_samples_decode(self):
        for name, arm in ARMS.items():
            with self.subTest(arm=name):
                abc = (HERE / f"sample-{name}.abc").read_text(
                    encoding="utf-8")
                self.assertTrue(abc.startswith("X:1\n"))
                self.assertIn("M:none", abc)
                self.assertTrue(arm.decode(abc))

    def test_foreign_counted_not_sounded(self):
        arm = ARMS["dine"]
        tok = arm.tokenize("Diné Bizaad 123")
        self.assertGreater(sum(tok["foreign"].values()), 0)
        abc, _ = arm.encode("Diné Bizaad 123")
        self.assertIn("foreign counted, not sounded", abc)

    def test_decode_rejects_unseated_note(self):
        with self.assertRaises(ValueError):
            ARMS["ojibwe"].decode("X:1\nK:C\n^G'' |]\n")


if __name__ == "__main__":
    unittest.main(verbosity=2)
# 93 -- Live, Love, and let Love, Live.
