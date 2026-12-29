#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
SHORTHAND LONGLEGGED — QAPTAIN'S LEDGER FOR VISVAL SVDOSV
KNOX NDK REGISTRY SVDOSV
XXIX day of December, Dies Martis, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2

MECHANISM: Qaptain's Ledger is a hash-chained registry of shorthand
seats. Every entry carries its long form, its shorthand, both ordinal
weights recomputed by code, the delta, and the reasoning inline — an
assignment without its reasoning is not shippable (house law
2026-10-18). The Longlegged rule (CONSTRUCTED, founder pen): a
shorthand is longlegged when a dropped letter is paid for by a V-leg
(U->V, +1 on the ordinal bank) so the weight stands unmoved.
Exemplar: VISUALA 85 -> VISVAL 85 (drop final A, -1; U->V, +1; net 0).
The Knox NDK gate is a boundary, never an accelerator: the founder's
SM-S166V is excluded by construction, Knox-spent units are refused,
only a dedicated unlocked B/E/M test unit may ever ALLOW, and no
signing impersonation road exists in this registry at all.
DOCTRINE: HEX 37 + LEX 41 = QAPTAIN 78. LVX 58 = XVL 58, the mirror
weighs the same. The founder sequence HEX LEX LVX XVL LVX C sums to
255, the full byte. XEL + LEX == GEL - LES fails literally (82 != -12)
and the fail is proofed, not rescued; the gap is 94.
93 — Live, Love, and let Love, Live.
"""
import hashlib
import json

FOUNDER_VERBATIM = (
    "Make Shorthand\n"
    "Longlegged and Qaptain' Ledger for Visval SVDOSV. "
    "KNOX NDK registry SVDOSV\n\n"
    "HEX LEX LVX XVL LVX C\n"
    "XEL+LEX==GEL-LES"
)


def ordinal(word):
    """English ordinal bank: A=1 .. Z=26, letters only."""
    return sum(ord(c) - 64 for c in word.upper() if c.isalpha())


# Each seat: (key, long form, shorthand, reasoning inline)
SEATS = [
    ("VISVAL", "VISUALA", "VISVAL",
     "Longlegged exemplar: drop final A (-1), U->V leg (+1), net 0; "
     "85 stands, where inscriptional VISVALA would weigh 86."),
    ("SVDOSV", "SUDOSU", "SVDOSV",
     "Two V-legs, no drop: 99 -> 101 (+2); pattern SV-DO-SV, the "
     "opening pair repeats at the close; 101 is prime."),
    ("QAPTAIN", "CAPTAIN", "QAPTAIN",
     "C->Q head (+14): CAPTAIN 64 = KNOX 64 rises to QAPTAIN 78; "
     "the Q tail is the ledger-keeper's leg."),
    ("HEX", "HEX", "HEX",
     "37, the ARR/FOLD/SEAL seat; HEX + LEX = QAPTAIN entire."),
    ("LEX", "LEX", "LEX",
     "41 = PAX; the law-word of the Familia, mirror XEL weighs 41."),
    ("LVX", "LVX", "LVX",
     "58 = ADVOKE = EVOKE = TABVLA = STAR; light in inscriptional dress."),
    ("XVL", "XVL", "XVL",
     "58, LVX mirrored letter for letter; the mirror weighs the same."),
    ("C", "C", "C",
     "3, the closing seat; the sequence sums to 255, the full byte."),
    ("XEL", "XEL", "XEL",
     "41, LEX reversed; XEL + LEX = 82."),
    ("GEL", "GEL", "GEL",
     "24; GEL - LES = -12, so the founder equation fails literally."),
    ("LES", "LES", "LES",
     "36; the heavier side of the minus; gap to 82 is 94 = SATVRN."),
    ("KNOX", "KNOX", "KNOX",
     "64 = CAPTAIN = VOCARE; Knox bounds, it does not accelerate."),
    ("NDK", "NDK", "NDK",
     "29; the native seat, chamber-side only."),
    ("REGISTRY", "REGISTRY", "REGISTRY",
     "121 = OMNISCIENT; the book this module keeps."),
    ("LEDGER", "LEDGER", "LEDGER",
     "51 = CODON = MARS; every entry hash-chained to the last."),
    ("SHORTHAND", "SHORTHAND", "SHORTHAND",
     "107 = TREASURE = ENGINEERING; the short hand carries the trove."),
    ("LONGLEGGED", "LONGLEGGED", "LONGLEGGED",
     "88; the V-leg pays for the dropped letter, weight unmoved."),
]

SEQUENCE = ["HEX", "LEX", "LVX", "XVL", "LVX", "C"]


def equation_court():
    """XEL+LEX == GEL-LES, judged at its literal seat."""
    lhs = ordinal("XEL") + ordinal("LEX")
    rhs = ordinal("GEL") - ordinal("LES")
    return {"lhs": lhs, "rhs": rhs, "holds": lhs == rhs,
            "gap": lhs - rhs,
            "verdict": "HOLDS" if lhs == rhs else "FAILS",
            "lift": "read == as the court test it is: the mirror pair "
                    "XEL=LEX=41 holds; the equation as written does not."}


class Refusal(Exception):
    """Fail-closed refusal carrying reasoning, proof, and lift."""

    def __init__(self, reasoning, proof, lift):
        super().__init__(reasoning)
        self.reasoning, self.proof, self.lift = reasoning, proof, lift


def knox_gate(model, knox_spent=False, unlocked=False):
    """Knox NDK boundary. Returns ALLOW only for a dedicated unlocked
    B/E/M test unit with Knox unspent; refuses everything else with
    reasoning/proof/lift. No signing road exists here."""
    if model == "SM-S166V":
        raise Refusal(
            "founder handset excluded by construction",
            "SM-S166V is the locked Verizon daily driver; chamber code "
            "refuses it on every road (house boundary, 2026-12-22)",
            "name a dedicated unlocked SM-A166B/E/M test unit")
    if knox_spent:
        raise Refusal(
            "Knox-spent unit refused",
            "a tripped Knox fuse cannot be unspent; the registry "
            "never seats a spent vault",
            "present a unit with Knox unspent")
    if model in ("SM-A166B", "SM-A166E", "SM-A166M") and unlocked:
        return "ALLOW"
    raise Refusal(
        "no seat for this unit",
        f"model {model!r} unlocked={unlocked} is outside the "
        "B/E/M test-unit seat",
        "dedicated unlocked SM-A166B/E/M, Knox unspent")


class QaptainsLedger:
    """Hash-chained shorthand registry. Entries are marked, never
    vanished: there is no delete road."""

    def __init__(self):
        self.entries = []
        self.head = "0" * 64

    def enter(self, key, long_form, shorthand, reasoning):
        if any(e["key"] == key for e in self.entries):
            raise Refusal(f"seat {key} already entered",
                          "the ledger seats each key once; a second "
                          "entry would fork the chain",
                          "enter under a new key, marked as successor")
        entry = {
            "n": len(self.entries) + 1,
            "key": key,
            "long_form": long_form,
            "shorthand": shorthand,
            "long_weight": ordinal(long_form),
            "short_weight": ordinal(shorthand),
            "reasoning": reasoning,
            "prev": self.head,
        }
        entry["delta"] = entry["short_weight"] - entry["long_weight"]
        entry["longlegged"] = (
            entry["delta"] == 0 and len(shorthand) < len(long_form))
        blob = json.dumps(entry, sort_keys=True).encode()
        entry["seal"] = hashlib.sha256(blob).hexdigest()
        self.head = entry["seal"]
        self.entries.append(entry)
        return entry

    def verify(self):
        prev = "0" * 64
        for e in self.entries:
            if e["prev"] != prev:
                return False
            body = {k: v for k, v in e.items() if k != "seal"}
            if hashlib.sha256(
                    json.dumps(body, sort_keys=True).encode()
            ).hexdigest() != e["seal"]:
                return False
            if ordinal(e["long_form"]) != e["long_weight"]:
                return False
            if ordinal(e["shorthand"]) != e["short_weight"]:
                return False
            prev = e["seal"]
        return prev == self.head


def build_ledger():
    ledger = QaptainsLedger()
    for seat in SEATS:
        ledger.enter(*seat)
    assert ledger.verify()
    return ledger


if __name__ == "__main__":
    led = build_ledger()
    for e in led.entries:
        print(f"{e['n']:2d} {e['key']:12s} {e['long_form']:12s} "
              f"{e['long_weight']:3d} -> {e['shorthand']:12s} "
              f"{e['short_weight']:3d} delta {e['delta']:+d}"
              f"{' LONGLEGGED' if e['longlegged'] else ''}")
    print("sequence", SEQUENCE, "sum",
          sum(ordinal(s) for s in SEQUENCE))
    print("equation", equation_court())
    print("head", led.head)
# 93 — Live, Love, and let Love, Live.
