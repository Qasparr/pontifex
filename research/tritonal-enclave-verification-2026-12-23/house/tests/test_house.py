#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
#  TEST_HOUSE.PY — THE COURT: EVERY SEAT MEASURED, EVERY GATE HIT
#  Tritonal Enclave, house redo (Slice C), 2026-12-23.
#  "Method of Science, Aim of Religion." — 93
#  Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
#  (Greek, -ARR, All Rights Reserved, Without Prejudice).
#  All Rights Reserved without Prejudice.
#  Under the Authority of the Living Man, standing in his Reservation.
#  Binding: EE-ARR-FR 1.2 (Source-Available, NOT Open-Source).
#  MECHANISM: unittest (pytest not seated on this host; the
#  suite is pytest-collectable unchanged). Exhaustive where the
#  domain is small (8192 register, cube map, overlay, bins),
#  sampled where it is not (2^64 words), adversarial at every
#  validator the sealed form left open.
# ═══════════════════════════════════════════════════════════════════

import math
import os
import random
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from tritonal_enclave_house import (  # noqa: E402
    Channel, GateRefusal, MeasurementChain, Scalar, Vector,
    all_tones_hz, anchor_toggle, assert_flash_target_allowed,
    assert_hardware_claim_measured, assert_qira_value_allowed,
    bases32, bases32_to_word, bin_of_seed, cube_address,
    cube_to_index, decode, decode_flow192, decode_frame,
    decode_packed64, encode, encode_flow192, encode_frame,
    encode_packed64, exact_tone, generate_cube_map,
    generate_register8192, index_to_cube, integration_record,
    pack_manifest, panel_tone_matrix_exact,
    panel_tone_matrix_hz_rounded, rank_one_residual, reflect_axis,
    register_bin, register_counts, rgba16, rgba16_to_word,
    rotate_axes, seated_domain_counts, seed_from_overlay,
    seed_overlay, signed, tone_exact_hz, transpose,
    unpack_manifest)
from tritonal_enclave_house.firmware import crc16_ccitt_false  # noqa


class TestWord64(unittest.TestCase):
    def test_round_trip_sampled(self):
        rng = random.Random(93)
        for _ in range(2000):
            anchor = rng.randrange(2)
            slots = [(rng.randrange(8192), rng.randrange(256))
                     for _ in range(3)]
            self.assertEqual(decode(encode(anchor, slots)),
                             (anchor, slots))

    def test_known_word(self):
        # anchor 1, slots at extremes: bits by hand.
        word = encode(1, [(8191, 255), (0, 0), (4096, 128)])
        self.assertEqual(word >> 63, 1)
        self.assertEqual(decode(word),
                         (1, [(8191, 255), (0, 0), (4096, 128)]))

    def test_bases_and_rgba_round_trip(self):
        rng = random.Random(77)
        for _ in range(500):
            word = rng.randrange(2 ** 64)
            self.assertEqual(bases32_to_word(bases32(word)), word)
            self.assertEqual(rgba16_to_word(rgba16(word)), word)
            self.assertEqual(len(bases32(word)), 32)

    def test_aug_magic(self):
        self.assertTrue(bases32(encode(0, [(0, 0)] * 3))
                        .startswith("UU"))

    def test_refusals(self):
        for bad in [(2, [(0, 0)] * 3), (True, [(0, 0)] * 3),
                    (1.0, [(0, 0)] * 3), (0, [(0, 0)] * 2),
                    (0, [(8192, 0)] * 3), (0, [(0, 256)] * 3),
                    (0, [(-1, 0)] * 3), (0, "abc")]:
            with self.assertRaises(GateRefusal):
                encode(*bad)
        for bad_word in [-1, 2 ** 64, True, 1.5, "1"]:
            with self.assertRaises(GateRefusal):
                decode(bad_word)
            with self.assertRaises(GateRefusal):
                bases32(bad_word)
            with self.assertRaises(GateRefusal):
                rgba16(bad_word)

    def test_strict_anchor_consistency(self):
        encode(0, [(100, 1)] * 3, strict_anchor_consistency=True)
        with self.assertRaises(GateRefusal):
            encode(0, [(4096, 1)] * 3,
                   strict_anchor_consistency=True)
        encode(0, [(4096, 1)] * 3)  # independence by default

    def test_bases_refuse_t(self):
        with self.assertRaises(GateRefusal):
            bases32_to_word("T" * 32)


