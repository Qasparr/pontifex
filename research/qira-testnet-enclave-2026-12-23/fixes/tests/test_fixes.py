#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
#  TEST_FIXES.PY — EXHAUSTIVE WHERE THE DOMAIN ALLOWS
#  Tritonal Enclave fixes (Slice C), 2026-12-23. 93
#  Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
#  (Greek, -ARR, All Rights Reserved, Without Prejudice).
#  Scientific Illuminism: Enterprise • Educational • Research & Development.
#  All Rights Reserved without Prejudice.
#  Under the Authority of the Living Man, standing in his Reservation.
#  Binding: EE-ARR-FR 1.2 (Source-Available, NOT Open-Source).
#  Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR,
#  All Rights Reserved, Without Prejudice. Right of claim hereby
#  reserved and coined under the authority of the Living Man.
#  MECHANISM: enumeration over all 8192, pixel count on the raw
#  plate and the Plate III field crop, gcc compile + C/Python
#  manifest parity, gate refusals asserted with their lifts.
#  DOCTRINE: a fix that is not measured is a claim, not a seat.
#  FOUR-ELEMENT: Inputs built artifacts. Processes recompute.
#  Outputs pass/fail per seat. Tolerances zero.
# ═══════════════════════════════════════════════════════════════════
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import unittest

FIXES = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, FIXES)
from fixes_house import (binder_check, dns_validator, kon77_planner,  # noqa
                         register_plate as rp, resonantia_registry,
                         telemetry)


class TestRegisterPlate(unittest.TestCase):
    def test_audit_enumerated(self):
        a = rp.register_audit()
        self.assertEqual(a["distinct_colours"], 8192)
        self.assertEqual(a["distinct_codons"], 4096)
        self.assertEqual(a["gate_split"], [4096, 4096])
        self.assertEqual(a["corner_tl"], (0, 0, 0))
        self.assertEqual(a["corner_br"], (255, 255, 255))
        self.assertEqual(a["colovr_roundtrip_failures"], 0)
        self.assertEqual(a["codon_roundtrip_failures"], 0)

    def test_256bit_forms(self):
        for i in (0, 1, 432, 4096, 8191):
            self.assertEqual(rp.index_to_256bit(i) >> 243, i)
            s = rp.index_to_256bit(i, "structured")
            self.assertEqual(s >> 192, s & ((1 << 64) - 1))  # x4 blocks
            self.assertEqual((s >> (192 + 51)) & 8191, i)
            self.assertLess(rp.index_to_256bit(i, "fingerprint"), 1 << 256)
        with self.assertRaises(ValueError):
            rp.index_to_256bit(0, "bogus")
        with self.assertRaises(ValueError):
            rp.colovr_to_index((1, 0, 0))       # off-grid refuses
        with self.assertRaises(ValueError):
            rp.codon_to_index("UUUUUT")         # T is not UCAG seat

    def test_raw_plate_pixels(self):
        from PIL import Image
        import io
        png = rp.plate_render_128x64()
        img = Image.open(io.BytesIO(png)).convert("RGB")
        self.assertEqual(img.size, (128, 64))
        self.assertEqual(len(set(img.getdata())), 8192)
        self.assertEqual(img.getpixel((0, 0)), (0, 0, 0))
        self.assertEqual(img.getpixel((127, 63)), (255, 255, 255))
        for row, col in ((0, 127), (63, 0), (32, 64)):
            self.assertEqual(img.getpixel((col, row)),
                             rp.index_to_colovr(row * 128 + col))


