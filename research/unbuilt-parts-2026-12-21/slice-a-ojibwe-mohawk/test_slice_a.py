#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
    "Method of Science, Aim of Religion."
TEST_SLICE_A.PY -- pins for the Design II arms and segmenter
===========================================================
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
XXI day of December, Dies Lunae, Sol in Capricorn,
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

MECHANISM: unittest pins -- chair counts and token uniqueness,
sonority strata seats, length minimal pair, nasal seats,
roundtrip exactness, Hale classifier on known lines,
transliteration counts on a known string, Hale extraction
audit, chair-ceiling bound property, audit.json verdicts.
DOCTRINE: a value without its reasoning is not shippable, and a
design without its pins is not an instrument. Tolerances exact.
93 -- Live, Love, and let Love, Live.
"""
from __future__ import annotations

import json
import pathlib
import sys
import unittest

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1]
                       / "native-arms-north-america"))
import phrase_segmenter
from second_design_arms import MOHAWK_II, OJIBWE_II


class TestDesignII(unittest.TestCase):
    """Design II arms: strata seats with reasoning pinned."""

    def test_chair_counts(self):
        # Same inventories as Design I: axis swap, no chair
        # invented, none dropped.
        self.assertEqual(len(OJIBWE_II.chairs), 25)
        self.assertEqual(len(MOHAWK_II.chairs), 21)

    def test_tokens_unique(self):
        for arm in (OJIBWE_II, MOHAWK_II):
            notes = list(arm.chairs.values())
            self.assertEqual(len(set(notes)), len(notes))

    def test_sonority_strata(self):
        # Pitch class = stratum: low vowel A, mid B, high C,
        # sonorant D, fricative E, lenis/plain stop F,
        # fortis/glottal G. Reasoning in DESIGN-FREEZE II.
        oj = OJIBWE_II.pitch_class
        self.assertEqual(
            [oj(c) for c in ("a", "e", "o", "i", "m", "sh",
                              "b", "p", "'")],
            list("ABBCD EFGG".replace(" ", "")))
        moh = MOHAWK_II.pitch_class
        self.assertEqual(
            [moh(c) for c in ("a", "en", "on", "i", "r", "s",
                               "t", "k", "'")],
            list("ABBCDEFFG"))

    def test_length_is_duration_not_stratum(self):
        # agim/aagim minimal pair: same pitch stream, aa holds
        # duration 2. Length never folds, never re-stratifies.
        self.assertEqual(OJIBWE_II.chairs["aa"], "A,,,2")
        short = OJIBWE_II.chairs_of(
            OJIBWE_II.tokenize("agim")["phrases"])
        long = OJIBWE_II.chairs_of(
            OJIBWE_II.tokenize("aagim")["phrases"])
        self.assertNotEqual(short, long)
        self.assertEqual(
            [OJIBWE_II.pitch_class(c) for c in short],
            [OJIBWE_II.pitch_class(c) for c in long])

    def test_mohawk_nasal_seats_distinct(self):
        # e / en / e: / en: four distinct notes, one stratum B:
        # nasalization is accidental, length is duration.
        notes = {MOHAWK_II.chairs[c]
                 for c in ("e", "en", "e:", "en:")}
        self.assertEqual(len(notes), 4)
        self.assertEqual(
            {MOHAWK_II.pitch_class(c)
             for c in ("e", "en", "e:", "en:")}, {"B"})

    def test_roundtrip_word_seats(self):
        for arm, words in (
                (OJIBWE_II, ["anishinaabe", "aagim", "agim",
                             "miigwech", "boozhoo"]),
                (MOHAWK_II, ["kanien'keha", "skennen",
                             "kariwiio"])):
            for word in words:
                abc, _ = arm.encode(word)
                chairs = arm.chairs_of(
                    arm.tokenize(word)["phrases"])
                self.assertEqual(
                    arm.chairs_of(arm.decode(abc)), chairs, word)

    def test_foreign_counted_not_sounded(self):
        tok = MOHAWK_II.tokenize("kanien'keha x")
        self.assertEqual(tok["foreign"]["x"], 1)


class TestSegmenter(unittest.TestCase):
    """Hale classifier + transliteration pins."""

    def test_known_lines(self):
        self.assertEqual(phrase_segmenter.classify_line(
            "1. Onenh weghniserade wakatyerenkowa desawenna-"),
            "mohawk")
        self.assertEqual(phrase_segmenter.classify_line(
            "1. Now! to-day I have been greatly startled by "
            "your"), "english")
        self.assertEqual(phrase_segmenter.classify_line(
            "118 THE BOOK OF RITES."), "apparatus")
        self.assertEqual(phrase_segmenter.classify_line("117"),
                         "apparatus")
        self.assertEqual(phrase_segmenter.classify_line(""),
                         "apparatus")

    def test_transliteration_map_and_counts(self):
        out, counts = phrase_segmenter.transliterate_hale(
            "Karighwateghkwenh jiratighro")
        self.assertEqual(out, "karihwatehkwenh tsiratihro")
        self.assertEqual(counts["gh->h"], 3)
        self.assertEqual(counts["j->ts"], 1)

    def test_hale_extraction_audit(self):
        hale = (HERE.parents[1] / "ojibwe-mohawk-corpus"
                / "mohawk" / "raw" / "cihm_06388_djvu.txt")
        text, audit = phrase_segmenter.hale_canienega(hale)
        self.assertEqual(audit["kept_lines"], 332)
        self.assertEqual(audit["line_counts"]["english"], 363)
        # No English stopword line survives into the kept text.
        for line in text.splitlines():
            words = [w.lower().strip("'.") for w in
                     phrase_segmenter._WORD.findall(line)]
            stops = sum(w in phrase_segmenter._ENGLISH_STOPWORDS
                        for w in words)
            self.assertLess(stops, 2, line)


class TestAudit(unittest.TestCase):
    """The struck audit: verdicts and record reproduction."""

    @classmethod
    def setUpClass(cls):
        cls.audit = json.loads(
            (HERE / "audit.json").read_text(encoding="utf-8"))

    def test_eight_batteries_all_unbuilt(self):
        # Honest verdict, frozen criteria: no conjunction fired
        # in any of the eight strikes. BUILT is not claimed.
        self.assertEqual(len(self.audit["batteries"]), 8)
        for key, r in self.audit["batteries"].items():
            self.assertEqual(r["verdict"], "UNBUILT", key)
            self.assertEqual(r["built_units"], [], key)
            self.assertEqual(r["roundtrip_exact_units"],
                             r["units"], key)

    def test_record_reproduced(self):
        for tongue, checks in \
                self.audit["record_reproduction"].items():
            for field, (_mine, _rec, same) in checks.items():
                self.assertTrue(same, f"{tongue}/{field}")

    def test_ceiling_bounds_every_row(self):
        # Pooling can only shrink TVD: struck TVD never exceeds
        # the chair ceiling (rounding tolerance 0.0001).
        for key, r in self.audit["batteries"].items():
            for row in r["rows"]:
                self.assertLessEqual(
                    row["tvd"],
                    row["chair_tvd_ceiling"] + 0.0001,
                    f"{key}/{row['unit']}")

    def test_freeze_precedes_strike(self):
        freeze = (HERE / "DESIGN-FREEZE.md").read_text(
            encoding="utf-8")
        self.assertIn("WRITTEN BEFORE ANY NEW STRIKE", freeze)
        self.assertIn("All Rights Reserved without Prejudice.",
                      freeze)


if __name__ == "__main__":
    unittest.main(verbosity=2)
# 93 -- Live, Love, and let Love, Live.
