#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
#  TEST_DRIVERS.PY — SLICE D DRIVER BATTERY (963×990)
#  "Method of Science, Aim of Religion." — 93
#  XXII day of December, Dies Martis, Anno V:xii e.n. (2026 e.v.)
#  Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
#  (Greek, -ARR, All Rights Reserved, Without Prejudice).
#  All Rights Reserved without Prejudice.
#  Under the Authority of the Living Man, standing in his Reservation.
#  Binding: EE-ARR-FR 1.2 (Source-Available, NOT Open-Source).
#
#  MECHANISM: every claim in the driver headers is recomputed
#  here against the ledger of record, the house ABC round-trip,
#  the Lex cmap files and the policy/chain law. Exact tolerances.
#  Run: python3 -m pytest drivers/test_drivers.py -q
#       or python3 drivers/test_drivers.py  (unittest main)
# ═══════════════════════════════════════════════════════════════════

import copy
import json
import struct
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from drivers import COURT, court, policy_census          # noqa: E402
from drivers.policy import (GateRefusal, MeasurementChain,  # noqa: E402
                            REGISTER_FILE, default_registry,
                            digest_bytes, register_seat, request_op)
from drivers import platform_driver as plat              # noqa: E402
from drivers import export_drivers as exp                # noqa: E402
from drivers import glyph_driver as gly                  # noqa: E402
from drivers import audio_driver as aud                  # noqa: E402

LEDGER = exp.load_ledger()
SEATS = LEDGER["seats"]


class TestPolicyCore(unittest.TestCase):
    """Firmware centre: allowlist, register file, chain, registry."""

    def test_allowlist_allowed_and_refused(self):
        self.assertEqual(request_op("export_midi")["tier"], "REWRITTEN")
        self.assertEqual(request_op("export_abc")["tier"], "REUSED")
        for op in ("seat_reserve_register", "assign_glagolitic_pair",
                   "hardware_direct", "invent_pitch_doctrine",
                   "no_such_op"):
            with self.assertRaises(GateRefusal) as ctx:
                request_op(op)
            self.assertTrue(ctx.exception.reasoning)
            self.assertTrue(ctx.exception.proof)
            self.assertTrue(ctx.exception.lift)

    def test_policy_census(self):
        c = policy_census()
        self.assertEqual(c["ops"], 12)
        self.assertEqual(c["allowed"], 8)
        self.assertEqual(c["refused"], 4)

    def test_register_file_seated(self):
        self.assertEqual(len(REGISTER_FILE), 15)
        self.assertEqual(REGISTER_FILE[0].pattern, "0000")
        self.assertEqual(REGISTER_FILE[14].pattern, "1110")
        self.assertEqual(REGISTER_FILE[14].first_seat, 925)
        self.assertEqual(REGISTER_FILE[14].last_seat, 990)
        self.assertEqual([r.register for r in REGISTER_FILE if r.crown],
                         [13, 14, 15])
        channels = [r.midi_channel for r in REGISTER_FILE]
        self.assertEqual(len(set(channels)), 15)
        self.assertNotIn(9, channels)          # GM drum channel skipped

    def test_register_seat_fail_closed(self):
        self.assertEqual(register_seat(15).pattern, "1110")
        for bad in (0, 17, -1, "3", None, True):
            with self.assertRaises(GateRefusal):
                register_seat(bad)
        with self.assertRaises(GateRefusal) as ctx:   # reserve R16
            register_seat(16)
        self.assertIn("1111", ctx.exception.reasoning
                      + ctx.exception.proof)

    def test_chain_extend_verify_tamper(self):
        chain = MeasurementChain()
        entry = chain.measure_artifact("export_csv", b"abc")
        self.assertEqual(entry["digest"], digest_bytes(b"abc"))
        chain.measure_artifact("export_json", b"def")
        self.assertTrue(chain.verify())
        exported = chain.export()
        self.assertTrue(MeasurementChain.import_(exported).verify())
        tampered = copy.deepcopy(exported)
        tampered["entries"][0]["label"] = "export_midi"
        with self.assertRaises(GateRefusal):
            MeasurementChain.import_(tampered)
        with self.assertRaises(GateRefusal):   # refused op, no entry
            chain.measure_artifact("hardware_direct", b"x")
        self.assertEqual(len(chain.entries), 2)
        with self.assertRaises(GateRefusal):
            chain.extend("", digest_bytes(b"x"))
        with self.assertRaises(GateRefusal):
            chain.extend("export_csv", "not-a-digest")

    def test_driver_registry_allowlist(self):
        reg = default_registry()
        for seat in ("platform", "export", "glyph", "audio"):
            self.assertEqual(reg.require(seat)["status"], "SEATED")
        with self.assertRaises(GateRefusal):
            reg.register("export", "drivers.other")       # duplicate
        with self.assertRaises(GateRefusal):
            reg.register("hardware", "drivers.hw")        # not allowlisted
        with self.assertRaises(GateRefusal):
            reg.register("audio", "x", registers=[16])    # reserve
        reg.retire("audio")
        self.assertEqual(reg.drivers["audio"]["status"], "RETIRED")
        with self.assertRaises(GateRefusal):
            reg.require("audio")


