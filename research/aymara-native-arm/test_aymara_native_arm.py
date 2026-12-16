#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93

    "Method of Science, Aim of Religion."

TESTS -- Aymara Native Arm: proof, not claim
============================================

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
Scientific Illuminism: the arm's claims (uniqueness, losslessness,
length-as-duration, foreign counted) stand only where these tests
measure them. A gate without proof is a claim; this file is proof.

Full inquiry: Who -- the desk, under the founder's 2026-12-16 order.
What -- unittest proof of the native arm. Where -- beside the arm,
against the witness corpus of record. When -- XVI Dec 2026.
Why -- ORDER/VALUE parted unproven against the tongue; this arm
ships with its falsification conditions executable. How -- stdlib
unittest, run: python3 -m unittest test_aymara_native_arm -v

93 -- Live, Love, and let Love, Live.
"""

import json
import re
import subprocess
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import aymara_native_arm as arm

CORPUS = (Path(__file__).parent.parent
          / "south-america-traditions-audit" / "aymara"
          / "data" / "corpus" / "ay-witness")


class TestUniqueness(unittest.TestCase):
    """DOCTRINE: every chair sounds its own seat or the arm parts."""

    def test_inventory_is_ay29(self):
        self.assertEqual(len(arm.AY29), 29)
        self.assertEqual(set(arm.AY29), set(arm.CHAIR_TO_NOTE))

    def test_all_32_tokens_unique(self):
        tokens = list(arm.CHAIR_TO_NOTE.values()) + list(
            arm.LONG_TO_NOTE.values())
        self.assertEqual(len(tokens), 32)
        self.assertEqual(len(set(tokens)), 32,
                         f"collision in {tokens}")

    def test_w_and_enye_seated(self):
        # The two chairs VALUE dropped: sounded here, distinctly.
        self.assertIn("w", arm.CHAIR_TO_NOTE)
        self.assertIn("ñ", arm.CHAIR_TO_NOTE)
        self.assertNotEqual(arm.CHAIR_TO_NOTE["w"],
                            arm.CHAIR_TO_NOTE["ñ"])

    def test_stop_places_and_manner_registers(self):
        # Place C-D-E-F-G; plain mid, aspirated high, ejective low.
        self.assertEqual(
            [arm.CHAIR_TO_NOTE[c] for c in ("p", "t", "ch", "k", "q")],
            ["C", "D", "E", "F", "G"])
        self.assertEqual(
            [arm.CHAIR_TO_NOTE[c] for c in ("ph", "th", "chh", "kh", "qh")],
            ["c", "d", "e", "f", "g"])
        self.assertEqual(
            [arm.CHAIR_TO_NOTE[c] for c in ("p'", "t'", "ch'", "k'", "q'")],
            ["C,", "D,", "E,", "F,", "G,"])


class TestTokenize(unittest.TestCase):
    def chairs(self, text):
        return arm.chairs_of(arm.tokenize(text)["phrases"])

    def test_longest_match_digraphs(self):
        self.assertEqual(self.chairs("chh"), ["chh"])   # not ch + h
        self.assertEqual(self.chairs("ch'"), ["ch'"])
        self.assertEqual(self.chairs("ll"), ["ll"])     # not l + l
        self.assertEqual(self.chairs("qhapaq"), ["qh", "a", "p", "a", "q"])

    def test_curly_apostrophe_is_ejective_and_counted(self):
        tok = arm.tokenize("jach’a")
        self.assertEqual(arm.chairs_of(tok["phrases"]), ["j", "a", "ch'", "a"])
        self.assertEqual(tok["normalizations"], 1)

    def test_case_fold_declared(self):
        self.assertEqual(self.chairs("Aymar Aru"),
                         ["a", "y", "m", "a", "r", "a", "r", "u"])

    def test_decomposed_enye_and_long_vowel(self):
        # n + combining tilde, a + combining diaeresis -> NFC chairs.
        self.assertEqual(self.chairs("ñä"), ["ñ", "ä"])


class TestLongVowelDuration(unittest.TestCase):
    """Length is duration: same anchor, held twice as long."""

    def test_long_is_double_duration_same_pitch(self):
        for short, long_ in (("a", "ä"), ("i", "ï"), ("u", "ü")):
            self.assertEqual(arm.chair_to_abc(long_),
                             arm.chair_to_abc(short) + "2")

    def test_long_roundtrips_distinct_from_short(self):
        abc, _ = arm.encode("mä mäa")
        back = arm.chairs_of(arm.decode(abc))
        self.assertEqual(back, ["m", "ä", "m", "ä", "a"])


class TestForeignCounted(unittest.TestCase):
    """Dispositions marked, never vanished."""

    def test_foreign_letters_counted_not_sounded(self):
        tok = arm.tokenize("bolivia 1992")
        self.assertEqual(tok["foreign"]["b"], 1)
        self.assertEqual(tok["foreign"]["o"], 1)
        self.assertEqual(tok["foreign"]["v"], 1)
        self.assertEqual(tok["foreign"]["1"], 1)
        self.assertEqual(tok["foreign"]["9"], 2)
        self.assertEqual(tok["foreign"]["2"], 1)
        # Only true chairs sound: l, i, i, a.
        self.assertEqual(arm.chairs_of(tok["phrases"]),
                         ["l", "i", "i", "a"])

    def test_foreign_reported_in_abc_comment_and_stats(self):
        abc, _ = arm.encode("bolivia")
        self.assertIn("% foreign counted, not sounded:", abc)
        st = arm.stats("bolivia")
        self.assertEqual(st["foreign_total"], 3)
        self.assertEqual(st["foreign_counted"], {"b": 1, "o": 1, "v": 1})


class TestABCHeaderValid(unittest.TestCase):
    def test_header_fields(self):
        abc, _ = arm.encode("Aymar aruxa arsuta aruwa.")
        lines = abc.splitlines()
        self.assertTrue(lines[0].startswith("X:"))
        headers = {ln.split(":", 1)[0]: ln.split(":", 1)[1]
                   for ln in lines if re.match(r"^[A-Z]:", ln)}
        for field in ("X", "T", "M", "L", "K"):
            self.assertIn(field, headers)
        self.assertEqual(headers["M"], "none")
        self.assertEqual(headers["L"], "1/8")
        self.assertEqual(headers["K"], "C")
        self.assertTrue(abc.rstrip().endswith("|]"))

    def test_barline_per_word(self):
        abc, _ = arm.encode("mä wiphalir yäwa")
        body = [ln for ln in abc.splitlines()
                if ln and not re.match(r"^[A-Z%]:", ln)][0]
        self.assertEqual(body.count("|"), 3)  # 3 words, final |]

    def test_decode_rejects_unseated_note(self):
        with self.assertRaises(ValueError):
            arm.decode("X:1\nT:t\nM:none\nL:1/8\nK:C\n^C D |]\n")


class TestRoundtripCorpus(unittest.TestCase):
    """Lossless on the witness corpus of record, every unit."""

    def test_corpus_present(self):
        self.assertTrue(CORPUS.is_dir(), f"corpus missing: {CORPUS}")
        self.assertEqual(len(list(CORPUS.glob("*.txt"))), 12)

    def test_roundtrip_every_witness_unit(self):
        for path in sorted(CORPUS.glob("*.txt")):
            with self.subTest(unit=path.name):
                st = arm.stats(path.read_text(encoding="utf-8"),
                               title=path.stem)
                self.assertTrue(st["roundtrip_sequence_identical"],
                                f"{path.name}: {st}")
                self.assertEqual(st["roundtrip_exact_percent"], 100.0)
                self.assertGreater(st["notes"], 0)

    def test_roundtrip_synthetic_all_chairs(self):
        text = " ".join(arm.AY29 + arm.LONG_VOWELS)
        st = arm.stats(text)
        self.assertTrue(st["roundtrip_sequence_identical"])
        self.assertEqual(st["notes"], 32)


class TestCLI(unittest.TestCase):
    def run_cli(self, *args, stdin=""):
        return subprocess.run(
            [sys.executable, str(Path(__file__).parent
                                 / "aymara_native_arm.py"), *args],
            input=stdin, capture_output=True, text=True, timeout=60)

    def test_encode_decode_cli_roundtrip(self):
        enc = self.run_cli("encode", "-", stdin="Wiphalaxa mä yäwa.")
        self.assertEqual(enc.returncode, 0, enc.stderr)
        self.assertIn("X:1", enc.stdout)
        dec = self.run_cli("decode", "-", stdin=enc.stdout)
        self.assertEqual(dec.returncode, 0, dec.stderr)
        self.assertEqual(dec.stdout.strip(), "wiphalaxa mä yäwa")

    def test_stats_cli_json(self):
        out = self.run_cli("stats", str(CORPUS / "Wiphala.txt"))
        self.assertEqual(out.returncode, 0, out.stderr)
        data = json.loads(out.stdout)
        self.assertEqual(data["roundtrip_exact_percent"], 100.0)
        self.assertIn("pitch_distribution", data)


if __name__ == "__main__":
    unittest.main()
