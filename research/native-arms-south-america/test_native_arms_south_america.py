#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Method of Science, Aim of Religion."
# TEST_NATIVE_ARMS_SOUTH_AMERICA.PY -- proof gate for the ten
# phonology-native arms. MECHANISM: uniqueness (no two chairs share
# a note), roundtrip exact on every chair and on attested words,
# length/nasalization never folded, foreign counted never sounded,
# decode refuses unseated notes loudly, battery JSON seated.
# DOCTRINE: a gate without proof is a claim; these tests are the
# proof the instrument is BUILT. Composition verdicts live in
# battery-native.json and are not promoted by these tests.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XVI day of December, Dies Mercurii, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism -- Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
# Inputs: the ten arm modules + battery-native.json.
# Processes: assert the seats. Outputs: green or named failure.
# Tolerances: exact; no tolerance on roundtrip.
# =====================================================================
import json
import pathlib
import sys
import unittest

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import guarani_native_arm
import mapudungun_native_arm
import muisca_native_arm
import quechua_native_arm
import selknam_native_arm
import shipibo_native_arm
import tehuelche_native_arm
import wayuu_native_arm
import yaghan_native_arm
import yanomami_native_arm

ARMS = [m.ARM for m in (guarani_native_arm, mapudungun_native_arm,
                        quechua_native_arm, wayuu_native_arm,
                        yanomami_native_arm, shipibo_native_arm,
                        muisca_native_arm, tehuelche_native_arm,
                        selknam_native_arm, yaghan_native_arm)]

# Attested words per tongue (audit witness/wordlist seats).
WORDS = {
    "guarani": "avañe'ẽ paraguái ñamandu kuarahy",
    "mapudungun": "mapuzugun we dungun",
    "quechua": "runa simi qhichua simi tawantinsuyu",
    "wayuu": "wayuunaiki aacheemaajatü wayuu",
    "yanomami": "yanomami shirishana",
    "shipibo": "shipibo konibo",
    "muisca": "ata boza mica muyhyca hyzca bochica",
    "tehuelche": "aonekko aien aonikenk chochen",
    "selknam": "selknam onawo haruwen kloketen",
    "yaghan": "yamana yaghan mamihlapinatapai",
}


class TestArms(unittest.TestCase):
    def test_every_chair_seated_unique(self):
        # MECHANISM: note set size == chair count, per tongue.
        for arm in ARMS:
            notes = list(arm.chair_to_note.values())
            self.assertEqual(len(set(notes)), len(notes), arm.name)
            self.assertTrue(all(arm.reasoning[c] for c in arm.chair_to_note),
                            arm.name)

    def test_roundtrip_all_chairs_exact(self):
        for arm in ARMS:
            text = " ".join(arm.chair_to_note)
            abc, tok = arm.encode(text)
            self.assertEqual(dict(tok["foreign"]), {}, arm.name)
            self.assertEqual(arm.chairs_of(arm.decode(abc)),
                             list(arm.chair_to_note), arm.name)
            self.assertEqual(arm.stats(text)["roundtrip_exact_percent"],
                             100.0, arm.name)

    def test_roundtrip_attested_words(self):
        for arm in ARMS:
            abc, _ = arm.encode(WORDS[arm.name])
            back = " ".join("".join(w) for p in arm.decode(abc) for w in p)
            self.assertEqual(
                arm.chairs_of(arm.tokenize(WORDS[arm.name])["phrases"]),
                arm.chairs_of(arm.decode(abc)), arm.name)
            self.assertTrue(back, arm.name)

    def test_length_never_folded_wayuu(self):
        arm = wayuu_native_arm.ARM
        long_chairs = arm.chairs_of(arm.tokenize("aa")["phrases"])
        self.assertEqual(long_chairs, ["aa"])  # one long chair, not a+a
        self.assertEqual(arm.chair_to_note["aa"], "A,,2")
        self.assertNotEqual(arm.chair_to_note["aa"],
                            arm.chair_to_note["a"])

    def test_nasalization_never_folded_guarani(self):
        arm = guarani_native_arm.ARM
        for oral, nasal in [("a", "ã"), ("e", "ẽ"), ("i", "ĩ"),
                            ("o", "õ"), ("u", "ũ"), ("y", "ỹ")]:
            self.assertNotEqual(arm.chair_to_note[oral],
                                arm.chair_to_note[nasal])
            self.assertEqual(arm.chairs_of(
                arm.tokenize(nasal)["phrases"]), [nasal])

    def test_dropped_chairs_sound(self):
        # VALUE dropped these; the native arms seat them entire.
        self.assertIn("'", guarani_native_arm.ARM.chair_to_note)
        self.assertIn("ü", mapudungun_native_arm.ARM.chair_to_note)
        self.assertIn("w", quechua_native_arm.ARM.chair_to_note)
        self.assertIn("'", wayuu_native_arm.ARM.chair_to_note)
        self.assertIn("w", wayuu_native_arm.ARM.chair_to_note)
        self.assertIn("j", shipibo_native_arm.ARM.chair_to_note)
        self.assertIn("w", shipibo_native_arm.ARM.chair_to_note)
        self.assertIn("ñ", guarani_native_arm.ARM.chair_to_note)

    def test_foreign_counted_never_sounded(self):
        arm = quechua_native_arm.ARM
        abc, tok = arm.encode("runa simi bolivia")
        self.assertGreater(sum(tok["foreign"].values()), 0)
        self.assertIn("foreign counted, not sounded", abc)

    def test_decode_refuses_unseated_note(self):
        arm = guarani_native_arm.ARM
        with self.assertRaises(ValueError):
            arm.decode("X:1\nT:t\nK:C\n^c'' |\n")

    def test_khipu_cant_seat_printed(self):
        src = (HERE / "quechua_native_arm.py").read_text()
        self.assertIn("KHIPU", src)
        self.assertIn("CAN'T-SEAT", src)
        self.assertIn("Lift:", src)

    def test_battery_json_seated(self):
        res = json.loads((HERE / "battery-native.json").read_text())
        self.assertEqual(
            set(res), {"guarani", "mapudungun", "quechua", "wayuu",
                       "yanomami", "shipibo", "muisca",
                       "tehuelche-southern"})
        for name, r in res.items():
            self.assertIn(r["verdict"], ("BUILT", "UNBUILT"), name)
            self.assertGreater(r["notes"], 0, name)

    def test_samples_exist_and_decode(self):
        for arm in ARMS:
            p = HERE / f"sample-{arm.name}.abc"
            self.assertTrue(p.exists(), str(p))
            chairs = arm.chairs_of(arm.decode(p.read_text()))
            self.assertGreater(len(chairs), 0, arm.name)


if __name__ == "__main__":
    unittest.main(verbosity=2)
# =====================================================================
# 93 -- Live, Love, and let Love, Live.
# =====================================================================