class TestPlatformDriver(unittest.TestCase):
    def test_detect_shape(self):
        t = plat.detect()
        self.assertIn(t["arch"], ("x86_64", "arm64", "armv7", "armv6",
                                  "x86", t["machine_raw"].lower()))
        self.assertIn(t["os_family"],
                      ("windows", "posix", "android", "android-termux"))
        self.assertTrue(t["capabilities"]["stdlib_drivers"]["present"])
        for seat in t["capabilities"].values():
            self.assertTrue(seat["evidence"])
            self.assertTrue(seat["lift"])

    def test_require_fail_closed(self):
        t = plat.detect()
        self.assertTrue(plat.require("stdlib_drivers", t)["present"])
        with self.assertRaises(GateRefusal):
            plat.require("no_such_capability", t)
        absent = copy.deepcopy(t)
        absent["capabilities"]["stdlib_drivers"]["present"] = False
        with self.assertRaises(GateRefusal):
            plat.require("stdlib_drivers", absent)

    def test_house_workspace_found_here(self):
        # On the house machine the reuse seats must prove present;
        # elsewhere this prints ABSENT honestly instead of failing
        # the instrument — so assert consistency, not presence.
        t = plat.detect()
        ws = plat.house_workspace()
        self.assertEqual(bool(ws), bool(t["house_workspace"]))
        if ws:
            self.assertTrue(
                t["capabilities"]["abc_writer_reuse"]["present"])


