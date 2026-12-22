#!/usr/bin/env python3
# SLICE A A16 tests — XXI Dec, Dies Lunae, Sol in Sagittario, Anno V:xii
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice). 93.
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# MECHANISM: labelled sample inputs only; no device, no network, no adb.
# DOCTRINE: block the mouth, not the Vault. 93 — Live, Love, and let Love, Live.
import sys, tempfile, unittest, zipfile
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from a16_gate import validate_identity, parse_getprop, identity_from_getprop, boundary, GateRefusal
from mouth_plan import load_manifest, make_plan, verify_undo, audit_diff
from attestation_record import validate_record
from knox_seat import check_seat, redact_key_line
from enrollment import enroll
import audit

GOOD={"model":"SM-S166V","codename":"a16x","board":"s5e8535","soc":"Exynos 1330",
      "fingerprint":"samsung/a16xtfn/a16x:16/BP4A.251205.006/S166VUDSADZI2:user/release-keys",
      "security_patch":"2026-09-05"}
CH="ab"*16
ATT={"challenge":CH,"security_level":"tee","hardware_backed":True,
     "verified_boot_state":"verified","key_algorithm":"EC"}

class Identity(unittest.TestCase):
    def test_good_holds(self): self.assertEqual(validate_identity(GOOD)["verdict"],"HOLDS")
    def test_mediatek_trap(self):
        with self.assertRaises(GateRefusal): validate_identity({**GOOD,"codename":"a16xm"})
    def test_wrong_model(self):
        with self.assertRaises(GateRefusal): validate_identity({**GOOD,"model":"SM-A166P"})
    def test_missing_is_not_pass(self):
        with self.assertRaises(GateRefusal): validate_identity({k:v for k,v in GOOD.items() if k!="board"})
    def test_private_identifier_refused(self):
        with self.assertRaises(GateRefusal): validate_identity({**GOOD,"imei":"000000000000000"})
    def test_fingerprint_device_mismatch(self):
        with self.assertRaises(GateRefusal): validate_identity({**GOOD,"fingerprint":GOOD["fingerprint"].replace("/a16x:","/a16xm:")})
    def test_getprop_roundtrip(self):
        props=parse_getprop("[ro.product.model]: [SM-S166V]\n[ro.product.device]: [a16x]\n"
            "[ro.board.platform]: [s5e8535]\n[ro.soc.model]: [Exynos 1330]\n"
            f"[ro.build.fingerprint]: [{GOOD['fingerprint']}]\n[ro.build.version.security_patch]: [2026-09-05]\n")
        self.assertEqual(validate_identity(identity_from_getprop(props))["build"],"BP4A.251205.006")
    def test_boundary_ops_refuse_with_lift(self):
        for op in ("root_device","trip_knox_fuse","flash_mediatek_tree","export_private_key"):
            with self.assertRaises(GateRefusal) as cm: boundary(op)
            self.assertTrue(cm.exception.lift)
    def test_unknown_op_not_permitted(self):
        with self.assertRaises(KeyError): boundary("whatever")

