#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93 93/93

TESTS OF THE STATIONS & TUNING -- Slice B, 963 x 990.
A Scientific Illuminist court for stations_tuning.py: every spec
claim recomputed by an independent road where one exists.

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
XXII day of December, Dies Martis, Sol in Capricorn,
Anno V:xii e.n. (2026 e.v.)
Classification: Enterprise - Educational - Research & Development
Method of Science, Aim of Religion.
Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
Rights Reserved, Without Prejudice. Right of claim hereby reserved
and coined under the authority of the Living Man.
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.

FULL INQUIRY: Who -- the desk, courting the Founder spec of
2026-12-22. What -- 990 seats, 3 stations, 27 gates, 963 codons,
Fib mod 9 tones folded by sqrt(2). Where -- beside the instrument.
When -- 2026-12-22. Why -- a claim without a falsifying test is a
CLAIM, not a finding (house law 2026-12-14); these tests are the
killing evidence, kept loaded. How -- unittest, stdlib only,
independent recomputation (naive Fibonacci vs fast doubling, direct
counters vs audit counters, JSON/ABC read back from disk).

MECHANISM / DOCTRINE: Inputs -- the instrument's public functions
and its written outputs. Processes -- assert exact integers for
counts, tight tolerances for frequencies/cents. Outputs -- pass/
fail per claim. Tolerances -- counts exact; Hz to 1e-9 relative
where algebra is exact, 0.005 where the spec prints 2 decimals.
DOCTRINE: the tests court the instrument, not the Founder; where a
seat is CONSTRUCTED (Crown placement, index mapping, first-entry
fold) the test pins the seated rule so a silent drift fails loud,
and the header of stations_tuning.py prints the pen's road to
reseat it.

93 -- Live, Love, and let Love, Live.
"""

import json
import math
import unittest
from collections import Counter
from pathlib import Path

import stations_tuning as st

HERE = Path(__file__).resolve().parent


def naive_fib_mod9(n):
    """Independent road: plain recurrence, no fast doubling.

    MECHANISM: iterate F(0)=0, F(1)=1 up to n, reducing mod 9 each
    step. DOCTRINE: two roads to the same residue, or neither is
    trusted -- the zero-point method applied to code.
    """
    a, b = 0, 1
    for _ in range(n):
        a, b = b, (a + b) % 9
    return a


class TestStations(unittest.TestCase):
    """The turn: residues, counts, the Mirror's zero gates."""

    def test_station_residue_map(self):
        # Reasoning: openings 1 mod 3 -> 311, closings 0 -> 911,
        # remainder 2 -> Mirror 611 (header section I).
        self.assertEqual(st.station_of(1)["station"], 311)
        self.assertEqual(st.station_of(2)["station"], 611)
        self.assertEqual(st.station_of(3)["station"], 911)
        self.assertEqual(st.station_of(990)["station"], 911)
        self.assertEqual(st.station_of(1)["name"], "SAY")
        self.assertEqual(st.station_of(2)["name"], "SEE")
        self.assertEqual(st.station_of(3)["name"], "FEEL")

    def test_330_seats_each(self):
        counts = Counter(st.station_of(s)["station"] for s in range(1, 991))
        self.assertEqual(counts, Counter({311: 330, 611: 330, 911: 330}))

    def test_registers_15_of_66(self):
        self.assertEqual(st.REGISTERS, 15)
        self.assertEqual(st.register_of(1), 1)
        self.assertEqual(st.register_of(66), 1)
        self.assertEqual(st.register_of(67), 2)
        self.assertEqual(st.register_of(990), 15)


class TestGates(unittest.TestCase):
    """27 gates: 15 Alpha on 311, 12 Omega on 911, 3 Crown Stops."""

    def test_gate_counts_and_kinds(self):
        kinds = Counter(st.kind_of(s) for s in range(1, 991))
        self.assertEqual(kinds["alpha_gate"], 15)
        self.assertEqual(kinds["omega_gate"], 12)
        self.assertEqual(kinds["crown_stop"], 3)
        self.assertEqual(kinds["codon"], 960)
        self.assertEqual(kinds["alpha_gate"] + kinds["omega_gate"], 27)

    def test_alpha_always_311_omega_always_911(self):
        # The spec's because-clause, seat by seat: 66 = 0 (mod 3).
        for s in range(1, 991):
            kind = st.kind_of(s)
            if kind == "alpha_gate":
                self.assertEqual(s % 3, 1)
                self.assertEqual(st.station_of(s)["station"], 311)
            if kind in ("omega_gate", "crown_stop"):
                self.assertEqual(s % 3, 0)
                self.assertEqual(st.station_of(s)["station"], 911)

    def test_gate_seat_positions(self):
        alpha = [s for s in range(1, 991) if st.kind_of(s) == "alpha_gate"]
        omega = [s for s in range(1, 991) if st.kind_of(s) == "omega_gate"]
        stops = [s for s in range(1, 991) if st.kind_of(s) == "crown_stop"]
        self.assertEqual(alpha, [66 * r + 1 for r in range(15)])
        self.assertEqual(omega, [66 * (r + 1) for r in range(12)])
        self.assertEqual(stops, [858, 924, 990])

    def test_codons_by_station_315_330_318(self):
        codons = Counter(
            st.station_of(s)["station"]
            for s in range(1, 991)
            if st.kind_of(s) in ("codon", "crown_stop")
        )
        self.assertEqual(codons, Counter({311: 315, 611: 330, 911: 318}))
        self.assertEqual(sum(codons.values()), 963)
        self.assertEqual(990 - 27, 963)

    def test_mirror_zero_gates(self):
        gates_at_611 = [
            s for s in range(1, 991)
            if st.station_of(s)["station"] == 611
            and st.kind_of(s) in ("alpha_gate", "omega_gate")
        ]
        self.assertEqual(gates_at_611, [])


