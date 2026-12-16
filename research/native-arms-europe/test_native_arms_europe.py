#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge."
# TEST_NATIVE_ARMS_EUROPE.PY — Vestigator proofs for the seven
# phonology-native arms: injectivity, every chair seated incl.
# chairs VALUE dropped, length/tone/nasal/geminate never folded,
# roundtrip exact on witness words per tongue.
# DOCTRINE: a native arm that cannot be read back is a dealing,
# not a notation (Aymara COURT NA-02). CONSTRUCTED mapping,
# ATTESTED inventory.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XVI day of December, Dies Mercurii, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# Wells: Who founder order; What proofs; Where Europe arms; When
# XVI Dec 2026; Why invertibility; How assertions per tongue.
# Inputs arm modules. Processes encode/decode/census. Outputs
# pass/fail. Tolerances exact, no tolerance on roundtrip.
# =====================================================================
import pathlib, sys, unicodedata
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import latin_native_arm as la, greek_ancient_native_arm as ga
import greek_koine_native_arm as ko, italian_medieval_native_arm as it
import danish_native_arm as da, german_native_arm as de
import french_old_middle_native_arm as fr

ARMS = [la, ga, ko, it, da, de, fr]
WITNESS = {
    la: ["arma", "quod", "virumque", "cano", "aeneas", "philosophia"],
    ga: ["μῆνιν", "ἄειδε", "θεὰ", "λόγος", "ἀρχή", "ψυχή"],
    ko: ["ἐν", "ἀρχῇ", "ἐποίησεν", "θεὸς", "λόγος"],
    it: ["chrissto", "figliolo", "misericordia", "gnomo", "scienza"],
    da: ["fyrtøiet", "havfrue", "sneedronningen", "ælling", "w"],
    de: ["wohl", "götter", "straße", "schaden", "weib", "ſeele"],
    fr: ["chanson", "emperere", "espaigne", "chevalier", "cœur"],
}

def test_injective_and_complete():
    for arm in ARMS:
        assert len(arm.NOTE_TO_CHAIR) == len(arm.CHAIRS), arm.TONGUE
        assert len(arm.CHAIR_TO_NOTE) == len(arm.CHAIRS)

def test_roundtrip_exact():
    for arm, words in WITNESS.items():
        for w in words:
            notes, foreign = arm.encode_word(w)
            assert not foreign, (arm.TONGUE, w, foreign)
            back = unicodedata.normalize("NFC", arm.decode_notes(notes))
            assert back == unicodedata.normalize("NFC", w.lower()), (arm.TONGUE, w, notes, back)

def test_dropped_chairs_restored():
    # VALUE dropped w (Danish 64, German 25,035, Italian 252,
    # French 18 notes): every one sounds here.
    for arm in (da, de, it, fr):
        notes, foreign = arm.encode_word("w")
        assert len(notes) == 1 and not foreign, arm.TONGUE

def test_length_tone_nasal_geminate_not_folded():
    # Greek long η != ε; accent decoration present; rough breathing h.
    assert ga.encode_word("η")[0] != ga.encode_word("ε")[0]
    assert ga.encode_word("ω")[0] != ga.encode_word("ο")[0]
    assert any("!accent!" in n for n in ga.encode_word("λόγος")[0])
    assert ga.encode_word("ἁ")[0][0] == ga.CHAIR_TO_NOTE["h"]
    # Italian geminate double duration, decode restores both letters.
    n1, _ = it.encode_word("pala"); n2, _ = it.encode_word("palla")
    assert n1 != n2 and it.decode_notes(n2) == "palla"
    # French nasal chair distinct from oral vowel + n.
    assert fr.encode_word("an")[0] != fr.encode_word("ane")[0][:2]
    assert len(fr.encode_word("chanson")[0]) == 4
    # German umlaut/ß distinct; Danish æ/ø/å distinct; Latin u/v, i/j.
    assert len({de.CHAIR_TO_NOTE[c] for c in "aäoöuüß"}) == 7
    assert len({da.CHAIR_TO_NOTE[c] for c in "æøå"}) == 3
    assert la.CHAIR_TO_NOTE["u"] != la.CHAIR_TO_NOTE["v"]
    assert la.CHAIR_TO_NOTE["i"] != la.CHAIR_TO_NOTE["j"]
    # Koine mergers printed as distinct chairs, none dropped.
    assert len({ko.CHAIR_TO_NOTE[c] for c in ("η", "ι", "ει")}) == 3

def test_abc_render():
    for arm, words in WITNESS.items():
        abc = arm.render_abc("witness", words)
        assert abc.startswith("X:1") and "\nK:C\n" in abc and "|]" in abc

if __name__ == "__main__":
    for name, fn in sorted(dict(globals()).items()):
        if name.startswith("test_"):
            fn(); print("PASS", name)
    print("ALL GREEN", sum(len(a.CHAIRS) for a in ARMS), "chairs across", len(ARMS), "arms")
# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
