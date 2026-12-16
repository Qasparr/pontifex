#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
    "Method of Science, Aim of Religion."
TESTS -- Africa native arms: proof, not claim.
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice).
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
Run: python3 -m unittest test_native_arms -v
93 -- Live, Love, and let Love, Live.
"""
import json, pathlib, sys, unittest
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import coptic_native_arm as coptic, egyptian_uniliteral_native_arm as egy
import geez_native_arm as geez, hausa_native_arm as hausa
import igbo_native_arm as igbo, manding_native_arm as manding
import dan_native_arm as dan, swahili_native_arm as swahili
import tamazight_native_arm as tamazight, yoruba_native_arm as yoruba
import taa_native_arm as taa, ju_native_arm as ju, dinka_native_arm as dinka

ARMS = [m.ARM for m in (coptic, egy, geez, hausa, igbo, manding, dan,
        swahili, tamazight, yoruba, taa, ju, dinka)]
HERE = pathlib.Path(__file__).parent


class TestUniqueness(unittest.TestCase):
    def test_every_chair_unique_note(self):
        for arm in ARMS:
            notes = list(arm.chairs.values())
            self.assertEqual(len(notes), len(set(notes)), arm.name)

    def test_inventory_sizes(self):
        sizes = {a.name: len(a.chairs) for a in ARMS}
        self.assertEqual(sizes["egyptian-uniliteral"], 24)
        self.assertEqual(sizes["geez"], 202)   # 26x7 + 4x5 labiovelar
        self.assertEqual(sizes["taa-vowel-phonation"], 31)
        self.assertEqual(sizes["tamazight"], 34)  # IRCAM 33 + extended p


class TestRoundtrip(unittest.TestCase):
    def test_all_chairs_traversal_roundtrips(self):
        for arm in ARMS:
            text = " ".join(arm.chairs)
            abc, _ = arm.encode(text)
            self.assertEqual(arm.chairs_of(arm.decode(abc)),
                             arm.flat_chairs(text), arm.name)

    def test_samples_roundtrip(self):
        for f in sorted((HERE / "samples").glob("*.abc")):
            name = f.stem.replace("sample-", "")
            arm = next(a for a in ARMS if a.name == name)
            chairs = arm.chairs_of(arm.decode(f.read_text()))
            self.assertTrue(chairs, f.name)

    def test_unknown_note_hard_error(self):
        with self.assertRaises(ValueError):
            yoruba.ARM.decode("X:1\nK:C\n^^^C |\n")


class TestNeverFolded(unittest.TestCase):
    def test_yoruba_tone_is_register(self):
        n = yoruba.ARM.chairs
        self.assertNotEqual(n["á"], n["à"])
        self.assertNotEqual(n["á"], n["a"])
        self.assertEqual(yoruba.ARM.flat_chairs("áàa"), ["á", "à", "a"])

    def test_length_is_duration(self):
        abc, _ = hausa.ARM.encode("aa a")
        self.assertIn("F,,2", abc)
        self.assertEqual(hausa.ARM.chairs_of(hausa.ARM.decode(abc)),
                         ["a", "a", "a"])

    def test_dinka_three_lengths(self):
        abc, _ = dinka.ARM.encode("a aa aaa")
        self.assertIn("F,,3", abc)
        self.assertEqual(dinka.ARM.stats("aaa")["roundtrip_exact_percent"],
                         100.0)

    def test_tamazight_gemination_duration(self):
        abc, _ = tamazight.ARM.encode("ⵜⵜ ⵜ")
        self.assertIn("D2", abc)

    def test_geez_vowel_order_register(self):
        # same consonant, orders 1/4/6 sound three registers
        notes = {geez.ARM.chairs[c] for c in "ሀሃህ"}
        self.assertEqual(len(notes), 3)

    def test_dan_nasal_and_implosive_seated(self):
        self.assertIn("bh", dan.ARM.chairs)
        self.assertIn("dh", dan.ARM.chairs)
        abc, _ = dan.ARM.encode("bhouou diông")
        self.assertEqual(dan.ARM.stats("bhouou diông")
                         ["roundtrip_exact_percent"], 100.0)

    def test_foreign_counted_never_sounded(self):
        st = yoruba.ARM.stats("ifá xyz")
        self.assertEqual(st["foreign_total"], 2)  # x,z foreign; y is a chair


class TestBattery(unittest.TestCase):
    def test_battery_json_per_source(self):
        files = sorted((HERE / "battery").glob("*.json"))
        self.assertEqual(len(files), 8)
        for f in files:
            json.loads(f.read_text())

    def test_verdicts_honest_shape(self):
        for f in (HERE / "battery").glob("*.json"):
            for tongue, r in json.loads(f.read_text()).items():
                if "rows" in r:
                    expect = "BUILT" if r["built_units"] else "UNBUILT"
                    self.assertEqual(r["composition_verdict"], expect,
                                     tongue)
                    for row in r["rows"]:
                        conj = (row["not_frequency"] and row["key"]
                                and row["phrase"])
                        self.assertEqual(conj,
                                         row["unit"] in r["built_units"])


if __name__ == "__main__":
    unittest.main()
# 93 -- Live, Love, and let Love, Live.