class TestFibMod9(unittest.TestCase):
    """Pisano 24, distribution, station tone families, final seat."""

    def test_fast_doubling_matches_naive(self):
        for n in range(0, 991):
            self.assertEqual(st.fib_mod9(n), naive_fib_mod9(n), "n=%d" % n)

    def test_pisano_period_24(self):
        self.assertEqual(st.pisano_period_mod9(), 24)
        period = [st.fib_mod9(n) for n in range(24)]
        self.assertEqual(
            period,
            [0, 1, 1, 2, 3, 5, 8, 4, 3, 7, 1, 8,
             0, 8, 8, 7, 6, 4, 1, 5, 6, 2, 8, 1],
        )
        # Periodicity itself: F(n+24) = F(n) mod 9 across the seats.
        for n in range(0, 967):
            self.assertEqual(st.fib_mod9(n + 24), st.fib_mod9(n))

    def test_period_residue_counts(self):
        counts = Counter(st.fib_mod9(n) for n in range(24))
        self.assertEqual(counts[1], 5)
        self.assertEqual(counts[8], 5)
        for r in (0, 2, 3, 4, 5, 6, 7):
            self.assertEqual(counts[r], 2)

    def test_distribution_990_seats(self):
        dist = Counter(st.fib_mod9(s) for s in range(1, 991))
        self.assertEqual(
            dist,
            Counter({0: 82, 1: 207, 2: 83, 3: 83, 4: 82,
                     5: 83, 6: 82, 7: 82, 8: 206}),
        )
        self.assertEqual(sum(dist.values()), 990)

    def test_station_tone_families(self):
        # Phase lock: period 24 divisible by 3, so station restricts
        # residue. 311/611 never sound 0,2,7; 911 sounds only 0,1,2,7,8.
        fam = {}
        for station in (311, 611, 911):
            fam[station] = sorted({
                st.fib_mod9(s) for s in range(1, 991)
                if st.station_of(s)["station"] == station
            })
        self.assertEqual(fam[311], [1, 3, 4, 5, 6, 8])
        self.assertEqual(fam[611], [1, 3, 4, 5, 6, 8])
        self.assertEqual(fam[911], [0, 1, 2, 7, 8])

    def test_fib_990_selects_crown(self):
        self.assertEqual(990 % 24, 6)
        self.assertEqual(st.fib_mod9(990), 8)
        self.assertEqual(st.SOLFEGGIO_HZ[st.fib_mod9(990)], 963)