class TestExportDrivers(unittest.TestCase):
    def test_ledger_counts_exact(self):
        counts = exp.validate_ledger(LEDGER)
        self.assertEqual(counts, {"seats": 990, "codons": 963,
                                  "gates": 27, "registers": 15,
                                  "seats_per_register": 66})

    def test_ledger_parting_refuses(self):
        bad = copy.deepcopy(LEDGER)
        bad["seats"][0]["register_pattern"] = "1110"
        with self.assertRaises(GateRefusal):
            exp.validate_ledger(bad)
        bad2 = copy.deepcopy(LEDGER)
        bad2["seats"] = bad2["seats"][:-1]
        with self.assertRaises(GateRefusal):
            exp.validate_ledger(bad2)

    def test_json_csv_exports_chained(self):
        chain = MeasurementChain()
        j = exp.export_json(LEDGER, chain=chain)
        doc = json.loads(j.text)
        self.assertEqual(len(doc["seats"]), 990)
        self.assertIn("Qasparr", doc["authorship"])
        c = exp.export_csv(LEDGER, chain=chain)
        lines = c.text.splitlines()
        self.assertEqual(len(lines), 991)       # header + 990
        self.assertTrue(lines[0].startswith("seat_id,seat_number,"))
        self.assertIn("S-990", lines[-1])
        self.assertNotIn("\r", c.text)          # LF on every platform
        self.assertTrue(chain.verify())
        self.assertEqual([e["label"] for e in chain.entries],
                         ["export_json", "export_csv"])
        # deterministic: same ledger, same digest
        self.assertEqual(exp.export_csv(LEDGER).digest, c.digest)

    def test_codon_value_and_pitch_convention(self):
        self.assertEqual(exp.codon_value("UUU"), 0)     # Bank seat 1
        self.assertEqual(exp.codon_value("AUG"), 35)    # Bank seat 36
        self.assertEqual(exp.codon_value("GGG"), 63)    # Bank seat 64
        gate = next(s for s in SEATS if s["kind"] == "gate")
        self.assertIsNone(exp.seat_pitch(gate))         # gate rests
        crown = SEATS[-1]
        self.assertTrue(crown["is_crown_stop"])
        self.assertEqual(exp.seat_pitch(crown),
                         36 + exp.codon_value("UGA"))
        self.assertEqual(exp.seat_velocity(crown), 104)
        with self.assertRaises(GateRefusal):
            exp.seat_pitch(crown, pitch_map=lambda s: 200)

    def test_abc_reused_round_trip(self):
        result = exp.export_abc(LEDGER)
        self.assertEqual(result.tier, "REUSED")
        self.assertIn("M:66/8", result.text)
        # Re-parse with the house parser: 990 events, 963 notes,
        # 27 rests, pitches identical to the driver convention.
        ws = plat.house_workspace()
        sys.path.insert(0, str(ws / "resonance"))
        from resonance.abc.parser import parse_abc
        tune = parse_abc(result.text)
        self.assertEqual(len(tune.events), 990)
        notes = [e for e in tune.events if e.kind == "note"]
        rests = [e for e in tune.events if e.kind == "rest"]
        self.assertEqual((len(notes), len(rests)), (963, 27))
        expected = [exp.seat_pitch(s) for s in
                    sorted(SEATS, key=lambda s: s["seat_number"])
                    if exp.seat_pitch(s) is not None]
        self.assertEqual([e.midi for e in notes], expected)

    def test_midi_rewritten_structure(self):
        result = exp.export_midi(LEDGER)
        self.assertEqual(result.tier, "REWRITTEN")
        data = result.artifact
        self.assertEqual(data[:4], b"MThd")
        _len, fmt, ntrks, division = struct.unpack_from(">IHHH", data, 4)
        self.assertEqual((fmt, ntrks, division), (1, 16, 480))
        self.assertEqual(data.count(b"MTrk"), 16)   # conductor + R1..R15
        # 963 note-ons across register tracks; no drum channel 9.
        note_ons = sum(1 for i in range(len(data) - 2)
                       if 0x90 <= data[i] <= 0x9F
                       and data[i + 2] not in (0,))
        # (byte-scan is a floor check; exact count via track parse)
        self.assertGreaterEqual(note_ons, 963)
        self.assertNotIn(bytes([0x99]), _status_bytes(data))
        # deterministic bytes
        self.assertEqual(exp.export_midi(LEDGER).digest, result.digest)


def _status_bytes(data: bytes) -> set:
    """MIDI status bytes present (coarse scan for channel check)."""
    return {bytes([b]) for b in data if 0x80 <= b <= 0xEF}


