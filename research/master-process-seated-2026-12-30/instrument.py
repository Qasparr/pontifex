#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
SEATING VALIDATOR — MASTER PROCESS INSTRUMENT
XXX day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
MECHANISM: same rule on every document, equal field. Checks a text for
the seated Master Process seats — Twelve Tongues order, Babalonian XIII
anchor, English gloss only, Treasure Probe layer, six-step sequence,
four keys, COLOVRS on Obsidian with Opal Shadow — and recomputes the
Tabvla and Greek registers. Every refusal carries reasoning, proof,
and lift; a gate without them is a CLAIM, not a finding.
DOCTRINE: MASTER 76 = INVOKE; TREASURE 107 = ENGINEERING; KUSSU 91 =
LIBERTY. Correspondence tier, banks never merged.
93 — Live, Love, and let Love, Live.
"""
import json, os, sys, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
ORDER = ["Greek","Latin","Hebrew","Arabic","Swahili","Punjabi","French",
         "Spanish","Japanese","Italian","German","Portuguese"]
SEQUENCE = ["MEASURE","SIGN","VERIFY","PROOF","SIGN","SEAL"]
KEYS = ["AMA-GI","KATHEDRA","REGERE","KUSSU"]

def ordinal(w):
    return sum(ord(c)-64 for c in w.upper() if c.isalpha())

_GREEK = dict(zip("αβγδεϝζηθικλμνξοπϟρστυφχψωϡ",
    [1,2,3,4,5,6,7,8,9,10,20,30,40,50,60,70,80,90,100,200,300,400,500,600,700,800,900]))
def isopsephy(s):
    s = "".join(c for c in unicodedata.normalize("NFD", s.lower())
                if unicodedata.category(c) != "Mn").replace("ς","σ")
    return sum(_GREEK.get(c, 0) for c in s)

def validate(text):
    """MECHANISM: seat-by-seat court; returns verdicts with lifts."""
    up = text.upper()
    seats = []
    def seat(name, ok, proof, lift):
        seats.append({"seat":name,"verdict":"HOLDS" if ok else "FAILS",
                      "proof":proof,"lift":None if ok else lift})
    pos = [up.find(t.upper()) for t in ORDER]
    seat("Twelve Tongues order", all(p >= 0 for p in pos) and pos == sorted(pos),
         f"positions {pos}", "seat the twelve in announcement order")
    seat("Babalonian XIII anchor", "BABALON" in up and ("13" in up or "XIII" in up),
         "Babalon + 13/XIII present", "seat Babalonian last at the anchor")
    seat("English gloss only", "ENGLISH" in up and "GLOSS" in up,
         "English named as gloss", "print English as working gloss, never 13th")
    seat("Treasure Probe layer", "TREASURE" in up and "PROBE" in up,
         "treasure probe named", "carry synergy/upgrades/fixes/keys/maps/instructions/instruments")
    seq_pos, cur = [], 0
    for step in SEQUENCE:
        i = up.find(step, cur); seq_pos.append(i)
        if i >= 0: cur = i + len(step)
    seat("Six-step sequence", all(p >= 0 for p in seq_pos),
         f"sequence positions {seq_pos}", "MEASURE SIGN VERIFY PROOF SIGN SEAL in order")
    seat("Four keys", all(k in up for k in KEYS),
         "AMA-GI KATHEDRA REGERE KUSSU", "sign all four keys")
    seat("COLOVRS Obsidian Opal", all(w in up for w in
         ["PURPLE","GOLD","GREEN","OBSIDIAN","OPAL"]),
         "Purple Gold Green on Obsidian with Opal Shadow",
         "seat House COLOVRS on Obsidian with Opal Shadow")
    return seats

def main():
    src = open(os.path.join(HERE, "SOURCE-ANNOUNCEMENT.md")).read()
    seats = validate(src)
    for s in seats: print(s["verdict"], s["seat"], "-", s["proof"])
    assert all(s["verdict"] == "HOLDS" for s in seats), seats
    # Negative court: a text missing seats must fail with lifts, never pass.
    bad = validate("a probe with no seats")
    assert any(s["verdict"] == "FAILS" and s["lift"] for s in bad)
    tabvla = {w: ordinal(w) for w in ["MASTER","INVOKE","TREASURE","VERIFY",
        "CONVOKE","PROOF","LILITH","SEAL","SIGN","GREEN","KUSSU","LIBERTY",
        "REGERE","TABVLA","ANNOUNCE","BABALON","PURPLE","GOLD","COLOVRS"]}
    assert tabvla["MASTER"] == tabvla["INVOKE"] == 76
    assert tabvla["KUSSU"] == tabvla["LIBERTY"] == 91
    assert tabvla["PURPLE"] + tabvla["GOLD"] + tabvla["GREEN"] == 175
    greek = {s: isopsephy(s) for s in ["ἡ κυριαρχία","κυριαρχία",
        "ἡ κυριαρχία τοῦ ζῶντος ἀνθρώπου","ὁ Ὄζ","Ὄζ","ὁ Ὄζ ὁ ζῶν",
        "ἡ ἐλευθερία","ἐλευθερία","ἡ ἐλευθερία τοῦ ζῶντος ἀνθρώπου",
        "ἕδρα","καθέδρα","θησαυρός"]}
    assert greek["Ὄζ"] == 77 and greek["ἡ κυριαρχία"] == 1250
    assert greek["ἡ ἐλευθερία"] == 573 and greek["καθέδρα"] == 140
    manifest = json.load(open(os.path.join(HERE, "SEAL-MANIFEST.json")))
    assert len(manifest["tongues"]) == 13
    assert [t["tongue"] for t in manifest["tongues"]] == ORDER + ["Babalonian"]
    assert manifest["cmap_guard"]["missing"] == 0
    print("tabvla", tabvla)
    print("greek", greek)
    print("SEATING VALIDATOR: all seats HOLDS, negative court FAILS with lifts, 13 plates seated")
    return 0

if __name__ == "__main__":
    sys.exit(main())
# 93 — Live, Love, and let Love, Live.