class Mouth(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.rows=load_manifest()
    def test_real_manifest_shape(self):
        tiers={}
        for r in self.rows: tiers[r["tier"]]=tiers.get(r["tier"],0)+1
        self.assertEqual(tiers,{"default":9,"review":6,"never":10})
    def test_default_plan_pairs(self):
        plan=make_plan(self.rows)
        self.assertEqual(plan["count"],9)
        for p in plan["pairs"]:
            self.assertIn(p["package"],p["block"]); self.assertIn(p["package"],p["undo"])
            self.assertEqual(p["presence"],"UNPROVEN")
    def test_review_gated(self):
        self.assertEqual(make_plan(self.rows,include_review=True)["count"],12)  # 9+3 disable-user review; 3 audit-only never planned
    def test_never_prefix_refused(self):
        with self.assertRaises(GateRefusal): make_plan(self.rows,extra=["com.samsung.android.knox.containercore"])
    def test_present_filter(self):
        plan=make_plan(self.rows,present={"com.sec.spp.push"})
        self.assertEqual([p["package"] for p in plan["pairs"]],["com.sec.spp.push"])
    def test_undo_exact(self):
        plan=make_plan(self.rows); out=verify_undo(plan,["com.sec.spp.push"])
        self.assertEqual(out["undo"],["pm enable com.sec.spp.push"])
    def test_undo_orphan_refused(self):
        with self.assertRaises(GateRefusal): verify_undo(make_plan(self.rows),["com.example.nope"])
    def test_audit_diff(self):
        d=audit_diff({"a":"enabled","b":"enabled"},{"a":"disabled","b":"enabled"})
        self.assertEqual(d["count"],1)

class Attestation(unittest.TestCase):
    def test_good_record(self):
        out=validate_record({**ATT,"model":"SM-S166V"},CH)
        self.assertTrue(out["hardware_claim"]); self.assertIn("NOT-SEATED",out["chain_verdict"])
    def test_replay_refused(self):
        with self.assertRaises(GateRefusal): validate_record(ATT,"cd"*16)
    def test_strongbox_claim_parts_on_a16(self):
        with self.assertRaises(GateRefusal): validate_record({**ATT,"model":"SM-S166V","security_level":"strongbox"},CH)
    def test_software_claiming_hardware_parts(self):
        with self.assertRaises(GateRefusal): validate_record({**ATT,"security_level":"software"},CH)
    def test_private_key_refused(self):
        with self.assertRaises(GateRefusal): validate_record({**ATT,"private_key":"x"},CH)
    def test_unverified_boot_refused(self):
        with self.assertRaises(GateRefusal): validate_record({**ATT,"verified_boot_state":"unverified"},CH)

class Seat(unittest.TestCase):
    def test_empty_seat_account_gated(self):
        with tempfile.TemporaryDirectory() as d:
            out=check_seat(d); self.assertEqual((out["verdict"],out["exit"]),("ACCOUNT-GATED",3))
    def test_seat_ok_presence_only(self):
        with tempfile.TemporaryDirectory() as d:
            with zipfile.ZipFile(Path(d)/"knox.jar","w") as z:
                z.writestr("com/samsung/android/knox/EnterpriseDeviceManager.class","TEST-DATA-NOT-SAMSUNG")
            self.assertEqual(check_seat(d)["verdict"],"SEAT-OK")
    def test_seat_incomplete(self):
        with tempfile.TemporaryDirectory() as d:
            with zipfile.ZipFile(Path(d)/"other.jar","w") as z: z.writestr("x/Y.class","t")
            self.assertEqual(check_seat(d)["verdict"],"SEAT-INCOMPLETE")
    def test_key_in_log_refused(self):
        with self.assertRaises(GateRefusal): redact_key_line("key=SECRETKEY123","SECRETKEY123")
        self.assertEqual(redact_key_line("key_len=42","SECRETKEY123"),"key_len=<n>")

class Join(unittest.TestCase):
    def test_enroll_platform_road_gate_named(self):
        with tempfile.TemporaryDirectory() as d:
            out=enroll(GOOD,ATT,CH,d)
            self.assertEqual(out["verdict"],"ENROLLABLE-PLATFORM-ROAD")
            self.assertEqual(out["knox_seat"],"ACCOUNT-GATED"); self.assertEqual(out["mouth_plan"]["count"],9)
    def test_knox_claim_while_gated_refused(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(GateRefusal): enroll(GOOD,ATT,CH,d,claim_knox_room=True)
    def test_audit_recompute(self):
        out=audit.run(); self.assertEqual(out["counts"],{"seats":10,"cant":7})
        self.assertTrue(all(len(s["sha256"])==64 for s in out["seats"]))
        self.assertTrue(all(c["reasoning"] and c["proof"] and c["lift"] for c in out["cant"]))
    def test_weighings(self):
        o=lambda w:sum(ord(c)-64 for c in w)
        self.assertEqual((o("KNOX"),o("VAULT"),o("MOUTH"),o("FUSE"),o("ATTESTATION")),(64,76,77,51,144))

if __name__=="__main__": unittest.main(verbosity=1)
