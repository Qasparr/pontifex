#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
#  TEST_PLATE_III.PY — ENUMERATED PROOFS, SLICE B REATTEMPT
#  "Method of Science, Aim of Religion." — 93
#  XXIII day of December, Dies Mercurii, Sol in Capricorno,
#  Anno V:xii e.n. (2026 e.v.)
#  Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
#  (Greek, -ARR, All Rights Reserved, Without Prejudice).
#  Scientific Illuminism: Enterprise • Educational • Research & Development.
#  All Rights Reserved without Prejudice.
#  Under the Authority of the Living Man, standing in his Reservation.
#  Binding: EE-ARR-FR 1.2 (Source-Available, NOT Open-Source).
#  Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR,
#  All Rights Reserved, Without Prejudice. Right of claim hereby
#  reserved and coined under the authority of the Living Man.
#  MECHANISM: every count enumerated over all 8192; plate seats
#  measured from the reseated file itself; C table compiled and
#  run against Python entire. Tolerances zero except the JPEG
#  snap seat, asserted as a floor with the exact seat asserted
#  NOT exact — dress never upgrades a lossy field.
# ═══════════════════════════════════════════════════════════════════
import hashlib
import os
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from plate_iii_house.register_full import (  # noqa: E402
    register_audit, register_row, index_to_colovr, colovr_to_index,
    index_to_256bit)
from plate_iii_house.colovr_ops import ops_audit, cube_to_index  # noqa: E402
from plate_iii_house.firmware_table import (  # noqa: E402
    table_audit, emit_c_header, build_table)
from plate_iii_house.plate_render import plate_render_128x64  # noqa: E402
from plate_iii_house.plate_verify import file_seat, _load_rgb, _score  # noqa: E402
from plate_iii_house.arsenal_lex import arsenal_entry  # noqa: E402

RESEATED = os.path.expanduser(
    "~/workspace/user/files/"
    "Meta_AI_MAGVS_Plate_III_Codons_Colovrs_RESEATED_"
    "20261223_100532_8_m60m.png")
COARSE_BOX = (164, 382, 1476, 1346)   # visual estimate, printed seat


class TestRegister(unittest.TestCase):
    def test_audit_entire(self):
        a = register_audit()
        self.assertEqual(a["distinct_colours"], 8192)
        self.assertEqual(a["distinct_codons"], 4096)
        self.assertEqual(a["gate_split"], [4096, 4096])
        self.assertEqual(a["layout_unique"], 8192)
        self.assertEqual((a["corner_tl"], a["corner_br"]),
                         ("#000000", "#FFFFFF"))
        self.assertEqual(a["colovr_roundtrip_failures"], 0)
        self.assertEqual(a["codon_roundtrip_failures"], 0)
        self.assertEqual(a["structured_unique"], 8192)
        self.assertEqual(a["fingerprint_unique"], 8192)
        self.assertEqual(a["colovr16_unique"], 8192)

    def test_row_seats(self):
        r0, rN = register_row(0), register_row(8191)
        self.assertEqual((r0["plate_row"], r0["plate_col"]), (0, 0))
        self.assertEqual((rN["plate_row"], rN["plate_col"]), (63, 127))
        self.assertEqual(rN["codon_6base_UCAG"], "GGGGGG")
        self.assertEqual(index_to_256bit(1, "sparse"), 1 << 243)
        with self.assertRaises(ValueError):
            colovr_to_index((1, 0, 0))       # off-grid refuses
        with self.assertRaises(ValueError):
            register_row(True)               # bool is not a seat


class TestOps(unittest.TestCase):
    def test_total_vs_partial(self):
        a = ops_audit()
        for k in ("invert_seated", "gate_toggle_seated",
                  "swap_rb_seated", "rotate_g5_seated"):
            self.assertEqual(a[k], 8192, k)
        self.assertEqual(a["invert_fixed_points"], 0)
        self.assertEqual(a["swap_rb_fixed_points"], 512)
        self.assertEqual(a["cube_roundtrip_failures"], 0)
        # Partiality counted, boundary named — never wrapped away.
        self.assertEqual(a["cube_reflect_seated"], [7986, 8156, 8184])
        self.assertEqual(a["cube_rotate_seated"], 8006)
        with self.assertRaises(ValueError):
            cube_to_index(0, 3, 10, 10, 10)  # past q=3 remainder