class TestEnnFlow(unittest.TestCase):
    def test_flow_round_trip(self):
        frames = [(1, [(432, 255), (611, 192), (864, 255)]),
                  (0, [(0, 0), (8191, 255), (4096, 128)]),
                  (1, [(27, 27), (64, 64), (128, 128)])]
        words = encode_flow192(frames)
        self.assertEqual(len(words), 3)
        self.assertEqual(decode_flow192(words),
                         [(a, list(s)) for a, s in frames])
        self.assertEqual(decode_frame(encode_frame(*frames[0])),
                         (1, list(frames[0][1])))

    def test_packed64_round_trip(self):
        rng = random.Random(27)
        for _ in range(500):
            codes = [(rng.randrange(16), rng.randrange(4),
                      rng.randrange(2)) for _ in range(9)]
            anchor = rng.randrange(2)
            self.assertEqual(
                decode_packed64(encode_packed64(anchor, codes)),
                (anchor, codes))

    def test_refusals(self):
        with self.assertRaises(GateRefusal):
            encode_flow192([(0, [(0, 0)] * 3)] * 2)
        with self.assertRaises(GateRefusal):
            encode_packed64(0, [(16, 0, 0)] * 9)
        with self.assertRaises(GateRefusal):
            encode_packed64(0, [(0, 4, 0)] * 9)
        with self.assertRaises(GateRefusal):
            decode_packed64(-1)


class TestScalarVectorMatrix(unittest.TestCase):
    def test_scalar_scale(self):
        s = Scalar(432, 100)
        self.assertEqual(s.scale_intensity(2).intensity8, 200)
        self.assertEqual(s.scale_intensity(10).intensity8, 255)
        self.assertEqual(s.scale_intensity(0).intensity8, 0)
        with self.assertRaises(GateRefusal):
            s.scale_intensity(-1)
        with self.assertRaises(GateRefusal):
            s.scale_intensity(float("nan"))
        with self.assertRaises(GateRefusal):
            s.scale_intensity(float("inf"))
        with self.assertRaises(GateRefusal):
            s.scale_intensity_exact(10)
        with self.assertRaises(GateRefusal):
            Scalar(8192, 0)
        with self.assertRaises(GateRefusal):
            Scalar(True, 0)

    def test_vector_round_trip(self):
        v = Vector(1, (Scalar(432, 255), Scalar(611, 192),
                       Scalar(864, 255)))
        self.assertEqual(Vector.decode64(v.encode64()), v)
        with self.assertRaises(GateRefusal):
            Vector(0, ((432, 255),) * 3)

    def test_exact_tone_seats(self):
        self.assertEqual(exact_tone(0, 0, 0), 432.0)
        self.assertAlmostEqual(exact_tone(0, 0, 1),
                               432 * math.sqrt(2))
        self.assertEqual(exact_tone(0, 0, 2), 864.0)
        self.assertEqual(exact_tone(2, 2, 2), 432 * 1.5 ** 4 * 2)
        for bad in [(3, 0, 0), (-1, 0, 0), (0, 0, 3), (0, -1, 0)]:
            with self.assertRaises(GateRefusal):
                exact_tone(*bad)

    def test_rank_one_proven(self):
        for panel in range(3):
            matrix = panel_tone_matrix_exact(panel)
            scale = matrix[0][0] ** 2
            self.assertLess(rank_one_residual(matrix) / scale,
                            1e-12)
            rounded = panel_tone_matrix_hz_rounded(panel)
            self.assertEqual(rounded[0][0],
                             round(exact_tone(panel, 0, 0)))

    def test_transpose(self):
        self.assertEqual(transpose([[1, 2, 3], [4, 5, 6]]),
                         [[1, 4], [2, 5], [3, 6]])
        with self.assertRaises(GateRefusal):
            transpose([[1, 2], [3]])
        with self.assertRaises(GateRefusal):
            transpose([])


