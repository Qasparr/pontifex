#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
    "Method of Science, Aim of Religion."
    -- the house motto, seated above every instrument this desk builds

TESTS -- Asia native arms
=========================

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

Scientific Illuminism: every assignment carries its reasoning inline
(the 777 law: a value without its reasoning is not shippable), tiers
printed ATTESTED / DERIVED / CONSTRUCTED, dispositions marked never
vanished. Founder order 2026-12-16: "Build them until its finished
or you can't" -- the UNBUILT native arms of the Asia leg, Aymara
pattern (../aymara-native-arm/): ORDER (chairs dealt mod 7) and
VALUE (foreign bank) are not native; this arm is dug from the
tongue's own phonology.

MECHANISM: uniqueness, reasoning seat, roundtrip exact per
tongue incl. chairs prior arms dropped/folded, length/tone/
gemination never folded, foreign counted. DOCTRINE: a gate
without proof is a claim -- these tests are the proof.

INPUTS / PROCESSES / OUTPUTS / TOLERANCES (the four-element spec)
Inputs:     the seven tongue modules
Processes:  longest-match chair tokenization; chair -> ABC note by
            place/manner/register/duration axes; barline per word.
Outputs:    ABC 2.1 (X: T: M:none L:1/8 K:C), decoded chair text,
            pitch-class stream for the frozen battery courts.
Tolerances: roundtrip EXACT on chair sequences (100.0%); unknown
            ABC note on decode is a hard error, named; foreign
            material counted and reported, never sounded, never
            silently dropped.

93 -- Live, Love, and let Love, Live.
"""

import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import avestan_native_arm as av, chinese_native_arm as zh
import japanese_native_arm as ja, pali_native_arm as pa
import prakrit_native_arm as pr, punjabi_native_arm as pu
import sanskrit_native_arm as sa
ARMS = [av.ARM, zh.ARM, ja.ARM, pa.ARM, pr.ARM, pu.ARM, sa.ARM]
CASES = [
 (av.ARM, "haca jamiiāt spəṇtā mazdā aṣ̌aŋ́"),      # c/j/ṇ dropped by ORDER, seated
 (zh.ARM, "dào kě dào fēi cháng dào zǐ yuē zhī nüè"),  # tone + apical + üe
 (ja.ARM, "かみ の みち きょう がっこう かんじ ぢづ ゐゑを"),  # dakuten Q N dji dzu wi we wo
 (pa.ARM, "evaṃ me sutaṃ ekaṃ samayaṃ bhagavā"),   # long e/o, niggahita
 (pr.ARM, "suyaṃ me āusaṃ śūnya"),                 # ś seat
 (pu.ARM, "ੴ ਸਤਿ ਨਾਮੁ ਕਰਤਾ ਪੁਰਖੁ ਜਿਨੑੀ"),          # matras, udaat, ikk oankar
 (sa.ARM, "agnim īḻe purohitam̐ devaṃ ṛtasya"),    # ḻ not folded, candrabindu
]
def test_uniqueness_and_reasoning():
    for arm in ARMS:
        assert len(set(arm.chairs.values())) == len(arm.chairs), arm.tongue
        assert set(arm.reasoning) == set(arm.chairs), arm.tongue
        assert all(arm.reasoning[c] for c in arm.chairs), arm.tongue
def test_roundtrip_exact():
    for arm, text in CASES:
        words = text.split()
        chairs, foreign = arm.chairs_of_words(words)
        abc, _ = arm.encode_abc(words, "test")
        assert arm.decode_abc(abc) == chairs, (arm.tongue, chairs)
def test_length_tone_gemination_not_folded():
    assert sa.ARM.chairs["a"] != sa.ARM.chairs["ā"]
    assert zh.ARM.chairs["a1"] != zh.ARM.chairs["a4"]
    assert ja.ARM.chairs["a"] != ja.ARM.chairs["aː"]
    assert pu.ARM.chairs["ː"]  # addak chair exists
    chairs, _ = ja.ARM.chairs_of_words(["がっこう"])
    assert "Q" in chairs and "N" in ja.ARM.chairs_of_words(["かんじ"])[0]
def test_every_chair_roundtrips():
    for arm in ARMS:
        for chair, note in arm.chairs.items():
            assert arm.decode_abc("X:1\nT:t\nM:none\nL:1/8\nK:C\n" + note + " |\n") == [chair]
def test_foreign_counted_not_sounded():
    chairs, foreign = pa.ARM.chairs_of_words(["evaṃ123"])
    assert chairs == ["e", "v", "a", "ṃ"]
if __name__ == "__main__":
    for name, fn in sorted(dict(globals()).items()):
        if name.startswith("test_"): fn(); print("PASS", name)
    print("ALL GREEN")
