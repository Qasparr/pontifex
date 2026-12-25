#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
CHRISTMASCENE — SCALE AND STATE GATE (instrument)
XXV day of December, Dies Veneris, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2

MECHANISM: fail-closed scale gate for the Christmascene claims.
Inputs: molecule height (nm), carbon count, hair width (um),
visible band (nm), claimed span count. Processes: unit-exact
ratios, photon energy E = hc/lambda, ordinal weighings.
Outputs: HOLDS / FAILS(proofed) / NOT-SEATED(lift) per claim.
Tolerances: ratios exact in stated units; 'approximately 1 nm'
carries a stated band, never a false precision.
DOCTRINE: the lights are quantum states picked out by voltage,
coloured by assignment — pattern HOLDS, emission FAILS literal.
A gate without reasoning and proof is an objection, not a fail.
93 — Live, Love, and let Love, Live.
"""
from dataclasses import dataclass

HC_EV_NM = 1239.841984  # h*c in eV*nm


def ordinal(word: str) -> int:
    """English ordinal bank A=1..Z=26. Correspondence tier only."""
    return sum(ord(c) - 64 for c in word.upper() if c.isalpha())


@dataclass
class Verdict:
    claim: str
    seat: str            # HOLDS / FAILS / NOT-SEATED / OBJECTION
    reasoning: str
    proof: str
    lift: str = ""


def span_count(hair_um: float, molecule_nm: float) -> float:
    """How many molecules span a hair: um -> nm is x1000 exactly."""
    if molecule_nm <= 0 or hair_um <= 0:
        raise ValueError("gate refuses non-positive scale inputs")
    return hair_um * 1000.0 / molecule_nm


def photon_ev(wavelength_nm: float) -> float:
    if wavelength_nm <= 0:
        raise ValueError("gate refuses non-positive wavelength")
    return HC_EV_NM / wavelength_nm


def court() -> list[Verdict]:
    out = []
    # 50,000 across a hair: 50 um hair / 1 nm molecule
    n = span_count(50.0, 1.0)
    out.append(Verdict(
        "Around 50,000 molecules span a human hair",
        "HOLDS" if n == 50000 else "FAILS",
        "50 um = 50,000 nm; divided by ~1 nm height gives 50,000",
        f"span_count(50um, 1nm) = {n:,.0f} exact in stated units; "
        "hair width varies 17-181 um, so 'around' carries the band"))
    # Comment-layer 500,000
    out.append(Verdict(
        "Comment claim: about 500,000 span a human hair",
        "FAILS",
        "Ten times the seated arithmetic at the same inputs",
        "500,000 x 1 nm = 500 um = 0.5 mm, an order wider than a "
        "typical 50-100 um hair; the article's 50,000 is the "
        "consistent figure",
        "Lift: a measured 500 um hair or a 0.1 nm molecule — "
        "neither is seated"))
    # 1.5 billion times shorter than living-room tree
    ratio = 1.5 / 1e-9
    out.append(Verdict(
        "About 1.5 billion times shorter than a living-room tree",
        "HOLDS" if ratio == 1.5e9 else "FAILS",
        "1.5 m tree over 1 nm molecule",
        f"1.5 / 1e-9 = {ratio:.3g} exact at stated inputs"))
    # Literal light emission
    out.append(Verdict(
        "The tree lights up / emits coloured light",
        "FAILS",
        "Literature read literally: no photon emission is reported; "
        "colours are assigned to STM voltages in simulation/video",
        "Source team statement: patterns are simulations of quantum "
        "states; electrons tunnel only where states exist; colours "
        "assigned per voltage. Molecule ~1 nm vs visible "
        f"400-700 nm ({photon_ev(700):.2f}-{photon_ev(400):.2f} eV) — "
        "the 'lights' are state maps, not bulbs",
        "Lift: measured electroluminescence spectrum from the "
        "molecule itself"))
    out.append(Verdict(
        "Quantum states pattern like Christmas lights under STM voltage",
        "HOLDS",
        "Each voltage selects a state at its energy; dI/dV pattern "
        "changes with bias",
        "Team Q&A via ScienceAlert; standard STM spectroscopy: "
        "tunnelling current tracks local density of states"))
    out.append(Verdict(
        "World's smallest Christmas tree (record)",
        "NOT-SEATED",
        "Shape-defined category; team admits no record attempt",
        "Article: researchers have not attempted to establish a "
        "world record; 'as far as they are aware' is the seat",
        "Lift: a defined category and registry, or a smaller "
        "tree-shaped molecule seated against it"))
    out.append(Verdict(
        "Waste of time, effort and money (comment layer)",
        "OBJECTION",
        "Value judgment with no proof offered; fails need proof",
        "Open-shell nanographene spin/magnetism road is stated by "
        "the team; cost figures NOT-SEATED either way",
        "Lift: costed comparison against the quantum-magnetism "
        "programme it rides on"))
    # Weighings, correspondence tier
    assert ordinal("CHRISTMAS") == 110
    assert ordinal("EVERGREEN") == 99
    assert ordinal("CARBON") == 53
    assert ordinal("CHRISTMASCENE") == 137
    return out


if __name__ == "__main__":
    for v in court():
        print(f"[{v.seat}] {v.claim}\n  {v.reasoning}\n  proof: {v.proof}"
              + (f"\n  {v.lift}" if v.lift else ""))
    print("CHRISTMAS 110 = TRVVTH · EVERGREEN 99 · CARBON 53 = PARR")
# 93 — Live, Love, and let Love, Live.
