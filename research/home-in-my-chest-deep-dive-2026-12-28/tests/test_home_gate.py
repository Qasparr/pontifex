#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
HOME GATE TESTS — every fail proofed at its coordinate
XXVIII day of December, Dies Lunae, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2
MECHANISM: pins the court's arithmetic — form, classes, counts,
solfeggio joints, ordinal weighings — so a future edit cannot
silently move a verdict.
DOCTRINE: fails provide their proof or they are objections.
93 — Live, Love, and let Love, Live.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from home_gate import (audit_bracket, audit_equation, audit_form,
                       audit_line, audit_solfeggio, hyphen_count, ordinal)


def test_form_sums_86():
    assert audit_form() == []


def test_bar5_holds():
    assert audit_line(5, "Fuck home-less, home in my chest, hear the beat knock", 11, "A") == []


def test_bar21_swahili_holds():
    line = "Nyum-ba-ni ni pa-le mo-yo u-li-po, na-si-ki-a m-dun-do wa-ngu"
    assert hyphen_count(line) == 20
    assert audit_line(21, line, 20, "D") == []


def test_bar11_parts():
    errs = audit_line(11, "Pum-zi, m-dun-do, u-li-mi, say it in tune, say it blessed", 13, "B")
    assert len(errs) == 1 and "hyphens 15" in errs[0]


def test_class_law_breaks():
    assert audit_bracket(3, 3, "A") and audit_bracket(82, 26, "D")
    assert audit_bracket(84, 30, "D") and audit_bracket(85, 7, "A")


def test_solfeggio_two_partings():
    errs = audit_solfeggio()
    assert len(errs) == 2
    assert "396->417" in errs[0] and "639->741" in errs[1]


def test_111_equations_fail():
    assert ordinal("B") + ordinal("K") + ordinal("G") == 20
    assert audit_equation(["B", "K", "G"], 111)
    assert audit_equation(["SPIRITVS", "PVLSVS", "LINGVA"], 111)
    assert ordinal("HOME") == 41 and ordinal("QVEEN") == ordinal("KNOW") == 63
    assert ordinal("LABEL") == ordinal("CELL") == 32
    assert ordinal("DETROIT") == 91


if __name__ == "__main__":
    for name, fn in sorted(globals().items()):
        if name.startswith("test_"):
            fn()
            print("PASS", name)
# 93 — Live, Love, and let Love, Live.
