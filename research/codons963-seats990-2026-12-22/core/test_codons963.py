#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93

    "Do what thou wilt shall be the whole of the Law."
    "Love is the law, love under will."

================================================================================
TESTS -- 963 CODONS x 990 SEATS ENGINE CORE (Slice A)
A Scientific Illuminist test battery: every spec count asserted fail-closed.
================================================================================

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
XXII day of December, Dies Martis, Sol in Capricorn,
Anno V:xii e.n. (2026 e.v.)  --  civil date 2026-12-22

Classification: Enterprise - Educational - Research & Development
Method of Science, Aim of Religion

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR,
All Rights Reserved, Without Prejudice. Right of claim hereby reserved
and coined under the authority of the Living Man.

THE FULL INQUIRY: WHO -- the desk, under the founder's Flagpole, testing
Slice A. WHAT -- every count and coordinate in the 2026-12-22 plate spec,
asserted exactly. WHERE -- beside codons963.py; run: python3
test_codons963.py (also pytest-compatible). WHEN -- 2026-12-22 and every
run thereafter; deterministic. WHY -- a claim without proof is a claim,
not a finding; these tests are the proof seat. HOW -- stdlib unittest,
fail-closed asserts, zero tolerance on every integer.

THE WELLS: (1) the founder's plate spec; (2) the standard genetic code,
NCBI translation table 1, checked here independently of the engine's own
table construction where it matters (AUG, the stops, spot codons);
(3) arithmetic; (4) Slice B station counts 315/330/318, gates 15/0/12.

Inputs: the built ledger. Processes: recount and coordinate checks.
Outputs: pass/fail per test. Tolerances: exact; any parting fails.