class TestCube11(unittest.TestCase):
    def test_exhaustive_round_trip(self):
        for i in range(8192):
            self.assertEqual(cube_to_index(*index_to_cube(i)), i)

    def test_strata_counts(self):
        counts = seated_domain_counts()
        self.assertEqual(counts["stratum_sizes_both_anchors"],
                         (2662, 2662, 2662, 206))
        self.assertEqual(counts["stratum_sizes_per_anchor"],
                         (1331, 1331, 1331, 103))
        # Partial operations: seated domain is a proper subset.
        self.assertLess(counts["reflect_axis0_seated"], 8192)
        self.assertLess(counts["rotate_axes_seated"], 8192)
        # Measured: every q=3 index fails reflect_axis0 (its
        # image cell exceeds 102), so seated = 8192 - 206 exact.
        self.assertEqual(counts["reflect_axis0_seated"], 7986)

    def test_signed_and_toggle(self):
        self.assertEqual(signed(0, 5, 10), (-5, 0, 5))
        for i in (0, 4095, 4096, 8191):
            self.assertEqual(anchor_toggle(anchor_toggle(i)), i)
            self.assertEqual(index_to_cube(anchor_toggle(i))[1:],
                             index_to_cube(i)[1:])

    def test_reflect_rotate_closed_on_full_strata(self):
        for i in range(3993):  # q in 0..2, anchor 0
            for axis in range(3):
                self.assertEqual(
                    reflect_axis(reflect_axis(i, axis), axis), i)
            j = rotate_axes(rotate_axes(rotate_axes(i)))
            self.assertEqual(j, i)

    def test_partial_refusal_named(self):
        # q=3, cell 0 -> reflect x to 10: cell 1210, unseated.
        i = cube_to_index(0, 3, 0, 0, 0)
        with self.assertRaises(GateRefusal) as ctx:
            reflect_axis(i, 0)
        self.assertIn("partial", str(ctx.exception))
        with self.assertRaises(GateRefusal):
            reflect_axis(0, 3)
        with self.assertRaises(GateRefusal):
            reflect_axis(0, -1)
        with self.assertRaises(GateRefusal):
            cube_to_index(0, 3, 10, 10, 10)


class TestHexagramTrifold(unittest.TestCase):
    def test_tones(self):
        tones = all_tones_hz()
        self.assertEqual(len(tones), 27)
        self.assertEqual(tones[0], 432.0)
        for p in range(3):
            for f in range(3):
                for s in range(3):
                    self.assertEqual(tone_exact_hz(p, f, s),
                                     exact_tone(p, f, s))
        with self.assertRaises(GateRefusal):
            tone_exact_hz(-1, 0, 0)   # sealed wrapped to 972
        with self.assertRaises(GateRefusal):
            tone_exact_hz(0, 0, -1)   # sealed wrapped to octave

    def test_overlay_exhaustive(self):
        for seed in range(8192):
            self.assertEqual(seed_from_overlay(*seed_overlay(seed)),
                             seed)
        with self.assertRaises(GateRefusal):
            seed_overlay(8192)

    def test_bins(self):
        covered = []
        for tone in range(1, 28):
            b, lo, hi = register_bin(tone)
            self.assertEqual(hi - lo, 302)
            covered.extend(range(lo, hi + 1))
        self.assertEqual(covered, list(range(8181)))
        self.assertIsNone(bin_of_seed(8181))
        self.assertIsNone(bin_of_seed(8191))
        self.assertEqual(bin_of_seed(0), 1)
        self.assertEqual(bin_of_seed(8180), 27)
        with self.assertRaises(GateRefusal):
            register_bin(28)


def _channels():
    return [Channel(i, i % 16, 1, 432 + i, i * 100, i % 4,
                    i % 2, 255 - i, i) for i in range(9)]