class TestPlatesBuilt(unittest.TestCase):
    def test_plate_iii_field_and_working(self):
        from PIL import Image
        plates = os.path.join(FIXES, "plates")
        audit = json.load(open(os.path.join(FIXES, "audit-fixes.json")))
        img = Image.open(os.path.join(
            plates, "PLATE-III-8192-CODONS-CORRECTED.png")).convert("RGB")
        self.assertEqual(img.size, (2400, 3000))
        field = img.crop(tuple(audit["field_box"]))
        self.assertEqual(len(set(field.getdata())), 8192)
        raw = Image.open(os.path.join(
            plates, "8192_Codons_Colovrs_Plate_128x64.png")).convert("RGB")
        self.assertEqual((raw.size, len(set(raw.getdata()))),
                         ((128, 64), 8192))
        working = [f for f in os.listdir(plates)
                   if f.startswith("WORKING-") and f.endswith(".png")]
        self.assertEqual(len(working), 8)
        for f in working:
            self.assertEqual(Image.open(os.path.join(plates, f)).size,
                             (2400, 3000), f)
        arsenal = json.load(open(os.path.join(
            plates, "House_Arsenal_8192_Codons_Colovrs_Entry.house.json")))
        entry = arsenal["files"]["8192_Codons_Colovrs_Plate_128x64.png"]
        blob = open(os.path.join(
            plates, "8192_Codons_Colovrs_Plate_128x64.png"), "rb").read()
        self.assertEqual(entry["bytes"], len(blob))
        self.assertEqual(entry["sha256"], hashlib.sha256(blob).hexdigest())
        self.assertIn("FAILS", arsenal["dispositions"][0]["verdict"])


class TestTelemetry(unittest.TestCase):
    def test_collector_chain_export_gate(self):
        c = telemetry.TelemetryCollector(signing_key=b"chamber-test-key")
        c.record("dns", "queries", 5, ts=1)
        c.record("tor", "circuit_health", 0.9, ts=2, kind="gauge")
        self.assertTrue(c.verify_chain())
        self.assertIn('line="dns"', c.prometheus_text())
        self.assertEqual(len(c.seal()), 64)
        with self.assertRaises(telemetry.ExportRefused):
            c.export()                          # switch off: refused
        c.export_switch, c.export_lane = True, "clearnet"
        with self.assertRaises(telemetry.ExportRefused):
            c.export()                          # wrong lane: refused
        c.export_lane = "tor"
        self.assertEqual(c.export()["samples"], 2)
        with self.assertRaises(ValueError):
            c.record("bogus-line", "x", 1, ts=3)
        self.assertEqual(c.audit()["lines"], 10)


class TestDns(unittest.TestCase):
    def test_house_configs(self):
        dns = os.path.join(FIXES, "dns")
        read = lambda n: open(os.path.join(dns, n)).read()  # noqa
        findings = dns_validator.validate(
            read("axone.me.guest.zone"), read("axone.me.host.zone"),
            read("Corefile.axone.me.house"))
        by = {f["seat"]: f["verdict"] for f in findings}
        self.assertNotIn("FAILS", by.values(), findings)
        self.assertEqual(by["host.@"], "VERIFIED")
        self.assertEqual(by["guest.roadrunner"], "VERIFIED")
        self.assertEqual(by["dot.certificate"], "NOT-SEATED")
        self.assertEqual(by["address_plan"], "PARTED")

    def test_sealed_shape_fails_host_view(self):
        # Sealed shape: guest zone only, empty host zone, one bind.
        dns = os.path.join(FIXES, "dns")
        guest = open(os.path.join(dns, "axone.me.guest.zone")).read()
        findings = dns_validator.validate(guest, "", "axone.me:53 {}")
        by = {f["seat"]: f["verdict"] for f in findings}
        self.assertEqual(by["host.@"], "FAILS")
        self.assertEqual(by["corefile.host_bind"], "NOT-SEATED")


class TestKon77(unittest.TestCase):
    def test_plans_and_gates(self):
        p = kon77_planner.plan("ota", target_model="SM-A166B")
        self.assertTrue(p["dry_run"] and not p["executed"])
        self.assertIn("@telemetry", p["subvolumes"])
        self.assertTrue(any("snapshot" in " ".join(s) for s in p["steps"]))
        for kwargs in ({"execute": True}, {"target_model": "SM-S166V"},
                       {"target_model": "SM-XXXX"}):
            with self.assertRaises(kon77_planner.PlanRefused):
                kon77_planner.plan("snapshot", **kwargs)
        with self.assertRaises(kon77_planner.PlanRefused):
            kon77_planner.plan("qira_real_value")


class TestResonantia(unittest.TestCase):
    def test_registry(self):
        a = resonantia_registry.audit()
        self.assertEqual((a["modules"], a["built"], a["described"]),
                         (8, 0, 8))
        self.assertLess(a["order"].index("libresonantia_engine.so"),
                        a["order"].index("mastering-chain"))
        with self.assertRaises(ValueError):
            resonantia_registry.Module("x.so", "L2-render",
                                       status="BUILT")  # no hash seat