93 -- Live, Love, and let Love, Live.
"""

import json
import sys
import unittest
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import codons963 as engine  # noqa: E402

PRIME = engine.PRIME
CROWN = engine.CROWN
SEATS = engine.build_seats()
BY_ID = {s.seat_id: s for s in SEATS}
CODONS = [s for s in SEATS if s.codon_number is not None]
GATES = [s for s in SEATS if s.kind == "gate"]


class TestFrameCounts(unittest.TestCase):
    """DOCTRINE: 963 codons + 27 gates = 990 seats; the 510 law in numbers.
    MECHANISM: recount from the ledger, never from the constants alone."""

    def test_total_seats_codons_gates(self):
        self.assertEqual(len(SEATS), 990)
        self.assertEqual(len(CODONS), 963)
        self.assertEqual(len(GATES), 27)
        self.assertEqual(len(CODONS) + len(GATES), len(SEATS))

    def test_spec_arithmetic_identities(self):
        self.assertEqual(9 * 107, 963)          # Crown Solfeggio count
        self.assertEqual(66 * 15, 990)          # branches x registers
        self.assertEqual(15 * 64 + 3, 963)      # ledger 960 + 3 Crown
        self.assertEqual(963 + 27, 990)         # 510 law: gates added

    def test_registers_and_blocks(self):
        self.assertEqual(sorted({s.register for s in SEATS}),
                         list(range(1, 16)))
        for register in range(1, 16):
            block = [s for s in SEATS if s.register == register]
            self.assertEqual(len(block), 66, f"R{register} block size")
            self.assertEqual([s.position_in_register for s in block],
                             list(range(1, 67)))
            self.assertEqual(block[0].seat_number, (register - 1) * 66 + 1)
            self.assertEqual(block[-1].seat_number, register * 66)

    def test_per_register_codon_gate_split(self):
        # 12 registers 64 codons + 2 gates; crown R13-R15 65 + 1.
        for register in range(1, 16):
            block = [s for s in SEATS if s.register == register]
            n_codons = sum(1 for s in block if s.codon_number is not None)
            n_gates = sum(1 for s in block if s.kind == "gate")
            if register in (13, 14, 15):
                self.assertEqual((n_codons, n_gates), (65, 1), f"R{register}")
            else:
                self.assertEqual((n_codons, n_gates), (64, 2), f"R{register}")

    def test_numbering_contiguous(self):
        self.assertEqual([s.seat_number for s in SEATS], list(range(1, 991)))
        self.assertEqual([s.seat_id for s in SEATS],
                         [f"S-{n:03d}" for n in range(1, 991)])
        self.assertEqual(sorted(s.codon_number for s in CODONS),
                         list(range(1, 964)))

    def test_deterministic_rebuild(self):
        self.assertEqual(engine.build_seats(), SEATS)


class TestDress(unittest.TestCase):
    """DOCTRINE: prime dresses positions, crown ring dresses the whole
    codon; R1 0000 is the original cube unchanged.
    MECHANISM: pattern table and rendered notation checked seat by seat."""

    def test_patterns_0000_to_1110(self):
        patterns = [engine.dress_pattern(r) for r in range(1, 16)]
        self.assertEqual(patterns, [format(n, "04b") for n in range(15)])
        self.assertEqual(patterns[0], "0000")
        self.assertEqual(patterns[-1], "1110")
        self.assertNotIn("1111", patterns)  # full dress held in reserve

    def test_r1_undressed_original(self):
        r1_codons = [s for s in CODONS if s.register == 1]
        self.assertEqual(len(r1_codons), 64)
        self.assertEqual([s.base_codon for s in r1_codons],
                         list(engine.BASE_CODONS))
        for seat in r1_codons:
            self.assertEqual(seat.dressed_codon, seat.base_codon)

    def test_every_register_seats_all_64_base_codons(self):
        for register in range(1, 16):
            bases = Counter(s.base_codon for s in CODONS
                            if s.register == register and not s.is_crown_stop)
            self.assertEqual(bases, Counter(engine.BASE_CODONS),
                             f"R{register} base cube")

    def test_dress_rendering_examples(self):
        self.assertEqual(engine.dress_codon("AUG", "0000"), "AUG")
        self.assertEqual(engine.dress_codon("AUG", "1000"), "AUG" + CROWN)
        self.assertEqual(engine.dress_codon("AUG", "0001"),
                         "AU" + "G" + PRIME)
        self.assertEqual(engine.dress_codon("UGA", "1110"),
                         "U" + PRIME + "G" + PRIME + "A" + CROWN)
        self.assertEqual(engine.dress_codon("UAA", "1100"),
                         "U" + PRIME + "AA" + CROWN)
        self.assertEqual(engine.dress_codon("UAG", "1101"),
                         "U" + PRIME + "AG" + PRIME + CROWN)

    def test_amino_acid_inherited_every_dress(self):
        for seat in CODONS:
            self.assertEqual(seat.amino_acid,
                             engine.GENETIC_CODE[seat.base_codon])
            self.assertEqual(seat.amino_acid_name,
                             engine.AMINO_ACID_NAMES[seat.amino_acid])


class TestGeneticCode(unittest.TestCase):
    """DOCTRINE: standard code; start AUG = Met; stops UAA/UAG/UGA.
    MECHANISM: independent spot checks against known table entries."""

    def test_code_table(self):
        code = engine.GENETIC_CODE
        self.assertEqual(len(code), 64)
        self.assertEqual(code["AUG"], "M")
        self.assertEqual(code["UGG"], "W")   # Trp, the other singleton
        self.assertEqual(code["UUU"], "F")
        self.assertEqual(code["GGG"], "G")
        self.assertEqual(code["AAA"], "K")
        stops = sorted(c for c, aa in code.items() if aa == "*")
        self.assertEqual(stops, ["UAA", "UAG", "UGA"])
        # 20 amino acids + stop, no more, no less.
        self.assertEqual(len(set(code.values())), 21)

    def test_start_seated_15_times(self):
        starts = [s for s in SEATS if s.is_start]
        self.assertEqual(len(starts), 15)
        self.assertEqual(sorted(s.register for s in starts),
                         list(range(1, 16)))  # once in every dress
        for seat in starts:
            self.assertEqual(seat.base_codon, "AUG")
            self.assertEqual(seat.amino_acid_name, "Met")

    def test_stop_seats_45_plus_3(self):
        stops = [s for s in SEATS if s.is_stop]
        branch = [s for s in stops if not s.is_crown_stop]
        crown = [s for s in stops if s.is_crown_stop]
        self.assertEqual(len(stops), 48)
        self.assertEqual(len(branch), 45)   # 3 per register x 15
        self.assertEqual(len(crown), 3)
        for register in range(1, 16):
            self.assertEqual(
                sum(1 for s in branch if s.register == register), 3)


class TestCrownStops(unittest.TestCase):
    """DOCTRINE: Crown Stops in the Omega seats of R13/R14/R15, ordered
    UAA, UAG, UGA, so S-990 is codon #963 U'G'A crowned.
    MECHANISM: exact seat ids, codon numbers, and dressed notation."""

    def test_crown_stop_seats(self):
        expected = [
            # register, seat_id, codon_number, base, dressed
            (13, "S-858", 833, "UAA", "U" + PRIME + "AA" + CROWN),
            (14, "S-924", 898, "UAG", "U" + PRIME + "AG" + PRIME + CROWN),
            (15, "S-990", 963, "UGA", "U" + PRIME + "G" + PRIME + "A" + CROWN),
        ]
        for register, seat_id, codon_number, base, dressed in expected:
            seat = BY_ID[seat_id]
            self.assertEqual(seat.register, register)
            self.assertEqual(seat.position_in_register, 66)  # Omega seat
            self.assertEqual(seat.kind, "crown_stop")
            self.assertTrue(seat.is_crown_stop and seat.is_stop)
            self.assertEqual(seat.codon_number, codon_number)
            self.assertEqual(seat.base_codon, base)
            self.assertEqual(seat.dressed_codon, dressed)
            self.assertEqual(seat.station, 911)  # Omega station

    def test_final_seat_is_codon_963(self):
        final = SEATS[-1]
        self.assertEqual(final.seat_id, "S-990")
        self.assertEqual(final.codon_number, 963)
        self.assertEqual(final.base_codon, "UGA")

    def test_dressed_collision_courted(self):
        # Known, printed inconsistency: in each crown register the base
        # stop and the Crown Stop share one dressed string. Identity is
        # by seat id. This test pins the collision so it cannot grow.
        for register in (13, 14, 15):
            dressed = Counter(s.dressed_codon for s in CODONS
                              if s.register == register)
            doubles = [d for d, n in dressed.items() if n == 2]
            self.assertEqual(len(doubles), 1, f"R{register} collision")
            self.assertTrue(all(n <= 2 for n in dressed.values()))


class TestGatesAndStations(unittest.TestCase):
    """DOCTRINE: Alpha gates on station 311, Omega gates on 911, center
    611 zero gates; codons by station 315 / 330 / 318 (Slice B counts).
    MECHANISM: residue design recounted from seat numbers."""

    def test_gate_kinds(self):
        alpha = [s for s in GATES if s.gate_kind == "alpha"]
        omega = [s for s in GATES if s.gate_kind == "omega"]
        self.assertEqual(len(alpha), 15)
        self.assertEqual(len(omega), 12)
        for seat in alpha:
            self.assertEqual(seat.position_in_register, 1)
        for seat in omega:
            self.assertEqual(seat.position_in_register, 66)
            self.assertNotIn(seat.register, (13, 14, 15))

    def test_station_counts(self):
        codons_by = Counter(s.station for s in CODONS)
        gates_by = Counter(s.station for s in GATES)
        seats_by = Counter(s.station for s in SEATS)
        self.assertEqual(dict(codons_by), {311: 315, 611: 330, 911: 318})
        self.assertEqual(gates_by[311], 15)
        self.assertEqual(gates_by[911], 12)
        self.assertEqual(gates_by[611], 0)       # center: zero gates
        self.assertEqual(dict(seats_by), {311: 330, 611: 330, 911: 330})

    def test_station_residue_map(self):
        for seat in SEATS:
            expected = {1: (311, "Alpha"), 2: (611, "Center"),
                        0: (911, "Omega")}[seat.seat_number % 3]
            self.assertEqual((seat.station, seat.station_name), expected)

    def test_gates_carry_no_codon(self):
        for seat in GATES:
            self.assertIsNone(seat.codon_number)
            self.assertIsNone(seat.base_codon)
            self.assertIsNone(seat.dressed_codon)
            self.assertIsNone(seat.amino_acid)


class TestStatusAndGlagolitic(unittest.TestCase):
    """DOCTRINE: 825 BUILT / 165 BOUNDARY reproduced by the desk-seated
    position-mod-6 rule (constructed tier); Glagolitic pair definition
    NOT-SEATED, flagged nowhere, counted everywhere.
    MECHANISM: exact recounts, per-register uniformity."""

    def test_built_boundary_counts(self):
        statuses = Counter(s.status for s in SEATS)
        self.assertEqual(statuses["BUILT"], 825)
        self.assertEqual(statuses["BOUNDARY"], 165)
        self.assertEqual(825 + 165, 990)
        for register in range(1, 16):
            block = [s for s in SEATS if s.register == register]
            self.assertEqual(
                sum(1 for s in block if s.status == "BOUNDARY"), 11)
            self.assertEqual(
                sum(1 for s in block if s.status == "BUILT"), 55)

    def test_boundary_rule_coordinates(self):
        for seat in SEATS:
            expected = ("BOUNDARY" if seat.position_in_register % 6 == 0
                        else "BUILT")
            self.assertEqual(seat.status, expected)

    def test_glagolitic_not_seated(self):
        flags = Counter(s.glagolitic_pair_flag for s in SEATS)
        self.assertEqual(flags, Counter({"NOT-SEATED": 990}))


class TestReserve(unittest.TestCase):
    """DOCTRINE: full dress 1111 held reserve; seating it adds 64 codons
    + 2 gates = 1027 codons, 1056 seats. It is not in the 990 ledger.
    MECHANISM: expansion built and recounted; ledger untouched."""

    def test_reserve_expansion(self):
        reserve = engine.expand_reserve(SEATS)
        self.assertEqual(len(reserve), 66)
        self.assertEqual(reserve[0].seat_id, "S-991")
        self.assertEqual(reserve[-1].seat_id, "S-1056")
        self.assertTrue(all(s.register == 16 for s in reserve))
        self.assertTrue(all(s.register_pattern == "1111" for s in reserve))
        reserve_codons = [s for s in reserve if s.codon_number is not None]
        reserve_gates = [s for s in reserve if s.kind == "gate"]
        self.assertEqual(len(reserve_codons), 64)
        self.assertEqual(len(reserve_gates), 2)
        self.assertEqual(963 + len(reserve_codons), 1027)
        self.assertEqual(990 + len(reserve), 1056)
        self.assertEqual([s.codon_number for s in reserve_codons],
                         list(range(964, 1028)))
        # Full dress: every codon primed at all positions, crowned.
        for seat in reserve_codons:
            self.assertEqual(seat.dressed_codon.count(PRIME), 3)
            self.assertTrue(seat.dressed_codon.endswith(CROWN))

    def test_reserve_not_in_ledger(self):
        self.assertTrue(all(s.register <= 15 for s in SEATS))
        self.assertTrue(all(s.register_pattern != "1111" for s in SEATS))


class TestExport(unittest.TestCase):
    """DOCTRINE: the ledger travels with its reasoning and honest seats.
    MECHANISM: JSON round-trip; counts and NOT-SEATED fields present."""

    def test_ledger_document(self):
        document = engine.ledger_document(SEATS)
        self.assertEqual(len(document["seats"]), 990)
        self.assertEqual(document["counts"]["codons"], 963)
        self.assertEqual(document["counts"]["gates"], 27)
        self.assertEqual(document["counts"]["codons_by_station"],
                         {"311": 315, "611": 330, "911": 318})
        self.assertIn("glagolitic_pairs", document["not_seated"])
        final = document["seats"][-1]
        self.assertEqual(final["seat_id"], "S-990")
        self.assertEqual(final["codon_number"], 963)
        self.assertEqual(final["base_codon"], "UGA")
        # Round-trips through JSON without loss of the seat count.
        reparsed = json.loads(json.dumps(document, ensure_ascii=False))
        self.assertEqual(len(reparsed["seats"]), 990)


if __name__ == "__main__":
    unittest.main(verbosity=2)

# =============================================================================
# COLOPHON
# =============================================================================
# Generated at the desk 2026-12-22 from the founder's plate spec of the same
# day. Authorship attributed exclusively to Johnathan 'Qasparr' Monroe,
# ARR, All Rights Reserved, Without Prejudice.
# Method of Science. Aim of Religion.
# 93 -- Live, Love, and let Love, Live.
# =============================================================================
