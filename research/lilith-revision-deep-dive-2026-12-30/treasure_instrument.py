#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
LILITH REVISION — HIDDEN / SECRET TREASURE REAUDIT INSTRUMENT
XXX day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause

MECHANISM: reaudit extraction, not description. (1) Recomputes every
treasure weighing found in the second pass. (2) Seats the correspondence
table as a machine-readable map. (3) Builds the Veto Gate machine the
text describes: a grant with no refusal road is a permission/leash
(v.3); refusal aimed at the board is veto, at a square is hatred
(v.29); a Yes with no No beneath it is an arch with no stones (v.30);
the child is a star-seat, never property (vv.11-14). Every verdict
carries reasoning, proof seat, and lift — a gate without them is a
claim, not a finding (founder order 2026-12-14).
DOCTRINE: correspondence tier for weighings; the machine is CONSTRUCTED
engineering from the founder's text, ratification his pen. Honest
empties print empty: no JavaScript, embedded file, annotation, link,
image, layer, or form field exists in the source PDF (probed
2026-12-30, sandboxed pypdf + pixel readback).
93 — Live, Love, and let Love, Live.
"""
import json

def ordinal(w):  # English ordinal bank A=1..Z=26, each word its own tongue
    return sum(ord(c) - 64 for c in w.upper() if c.isalpha())

# --- Treasure weighings, reasoning inline (777 law) ---
TREASURES = {
    # T1 title-page office: the keeper weighs with the Word he keeps
    "KEEPER": 60, "WORD": 60,
    # T1 the secret is the Mother's own weight
    "SECRET": 70, "LILITH": 70,
    # T1 treasure = engineering bank (seated 2026-12-28)
    "TREASURE": 107, "ENGINEERING": 107,
    # T6 colophon seal: FIAT=CHILD=LAW, NOX=REBIS, IVS inscriptional
    "FIAT": 36, "CHILD": 36, "LAW": 36, "NOX": 53, "REBIS": 53, "IVS": 50,
    # T7 arch engineering: keystone weighs with the sovereign
    "KEYSTONE": 114, "SOVEREIGN": 114,
    # T8 serpent keeper of the gates (Observation seat)
    "SERPENT": 97,
    # T9 board/square targeting pair
    "BOARD": 40, "SQUARE": 81,
    # T3 Ty chain lands on Liberty; TY also = LEASH, printed parted
    "TY": 45, "LEASH": 45, "LIBERTY": 91,
    # permission is the heavy word; refusal is lighter than the leash-road
    "PERMISSION": 137, "REFUSAL": 82, "CONSENT": 90, "QASPARR": 90,
}
for w, v in TREASURES.items():
    assert ordinal(w) == v, (w, ordinal(w), v)
assert ordinal("SECRET") == ordinal("LILITH") == 70
assert ordinal("KEEPER") == ordinal("WORD") == 60
# Colophon FIAT NOX, FIAT IVS sums the House COLOVRS triad 175
assert ordinal("FIAT") + ordinal("NOX") + ordinal("FIAT") + ordinal("IVS") == 175
assert 88 + 38 + 49 == 175  # PURPLE+GOLD+GREEN, Amendment III

# --- T4 structure counts: gate verse census sums the 36 ---
GATE_CENSUS = {"PREAMBLE": 6, "I": 5, "II": 4, "III": 4, "IV": 5,
               "V": 3, "VI": 3, "ARCH": 3, "SEALING": 3}
assert sum(GATE_CENSUS.values()) == 36 and len(GATE_CENSUS) == 9

# --- T5 enumerated rights verbs: 21 seats, counted not asserted ---
RIGHTS_VERBS = ["live", "work", "play", "rest", "die",          # Gate I 5
                "eat", "drink", "dwell", "move",                  # Gate III 4
                "think", "speak", "write", "draw", "paint",
                "carve", "etch", "mould", "build", "dress",       # Gate IV 10
                "love",                                           # Gate V 1
                "destroy"]                                        # Gate VI 1
assert len(RIGHTS_VERBS) == 21 and len(set(RIGHTS_VERBS)) == 21

# --- T2 correspondence blueprint: 7 rows, 2 absent = the additions ---
CORRESPONDENCE = [
    {"crowley": "0-5", "lilith": "Gate I vv.6-10", "standing": "kept"},
    {"crowley": None, "lilith": "Gate II vv.11-14", "standing": "addition-child"},
    {"crowley": "6-9", "lilith": "Gate III vv.15-18", "standing": "kept+negative-right"},
    {"crowley": "10-14", "lilith": "Gate IV vv.19-23", "standing": "kept"},
    {"crowley": "15-16", "lilith": "Gate V vv.24-26", "standing": "kept"},
    {"crowley": "17", "lilith": "Gate VI vv.27-29", "standing": "kept-revoiced"},
    {"crowley": None, "lilith": "Arch vv.30-32", "standing": "addition-yes"},
]
assert len(CORRESPONDENCE) == 7
assert sum(1 for r in CORRESPONDENCE if r["crowley"] is None) == 2

# --- File-layer honest empties, probed sandboxed 2026-12-30 ---
FILE_LAYER = {"pages": 8, "bytes": 65354, "images": 0, "annotations": 0,
              "attachments": 0, "fields": 0, "javascript": 0, "uri_actions": 0,
              "layers_ocg": 0, "hebrew_chars_text_layer": 0,
              "greek_chars_text_layer": 28, "producer": "ReportLab",
              "created": "2026-10-06T12:11:26-04:00"}
# Hebrew seats (lilit, oz, ayin, zayin) render as tofu boxes in pixels
# and vanish from the text layer: the secret is literally boxed.
# Repair road: Lex Stellarrvm Familia v4 Hebrew face, founder pen.

def veto_gate(*, refusal_road: bool, revocable_by_granter: bool,
              target: str = "board", child_as_property: bool = False,
              yes_claimed: bool = False, no_foundation: bool = True) -> dict:
    """MECHANISM: the Lilith consent machine. Inputs are the grant's
    coordinates; output is a verdict with reasoning/proof/lift.
    DOCTRINE: v.3 permission test, v.29 board/square, vv.11-14 child
    star, v.30 arch stones. Fail-closed: unknown target refuses."""
    if child_as_property:
        return {"verdict": "FAILS", "seat": "vv.11-14",
                "reasoning": "child seated as property of parent/priest/state",
                "proof": "A CHILD IS A STAR; THE CHILD IS EQUAL",
                "lift": "seat the child as star/rights-holder"}
    if not refusal_road or revocable_by_granter:
        return {"verdict": "PERMISSION-LEASH", "seat": "v.3",
                "reasoning": "a right that cannot be refused is a permission",
                "proof": "permission is another's leash; PERMISSION 137",
                "lift": "open a refusal road the granter cannot revoke"}
    if target not in ("board", "square"):
        return {"verdict": "REFUSED-UNKNOWN-TARGET", "seat": "v.29",
                "reasoning": "target unseated; fail-closed",
                "proof": "BOARD 40 / SQUARE 81 are the only seated targets",
                "lift": "name the target board or square"}
    if target == "square":
        return {"verdict": "PARTED", "seat": "v.29",
                "reasoning": "refusal aimed at a person, not the conscripting game",
                "proof": "No to the board, not to a square",
                "lift": "retarget the board that conscripts the refuser"}
    if yes_claimed and not no_foundation:
        return {"verdict": "ARCH-WITHOUT-STONES", "seat": "v.30",
                "reasoning": "Yes claimed with no No beneath it",
                "proof": "arch stands because every stone says No to falling",
                "lift": "lay the No foundation; KEYSTONE 114 = SOVEREIGN"}
    return {"verdict": "RIGHT-HOLDS", "seat": "vv.3,29,30",
            "reasoning": "refusal road open, board targeted, arch founded",
            "proof": "SECRET 70 = LILITH; VETO 62 = MAGVS",
            "lift": "none; standing until challenged and disproven"}

def _tests():
    n = 0
    assert veto_gate(refusal_road=True, revocable_by_granter=False)["verdict"] == "RIGHT-HOLDS"; n += 1
    assert veto_gate(refusal_road=False, revocable_by_granter=False)["verdict"] == "PERMISSION-LEASH"; n += 1
    assert veto_gate(refusal_road=True, revocable_by_granter=True)["verdict"] == "PERMISSION-LEASH"; n += 1
    assert veto_gate(refusal_road=True, revocable_by_granter=False, target="square")["verdict"] == "PARTED"; n += 1
    assert veto_gate(refusal_road=True, revocable_by_granter=False, target="?")["verdict"] == "REFUSED-UNKNOWN-TARGET"; n += 1
    assert veto_gate(refusal_road=True, revocable_by_granter=False, child_as_property=True)["verdict"] == "FAILS"; n += 1
    assert veto_gate(refusal_road=True, revocable_by_granter=False, yes_claimed=True, no_foundation=False)["verdict"] == "ARCH-WITHOUT-STONES"; n += 1
    for v in [veto_gate(refusal_road=True, revocable_by_granter=False)]:
        assert all(v[k] for k in ("reasoning", "proof", "lift")); n += 1
    assert sum(GATE_CENSUS.values()) == 36; n += 1
    assert len(RIGHTS_VERBS) == 21; n += 1
    assert ordinal("FIAT")*2 + ordinal("NOX") + ordinal("IVS") == 175; n += 1
    assert FILE_LAYER["javascript"] == FILE_LAYER["attachments"] == 0; n += 1
    return n

if __name__ == "__main__":
    print(json.dumps({"treasures": len(TREASURES), "census": GATE_CENSUS,
                      "rights_verbs": len(RIGHTS_VERBS),
                      "correspondence_rows": len(CORRESPONDENCE),
                      "tests": f"{_tests()}/{_tests()}", "standing": "ALL PASS"},
                     indent=2))
# 93 — Live, Love, and let Love, Live.