class TestFirmwareTable(unittest.TestCase):
    def test_audit(self):
        a = table_audit()
        self.assertEqual(a["table_bytes"], 65536)
        self.assertEqual(a["stratum_counts"], [2662, 2662, 2662, 206])
        self.assertTrue(a["colovr16_pad_bits_always_zero"])
        self.assertEqual(a["cell11_max"], 1330)

    def test_c_parity_entire(self):
        with tempfile.TemporaryDirectory() as d:
            hdr = os.path.join(d, "enclave_register_table.h")
            with open(hdr, "w") as fh:
                fh.write(emit_c_header())
            main = os.path.join(d, "main.c")
            with open(main, "w") as fh:
                fh.write(
                    '#include <stdio.h>\n'
                    '#include "enclave_register_table.h"\n'
                    'int main(void){for(int i=0;i<8192;i++){'
                    'const enclave_entry_t*e=&ENCLAVE_REGISTER_TABLE[i];'
                    'printf("%u %u %u %u %u\\n",e->seed13,e->cell11,'
                    'e->stratum2,e->intensity8,e->colovr16);}return 0;}\n')
            exe = os.path.join(d, "check")
            subprocess.run(["gcc", "-std=c11", "-Wall", "-Wextra",
                            "-Werror", main, "-o", exe],
                           check=True, capture_output=True, text=True)
            out = subprocess.run([exe], check=True,
                                 capture_output=True, text=True).stdout
        lines = out.strip().split("\n")
        self.assertEqual(len(lines), 8192)
        for line, e in zip(lines, build_table()):
            self.assertEqual(
                tuple(int(v) for v in line.split()),
                (e["seed13"], e["cell11"], e["stratum2"],
                 e["intensity8"], e["colovr16"]))


class TestPlates(unittest.TestCase):
    def test_exact_render(self):
        png = plate_render_128x64()
        self.assertEqual(png[:8], b"\x89PNG\r\n\x1a\n")
        self.assertEqual(png, plate_render_128x64())  # deterministic
        # Prior house plate seat: same formula, same bytes/hash.
        self.assertEqual(
            hashlib.sha256(png).hexdigest(),
            "d5539abecc3374c9b0b2bc6a268f526dae5aff68bbbbae400448"
            "4984bba75b83")

    def test_reseated_measured_not_believed(self):
        seat = file_seat(RESEATED)
        self.assertEqual(seat["format_by_magic"], "JPEG")  # .png name
        self.assertEqual(seat["bytes"], 475355)
        im = _load_rgb(RESEATED)
        self.assertEqual(im.size, (1638, 2048))
        s = _score(im, COARSE_BOX)
        self.assertEqual(s["distinct_sampled"], 8192)
        self.assertLess(s["exact_cells"], 8192)     # lossy, not exact
        self.assertGreaterEqual(s["snap_recovered"], 7000)
        self.assertLess(s["mean_abs_error"], 5.0)


class TestArsenal(unittest.TestCase):
    def test_entry_hashes_true_and_absent_refused(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "plate.png")
            plate_render_128x64(p)
            e = arsenal_entry({"plate.png": (p, "exact field")})
            self.assertEqual(e["files"]["plate.png"]["format_by_magic"],
                             "PNG")
            self.assertIn("FAILS", e["dispositions"][0]["verdict"])
            with self.assertRaises(FileNotFoundError):
                arsenal_entry({"ghost.png": (p + ".nope", "absent")})


if __name__ == "__main__":
    unittest.main(verbosity=2)

# Colophon: Slice B 2026-12-23. Method of Science. Aim of Religion.
# 93 — Live, Love, and let Love, Live.