class TestFold(unittest.TestCase):
    """sqrt(2) fold into [432,864), Crown 680.94, cents vs 432."""

    # (residue, raw, k, folded 2dp, cents 2dp) -- measured table,
    # header section IV; pinned so drift fails loud.
    TABLE = [
        (0, 174, +3, 492.15, 225.67),
        (1, 285, +2, 570.00, 479.92),
        (2, 396, +1, 560.03, 449.36),
        (3, 417, +1, 589.73, 538.82),
        (4, 528, 0, 528.00, 347.41),
        (5, 639, 0, 639.00, 677.74),
        (6, 741, 0, 741.00, 934.13),
        (7, 852, 0, 852.00, 1175.79),
        (8, 963, -1, 680.94, 787.81),
    ]

    def test_folded_table(self):
        for residue, raw, k, folded_2dp, cents_2dp in self.TABLE:
            self.assertEqual(st.SOLFEGGIO_HZ[residue], raw)
            folded, got_k = st.fold_sqrt2(raw)
            self.assertEqual(got_k, k, "raw=%d" % raw)
            self.assertAlmostEqual(folded, folded_2dp, delta=0.005)
            self.assertAlmostEqual(st.cents_vs_432(folded), cents_2dp,
                                   delta=0.005)
            self.assertTrue(432.0 <= folded < 864.0)
            # Algebra exact: folded = raw * sqrt(2)^k.
            self.assertAlmostEqual(
                folded, raw * (math.sqrt(2.0) ** k), delta=1e-9)

    def test_crown_fold_exact(self):
        folded, k = st.fold_sqrt2(963)
        self.assertEqual(k, -1)
        self.assertAlmostEqual(folded, 963 / math.sqrt(2.0), delta=1e-12)
        self.assertEqual(round(folded, 2), 680.94)

    def test_285_folds_by_exact_octave(self):
        # (sqrt(2))^2 = 2: the one fold with no irrational residue.
        folded, k = st.fold_sqrt2(285)
        self.assertEqual(k, 2)
        self.assertAlmostEqual(folded, 570.0, delta=1e-9)

    def test_tritone_twin_also_in_octave(self):
        # The two-valued coordinate, printed not hidden: every twin
        # also stands in [432,864), a tritone (600 cents) from its
        # folded partner modulo the octave.
        for raw in st.SOLFEGGIO_HZ:
            folded, _ = st.fold_sqrt2(raw)
            twin = st.tritone_twin(folded)
            self.assertTrue(432.0 <= twin < 864.0)
            interval = abs(st.cents_vs_432(twin) - st.cents_vs_432(folded))
            self.assertAlmostEqual(interval, 600.0, delta=1e-6)

    def test_tritonal_bed_witness(self):
        # House context: 432 * sqrt(2) = 610.94, the 611 station,
        # exactly +600 cents -- the fold ladder's middle rung.
        self.assertAlmostEqual(432 * math.sqrt(2.0), 610.94, delta=0.005)
        self.assertAlmostEqual(
            st.cents_vs_432(432 * math.sqrt(2.0)), 600.0, delta=1e-9)


class TestFinalSeatAndOutputs(unittest.TestCase):
    """S-990 Crown Stop; JSON and ABC read back from disk."""

    def test_final_seat_record(self):
        row = st.seat_record(990)
        self.assertEqual(row["seat_id"], "S-990")
        self.assertEqual(row["station"], 911)
        self.assertEqual(row["station_name"], "FEEL")
        self.assertEqual(row["kind"], "crown_stop")
        self.assertTrue(row["is_codon"])
        self.assertEqual(row["fib_mod9_residue"], 8)
        self.assertEqual(row["raw_tone_hz"], 963)
        self.assertAlmostEqual(row["folded_hz"], 680.94, delta=0.005)

    def test_crown_stop_tones(self):
        # Office vs tone: only the final Stop sounds the Crown tone.
        tones = [(s, st.seat_record(s)["raw_tone_hz"])
                 for s in (858, 924, 990)]
        self.assertEqual(tones, [(858, 285), (924, 174), (990, 963)])

    def test_audit_verdicts_all_hold(self):
        data = st.audit()
        self.assertEqual(len(data["seats"]), 990)
        self.assertEqual(data["counts"]["total_codons"], 963)
        self.assertEqual(data["counts"]["total_gates"], 27)
        for v in data["verdicts"]:
            self.assertIn("HOLDS", v["verdict"], v["claim"])
            self.assertTrue(v["reasoning"])
            self.assertTrue(v["killing_evidence"])

    def test_json_on_disk(self):
        st.write_outputs()
        data = json.loads((HERE / "tuning990.json").read_text("utf-8"))
        self.assertEqual(len(data["seats"]), 990)
        self.assertEqual(data["final_seat"]["raw_tone_hz"], 963)
        self.assertEqual(data["fib_mod9"]["pisano_period"], 24)
        self.assertEqual(
            data["counts"]["codons_per_station"],
            {"311": 315, "611": 330, "911": 318},
        )

    def test_abc_on_disk(self):
        st.write_outputs()
        abc = (HERE / "arpeggio963.abc").read_text("utf-8")
        self.assertIn("X:1", abc)
        self.assertIn("X:2", abc)
        self.assertIn("680.94", abc)
        self.assertIn("S-990", abc)
        # Every seat labeled exactly once in tune 2.
        for seat in (1, 66, 67, 495, 858, 990):
            self.assertEqual(abc.count('"S-%03d ' % seat), 1)
        # Final labeled note is the Crown Stop at 680.94 Hz.
        tail = abc.rsplit('"S-990', 1)[1]
        self.assertIn("680.94Hz", tail)

    def test_invalid_seat_refused(self):
        # The gate with its proof: seats outside 1..990 are refused
        # by name, never silently wrapped.
        for bad in (0, 991, -1, "990"):
            with self.assertRaises(ValueError):
                st.seat_record(bad)


if __name__ == "__main__":
    unittest.main(verbosity=2)

# ======================================================================
# COLOPHON
# Generated 2026-12-22 by the desk on the Founder spec of the same day.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# Method of Science. Aim of Religion.
# 93 -- Live, Love, and let Love, Live.
# ======================================================================