class TestBinder(unittest.TestCase):
    def test_not_seated_proof(self):
        a = binder_check.audit()
        self.assertEqual(a["linux_7_4"]["verdict"], "NOT-SEATED")
        self.assertEqual(a["bleats_enclave"]["verdict"], "NOT-SEATED")
        for tree, found in a["per_tree"].items():
            self.assertIsNone(found["BLEATS_ENCLAVE"], tree)
        # Local 7.3 tree seats both Binder symbols (evidence, not 7.4).
        t73 = [v for k, v in a["per_tree"].items() if "7.3" in k]
        if t73:
            self.assertIsNotNone(t73[0]["ANDROID_BINDER_IPC"])

    def test_synthetic_tree(self):
        with tempfile.TemporaryDirectory() as td:
            os.makedirs(os.path.join(td, "drivers/android"))
            with open(os.path.join(td, "drivers/android/Kconfig"),
                      "w") as fh:
                fh.write("config ANDROID_BINDER_IPC\n\tbool\n")
            found = binder_check.check_tree(td)
            self.assertEqual(found["ANDROID_BINDER_IPC"],
                             "drivers/android/Kconfig")
            self.assertIsNone(found["BLEATS_ENCLAVE"])


class TestFirmwareC(unittest.TestCase):
    def test_c_matches_python_reference(self):
        fw = os.path.join(FIXES, "firmware")
        main_c = r'''
#include "tritonal_enclave_firmware.h"
#include <stdio.h>
#include <string.h>
int main(void){
  enclave_channel_t ch[9]; uint8_t out[96], anchor=9;
  for(int i=0;i<9;i++){ ch[i].id=i; ch[i].state=i; ch[i].version=1;
    ch[i].seed13=432+i*97; ch[i].cell11=(432+i*97)%1331;
    ch[i].stratum2=i%4; ch[i].anchor1=i%2; ch[i].intensity8=255-i*8;
    ch[i].flags8=i; }
  if(enclave_pack_manifest(ch,1,out)) return 2;
  for(int i=0;i<96;i++) printf("%02x",out[i]);
  printf("\n");
  enclave_channel_t back[9];
  if(enclave_unpack_manifest(out,back,&anchor)||anchor!=1) return 3;
  for(int i=0;i<9;i++) if(back[i].seed13!=ch[i].seed13) return 4;
  out[50]^=1; if(!enclave_unpack_manifest(out,back,&anchor)) return 5;
  printf("cube432=%llu cube8192=%llu\n",
    (unsigned long long)enclave_cube_address(432),
    (unsigned long long)enclave_cube_address(8192));
  return 0; }
'''
        with tempfile.TemporaryDirectory() as td:
            src = os.path.join(td, "main.c")
            open(src, "w").write(main_c)
            exe = os.path.join(td, "fwtest")
            subprocess.run(["gcc", "-std=c11", "-Wall", "-Wextra",
                            "-Werror", "-I", fw, src,
                            os.path.join(fw, "tritonal_enclave_firmware.c"),
                            "-o", exe], check=True, capture_output=True)
            out = subprocess.run([exe], check=True,
                                 capture_output=True, text=True).stdout
        c_hex, cube_line = out.splitlines()
        # Python reference (house redo package, our own code).
        house = os.path.expanduser(
            "~/workspace/pontifex/research/tritonal-enclave-"
            "verification-2026-12-23/house")
        sys.path.insert(0, house)
        from tritonal_enclave_house.firmware import Channel, pack_manifest
        chans = [Channel(i, i, 1, 432 + i * 97, (432 + i * 97) % 1331,
                         i % 4, i % 2, 255 - i * 8, i) for i in range(9)]
        self.assertEqual(c_hex, pack_manifest(chans, 1).hex())
        # cube 432 = A0 q0 (3,6,3): (0<<14)|(0<<12)|(3<<8)|(6<<4)|3
        self.assertIn(f"cube432={(3 << 8) | (6 << 4) | 3}", cube_line)
        self.assertIn(f"cube8192={(1 << 64) - 1}", cube_line)


if __name__ == "__main__":
    unittest.main(verbosity=2)

# Colophon: house fixes 2026-12-23; sealed repo untouched.
# Method of Science. Aim of Religion. 93 — Live, Love, and let Love, Live.
