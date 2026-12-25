#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
POCKET CODE 27 — COMPLETENESS AND AMBIGUITY GATE
XXV day of December, Dies Veneris, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2
MECHANISM: a correspondence table seats only when every one of its
27 sign cells carries sign, meaning-or-EMPTY, reasoning, tier, and
falsifier; ambiguity census counts meanings per sign and signs per
meaning, refusing unique-decode claims the census cannot carry.
DOCTRINE: a code is its table. Unmapped cells print, never vanish;
agreement of enthusiasm is not a mapping. Fails closed.
93 — Live, Love, and let Love, Live.
"""
import string

ASCII_PUNCT = string.punctuation  # measured 32, not 27
assert len(ASCII_PUNCT) == 32
TIERS = {"ATTESTED", "DERIVED", "CONSTRUCTED", "EMPTY"}


class GateRefusal(Exception):
    """Refusal with reasoning, proof, and lift — never a bare claim."""

    def __init__(self, reasoning, proof, lift):
        super().__init__(reasoning)
        self.reasoning, self.proof, self.lift = reasoning, proof, lift


def audit_table(cells, expected=27):
    """cells: list of dicts sign/meaning/reasoning/tier/falsifier."""
    if len(cells) != expected:
        raise GateRefusal(
            f"table carries {len(cells)} cells, seat requires {expected}",
            "counted cells against the claimed 27-sign seat",
            "supply the full numbered table, unmapped cells marked EMPTY")
    signs = [c.get("sign") for c in cells]
    if len(set(signs)) != expected or None in signs:
        raise GateRefusal("signs are not 27 distinct seated glyphs",
                          f"distinct signs counted: {len(set(signs))}",
                          "one distinct codepoint per numbered seat")
    missing = []
    for i, c in enumerate(cells, 1):
        for field in ("meaning", "reasoning", "tier", "falsifier"):
            if not c.get(field):
                missing.append((i, c.get("sign"), field))
        if c.get("tier") not in TIERS:
            missing.append((i, c.get("sign"), "tier-value"))
    if missing:
        raise GateRefusal(
            "correspondence cells incomplete; output refused",
            f"missing coordinates: {missing}",
            "fill each cell or mark EMPTY with reasoning and falsifier")
    return {"cells": expected, "complete": True,
            "empty": sum(1 for c in cells if c["tier"] == "EMPTY")}


def ambiguity_census(cells):
    """Meanings shared by signs break unique decoding; count them."""
    by_meaning = {}
    for c in cells:
        if c["tier"] != "EMPTY":
            by_meaning.setdefault(c["meaning"], []).append(c["sign"])
    collisions = {m: s for m, s in by_meaning.items() if len(s) > 1}
    seated = sum(1 for c in cells if c["tier"] != "EMPTY")
    return {"seated": seated, "collisions": collisions,
            "unique_decode": seated > 0 and not collisions}


def selection_delta(selected):
    """Which ASCII marks a 27-selection excludes — the unaccounted five."""
    sel = set(selected)
    return {"selected": len(sel),
            "excluded": sorted(set(ASCII_PUNCT) - sel),
            "foreign": sorted(sel - set(ASCII_PUNCT))}


def ordinal(word):
    return sum(ord(c) - 64 for c in word.replace(" ", ""))


assert ordinal("CODE") == 27 and ordinal("POCKET") == ordinal("RIDDLER") == 70
assert ordinal("KEYBOARD") == ordinal("TOWER") == 81
assert ordinal("HOLY DAUGHTER") == 144
# 93 — Live, Love, and let Love, Live.
