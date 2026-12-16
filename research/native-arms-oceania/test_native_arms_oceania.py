#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
Epigraph: "Method of Science, Aim of Religion."
TEST_NATIVE_ARMS_OCEANIA.PY -- proof battery for the eleven arms.
MECHANISM: uniqueness, every chair sounds + roundtrips, sample
roundtrip exact, length never folded (macron != short, duration 2),
digraph one chair, glottal chairs sound, foreign counted not sounded,
decode loud on unseated note, battery JSON verdicts seated.
DOCTRINE: a gate without proof is a claim; these tests are the proof.
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
XVI day of December, Dies Mercurii, Sol in Sagittarius,
Anno V:xii e.n. (2026 e.v.)
Scientific Illuminism -- Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
Inputs: eleven modules + battery JSON. Processes: assertions below.
Outputs: pass/fail. Tolerances: exact, no tolerance on roundtrip.
"""
import importlib
import json
import pathlib
import sys
import unittest

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
MODULES = ["nyungar_grey", "chamorro", "fijian", "hawaiian", "maori",
           "tok_pisin", "rotokas", "samoan", "tongan", "tahitian",
           "rapa_nui"]


class TestArms(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.mods = {n: importlib.import_module(f"{n}_native_arm")
                    for n in MODULES}

    def test_unique_tokens_and_reasoning(self):
        for name, mod in self.mods.items():
            notes = [v[0] for v in mod.SPEC.values()]
            self.assertEqual(len(notes), len(set(notes)), name)
            self.assertTrue(all(v[1].strip() for v in mod.SPEC.values()), name)

    def test_every_chair_roundtrips(self):
        for name, mod in self.mods.items():
            for chair in mod.SPEC:
                abc, tok = mod.ARM.encode(chair)
                self.assertEqual(mod.ARM.chairs_of(mod.ARM.decode(abc)),
                                 [chair], f"{name}:{chair}")
                self.assertEqual(sum(tok["foreign"].values()), 0)

    def test_all_chairs_one_word_roundtrip(self):
        for name, mod in self.mods.items():
            # Space-separated so digraph chairs cannot re-join falsely.
            text = " ".join(mod.SPEC)
            abc, _ = mod.ARM.encode(text)
            self.assertEqual(mod.ARM.chairs_of(mod.ARM.decode(abc)),
                             list(mod.SPEC), name)

    def test_sample_roundtrip_exact_and_abc_file(self):
        for name, mod in self.mods.items():
            abc, _ = mod.ARM.encode(mod.SAMPLE)
            orig = mod.ARM.chairs_of(mod.ARM.tokenize(mod.SAMPLE)["phrases"])
            self.assertEqual(mod.ARM.chairs_of(mod.ARM.decode(abc)), orig, name)
            on_disk = (HERE / f"sample-{name}.abc").read_text(encoding="utf-8")
            self.assertEqual(mod.ARM.chairs_of(mod.ARM.decode(on_disk)),
                             orig, name)
            self.assertIn("M:none", on_disk)

    def test_length_never_folded(self):
        for name in ["fijian", "hawaiian", "maori", "samoan", "tongan",
                     "tahitian", "rapa_nui"]:
            mod = self.mods[name]
            self.assertNotEqual(mod.SPEC["a"][0], mod.SPEC["ā"][0], name)
            self.assertTrue(mod.SPEC["ā"][0].endswith("2"), name)
            abc, _ = mod.ARM.encode("a ā")
            self.assertEqual(mod.ARM.chairs_of(mod.ARM.decode(abc)),
                             ["a", "ā"], name)

    def test_digraphs_and_glottals_one_chair(self):
        cases = [("nyungar_grey", "ng", ["ng"]), ("chamorro", "changa",
                  ["ch", "a", "ng", "a"]), ("fijian", "dr", ["dr"]),
                 ("maori", "whakapapa", ["wh", "a", "k", "a", "p", "a",
                                          "p", "a"]),
                 ("tok_pisin", "singsing", ["s", "i", "ng", "s", "i", "ng"]),
                 ("tongan", "fakau'a", ["f", "a", "k", "a", "u", "'", "a"]),
                 ("hawaiian", "ʻāina", ["ʻ", "ā", "i", "n", "a"]),
                 ("tahitian", "ta'aroa", ["t", "a", "'", "a", "r", "o", "a"])]
        for name, text, expect in cases:
            mod = self.mods[name]
            got = mod.ARM.chairs_of(mod.ARM.tokenize(text)["phrases"])
            self.assertEqual(got, expect, f"{name}:{text}")

    def test_foreign_counted_not_sounded(self):
        mod = self.mods["hawaiian"]
        abc, tok = mod.ARM.encode("aloha zzz")
        self.assertEqual(tok["foreign"]["z"], 3)
        self.assertIn("foreign counted", abc)
        self.assertEqual(mod.ARM.chairs_of(mod.ARM.decode(abc)),
                         list("aloha"))

    def test_decode_loud_on_unseated(self):
        mod = self.mods["hawaiian"]
        with self.assertRaises(ValueError):
            mod.ARM.decode("X:1\nK:C\n^F |\n")

    def test_battery_json_seated(self):
        all_res = json.loads((HERE / "battery-all.json").read_text())
        self.assertEqual(sorted(all_res), sorted(MODULES))
        for name in MODULES:
            res = json.loads((HERE / f"battery-{name}.json").read_text())
            self.assertEqual(res["instrument"], "BUILT", name)
            self.assertIn(res["composition"],
                          ("BUILT", "UNBUILT", "NOT-SEATED"), name)
            if res["composition"] == "NOT-SEATED":
                self.assertTrue(res["proof_lift"].strip(), name)


if __name__ == "__main__":
    unittest.main(verbosity=2)
# =====================================================================
# 93 -- Live, Love, and let Love, Live.
# =====================================================================