class TestGlyphDriver(unittest.TestCase):
    def test_dress_undress_final_seat(self):
        dressed = gly.dress("UGA", "1110")
        self.assertEqual(dressed, "U\u2032G\u2032A\u00b0")
        self.assertEqual(gly.undress(dressed), ("UGA", "1110"))
        self.assertEqual(gly.dress("AUG", "0000"), "AUG")
        with self.assertRaises(GateRefusal):
            gly.dress("UGA", "1111")            # reserve refused
        with self.assertRaises(GateRefusal):
            gly.undress("U'G'A\u00b0")          # ASCII prime refuses

    def test_all_ledger_seats_validate_dress(self):
        for seat in SEATS:
            self.assertTrue(gly.validate_seat_dress(seat))

    def test_glagolitic_block_and_values(self):
        block = gly.glagolitic_block()
        self.assertEqual(block["assigned_count"]
                         + len(block["unassigned"]), 96)
        self.assertEqual(gly.glagolitic_value("\u2c00"), 1)    # Ⰰ
        self.assertEqual(gly.glagolitic_value("\u2c1d"), 1000)  # Ⱍ
        self.assertEqual(gly.glagolitic_letter_for_value(700),
                         "\u2c19")                              # Ⱉ
        with self.assertRaises(GateRefusal):
            gly.assign_glagolitic_pair(SEATS[0], "\u2c00")

    def test_lex_coverage_measured(self):
        chain = gly.fallback_chain()
        self.assertEqual(chain["chain"],
                         ["LexStellarrvm-Glagolitic",
                          "LexStellarrvm-Sans"])
        glag = chain["coverage"]["glagolitic"]
        sans = chain["coverage"]["sans"]
        # Measured faces: Glagolitic face carries 94 of 96 block
        # codepoints (caudate chrivi pair missing, named), neither
        # dress mark; Sans the converse.
        self.assertEqual(chain["block_assigned"], 96)
        self.assertEqual(glag["glagolitic_in_block"], 94)
        self.assertEqual(
            [m["codepoint"] for m in chain["glagolitic_missing_from_lex"]],
            ["0x2c2f", "0x2c5f"])
        self.assertFalse(glag["prime_u2032"])
        self.assertFalse(glag["crown_u00b0"])
        self.assertTrue(sans["prime_u2032"])
        self.assertTrue(sans["crown_u00b0"])
        self.assertEqual(sans["glagolitic_in_block"], 0)


class TestAudioDriver(unittest.TestCase):
    def test_unknown_bed_and_sonify_refuse(self):
        with self.assertRaises(GateRefusal):
            aud.render_bed("invented", "/tmp/never.wav")
        with self.assertRaises(GateRefusal):
            aud.sonify_seats(SEATS)

    def test_render_crown_bed_reused(self):
        # Short render through the real house bed (REUSED seat).
        # Skips honestly where numpy/house absent — the gate
        # refusal itself is the cross-platform behaviour there.
        t = plat.detect()
        if not t["capabilities"]["audio_bed_reuse"]["present"]:
            with self.assertRaises(GateRefusal):
                aud.render_bed("crown", "/tmp/never.wav", duration=0.1)
            return
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "crown.wav"
            chain = MeasurementChain()
            record = aud.render_bed("crown", out, duration=0.25,
                                    chain=chain)
            self.assertEqual(record["tier"], "REUSED")
            self.assertTrue(out.is_file() and out.stat().st_size > 44)
            self.assertEqual(record["digest"],
                             digest_bytes(out.read_bytes()))
            self.assertTrue(chain.verify())


class TestCourt(unittest.TestCase):
    def test_court_rows_complete_and_marked(self):
        verdicts = {"BUILT-REUSED", "BUILT-REWRITTEN", "BUILT-NEW",
                    "NOT-SEATED"}
        for row in COURT:
            self.assertIn(row["verdict"], verdicts)
            for key in ("seat", "reasoning", "proof", "lift"):
                self.assertTrue(row[key], f"{row['seat']}: empty {key}")
        census = court()["census"]
        self.assertEqual(sum(census.values()), len(COURT))
        # Honesty check: both reuse and rewrite actually present,
        # boundary seats printed, not vanished.
        self.assertGreaterEqual(census["BUILT-REUSED"], 3)
        self.assertGreaterEqual(census["BUILT-REWRITTEN"], 3)
        self.assertGreaterEqual(census["NOT-SEATED"], 3)


if __name__ == "__main__":
    unittest.main(verbosity=2)
