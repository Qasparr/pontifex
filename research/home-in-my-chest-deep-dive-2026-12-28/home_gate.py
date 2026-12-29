#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
HOME GATE — fail-closed bar auditor for MAGVS sheet sets
XXVIII day of December, Dies Lunae, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2
MECHANISM: audits a sheet set's printed claims against its own law —
form sum, syllable-class ranges, hyphen-vs-bracket counts, solfeggio
steps, and 111 printed as equation. Fail-closed: any violation is
reported with coordinates; nothing passes by silence.
DOCTRINE: MEASURE -> SIGN -> VERIFY. A gate without proof is a claim;
this gate prints its proof (bar, bracket, count) at every refusal.
93 — Live, Love, and let Love, Live.
"""
import re

CLASSES = {"A": (9, 12), "B": (13, 16), "C": (17, 19), "D": (20, 21)}
FORM = [4, 8, 12, 8, 12, 8, 12, 12, 10]  # Intro..Outro, source p.2
SOLFEGGIO = [174, 285, 396, 417, 528, 639, 741, 852, 963]  # source p.3


def ordinal(word):
    """MECHANISM: English ordinal bank, A=1..Z=26 (V=22 inscriptional)."""
    return sum(ord(c) - 64 for c in word.upper() if c.isalpha())


def hyphen_count(line):
    """MECHANISM: source rule p.2 — hyphens mark sung syllable bounds."""
    toks = re.findall(r"[A-Za-zÀ-ÿ']+(?:-[A-Za-zÀ-ÿ']+)*", line)
    return sum(t.count("-") + 1 for t in toks)


def audit_form(form=FORM, claimed=86):
    """DOCTRINE: the form must sum to the cover's bar count, exact."""
    total = sum(form)
    return [] if total == claimed else [
        f"FORM: sections sum {total} != claimed {claimed}"]


def audit_bracket(bar, count, cls):
    """MECHANISM: bracket must sit inside its printed class range."""
    lo, hi = CLASSES[cls]
    return [] if lo <= count <= hi else [
        f"CLASS bar {bar}: [{count} {cls}] outside {cls} {lo}-{hi}"]


def audit_line(bar, line, count, cls):
    """MECHANISM: hyphen count must equal bracket; class must hold."""
    errs = audit_bracket(bar, count, cls)
    got = hyphen_count(line)
    if got != count:
        errs.append(f"COUNT bar {bar}: hyphens {got} != bracket [{count} {cls}]")
    return errs


def audit_solfeggio(freqs=SOLFEGGIO, step=111):
    """DOCTRINE: print every joint that parts from the 111 step."""
    return [f"SOLFEGGIO {a}->{b}: step {b-a} != {step}"
            for a, b in zip(freqs, freqs[1:]) if b - a != step]


def audit_equation(words, claimed):
    """MECHANISM: an equals sign is a claim; weigh it on the bank."""
    total = sum(ordinal(w) for w in words)
    return [] if total == claimed else [
        f"EQUATION {'+'.join(words)} = {total} != {claimed} (ordinal bank)"]


def full_audit():
    """MECHANISM: the Home In My Chest coordinates, as printed."""
    errs = audit_form()
    errs += audit_line(5, "Fuck home-less, home in my chest, hear the beat knock", 11, "A")
    errs += audit_line(11, "Pum-zi, m-dun-do, u-li-mi, say it in tune, say it blessed", 13, "B")
    errs += audit_bracket(3, 3, "A") + audit_bracket(82, 26, "D")
    errs += audit_solfeggio()
    errs += audit_equation(["SPIRITVS", "PVLSVS", "LINGVA"], 111)
    errs += audit_equation(["B", "K", "G"], 111)
    return errs


if __name__ == "__main__":
    problems = full_audit()
    for p in problems:
        print("GATE:", p)
    print(f"{len(problems)} gate findings (fail-closed; see MAGVS court)")
# 93 — Live, Love, and let Love, Live.