class TestFirmware(unittest.TestCase):
    def test_crc_check_value(self):
        self.assertEqual(crc16_ccitt_false(b"123456789"), 0x29B1)

    def test_manifest_round_trip(self):
        channels = _channels()
        data = pack_manifest(channels, 1)
        self.assertEqual(len(data), 96)
        back, anchor = unpack_manifest(data)
        self.assertEqual(anchor, 1)
        self.assertEqual(list(back), channels)
        # Order of supply does not matter; ids seat the order.
        shuffled = list(reversed(channels))
        self.assertEqual(pack_manifest(shuffled, 1), data)

    def test_every_bit_flip_refused(self):
        data = bytearray(pack_manifest(_channels(), 0))
        for byte in range(96):
            for bit in (0, 7):
                broken = bytearray(data)
                broken[byte] ^= 1 << bit
                with self.assertRaises(GateRefusal):
                    unpack_manifest(bytes(broken))

    def test_channel_refusals(self):
        with self.assertRaises(GateRefusal):
            Channel(9, 0, 1, 0, 0, 0, 0, 0, 0)
        with self.assertRaises(GateRefusal):
            Channel(0, 0, 1, 0, 1331, 0, 0, 0, 0)  # no such cell
        with self.assertRaises(GateRefusal):
            pack_manifest(_channels()[:8], 0)
        doubled = _channels()
        doubled[8] = doubled[0]
        with self.assertRaises(GateRefusal):
            pack_manifest(doubled, 0)
        with self.assertRaises(GateRefusal):
            unpack_manifest(b"\x00" * 95)

    def test_cube_address(self):
        self.assertEqual(cube_address(0), (0, 0, 0, 0, 0))
        self.assertEqual(cube_address(8191), index_to_cube(8191))

    def test_boundaries(self):
        with self.assertRaises(GateRefusal):
            assert_flash_target_allowed("SM-S166V")
        with self.assertRaises(GateRefusal):
            assert_flash_target_allowed("SM-A166V")
        self.assertEqual(assert_flash_target_allowed("SM-A166B"),
                         "SM-A166B")
        self.assertEqual(assert_qira_value_allowed("testnet"),
                         "testnet")
        with self.assertRaises(GateRefusal):
            assert_qira_value_allowed("real_value")
        with self.assertRaises(GateRefusal):
            assert_hardware_claim_measured("boots on device")
        self.assertEqual(
            assert_hardware_claim_measured("x", True), "x")


class TestRegisters(unittest.TestCase):
    def test_counts_proven(self):
        counts = register_counts()
        self.assertEqual(counts["register_rows"], 8192)
        self.assertTrue(counts["register_indices_exact"])
        self.assertEqual(counts["register_fingerprints_unique"],
                         8192)
        self.assertEqual(counts["gate_split"], (4096, 4096))
        self.assertEqual(counts["cube_map_rows"], 8192)
        self.assertEqual(counts["cube_strata_both_anchors"],
                         (2662, 2662, 2662, 206))
        self.assertEqual(counts["cube_addresses_unique"], 8192)

    def test_row_formulas(self):
        rows = generate_register8192()
        self.assertEqual(rows[0]["codon_6base_UCAG"], "UUUUUU")
        self.assertEqual(rows[0]["hex_color_sRGB8"], "#000000")
        self.assertEqual(rows[8191]["gate_bit"], 1)
        self.assertEqual(rows[8191]["R4"], 15)
        self.assertEqual(rows[8191]["G5"], 31)
        self.assertEqual(rows[8191]["hex_color_sRGB8"], "#FFFFFF")
        self.assertEqual(rows[13]["index_T13"], "10")
        self.assertEqual(rows[12]["index_T13"], "C")
        cube = generate_cube_map()
        self.assertEqual(cube[8191]["anchor13"], 1)
        self.assertEqual(cube[0]["x_signed"], -5)


class TestChainAndIntegration(unittest.TestCase):
    def test_measurement_chain(self):
        chain = MeasurementChain()
        chain.append({"seat": "a", "value": 432})
        chain.append({"seat": "b", "value": 611})
        self.assertTrue(chain.verify())
        self.assertEqual(len(chain), 2)
        chain._records[0][0]["value"] = 440  # tamper
        with self.assertRaises(GateRefusal):
            chain.verify()

    def test_integration_record(self):
        record = integration_record()
        self.assertTrue(record["tritonal_station"]["equal"])
        self.assertTrue(record["codon756"]["base_map_equal"])
        self.assertTrue(record["codon756"]["frame_equal"])
        self.assertTrue(record["codon756"]
                        ["aug_magic_matches_firmware"])
        self.assertTrue(record["seats_963_990"]
                        ["difference_equals_tones"])
        self.assertEqual(record["lex_coverage"]["faces"], 31)
        self.assertFalse(record["existing_house_modified"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
