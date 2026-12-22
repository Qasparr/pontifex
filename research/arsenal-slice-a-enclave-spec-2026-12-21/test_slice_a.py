#!/usr/bin/env python3
"""93 — Slice A tests; each falsifier named. XXI Dec 2026 e.v.
Authorship: Johnathan 'Qasparr' Monroe (Greek, -ARR). EE-ARR-FR 1.2."""
import unittest
from pathlib import Path
import knox_shim_spec as K, host_avd as H, hiphop_kit as HH, qash_spec as Q
from knox_shim_spec import GateRefusal
WS = Path.home()/"workspace"

class Knox(unittest.TestCase):
    def test_weighings(self):  # falsifier: any sum off by one
        self.assertEqual((K.WEIGHINGS["SHIM"],K.WEIGHINGS["VAULT"],K.WEIGHINGS["MOUTH"]), (49,76,77))
    def test_boundary_ops_refuse_with_lift(self):
        for op in K.BOUNDARY_OPS:
            with self.assertRaises(GateRefusal) as cm: K.request_op(op)
            self.assertTrue(cm.exception.lift and cm.exception.proof)
    def test_unknown_op_refuses(self):
        with self.assertRaises(GateRefusal): K.request_op("root_it")
    def test_chain_verify_and_tamper(self):
        c=K.MeasurementChain(); c.extend("a","a"*64); c.extend("b","b"*64)
        self.assertTrue(c.verify()); c.entries[0]["digest"]="c"*64
        self.assertFalse(c.verify())  # tamper must part
    def test_chain_refuses_bad_digest(self):
        with self.assertRaises(GateRefusal): K.MeasurementChain().extend("x","zz")
    def test_registry_49_failclosed(self):
        r=K.TeeRegistry(); self.assertEqual(r.census()["slots"],49)
        with self.assertRaises(GateRefusal): r.register(0,"n","a"*64,False)  # no countersign
        r.register(0,"node0","a"*64,True)
        with self.assertRaises(GateRefusal): r.register(0,"dup","b"*64,True)
        with self.assertRaises(GateRefusal): r.register(49,"oob","b"*64,True)
    def test_quote_standin_labelled(self):
        q=K.quote_standin(b"k","h"*64,"n1")
        self.assertFalse(q["hardware_claim"] or q["pq_claim"])
        self.assertTrue(K.verify_quote(b"k","h"*64,"n1",q["mac"]))
        self.assertFalse(K.verify_quote(b"wrong","h"*64,"n1",q["mac"]))
    def test_mouth_block_real_manifest(self):
        rows=K.parse_mouth_block(WS/"samsungknoxxxedtf-out/toolbox/mouth-block/packages.tsv")
        a=K.audit_mouth_block(rows)
        self.assertEqual(a["verdict"],"HOLDS"); self.assertGreater(a["tiers"].get("never",0),0)
        never=[r["package"] for r in rows if r["tier"]=="never"][0]
        with self.assertRaises(GateRefusal): K.validate_block_plan(rows,[never],True)
        review=[r["package"] for r in rows if r["tier"]=="review"]
        if review:
            with self.assertRaises(GateRefusal): K.validate_block_plan(rows,review[:1],False)
            self.assertEqual(K.validate_block_plan(rows,review[:1],True)["verdict"],"SPEC-ALLOWED")

class HostAvd(unittest.TestCase):
    def test_host_enclave_joint(self): self.assertEqual(H.WEIGHINGS["HOST"],H.WEIGHINGS["ENCLAVE"])
    def test_unknown_never_passes(self):
        self.assertEqual(H.evaluate_host_gates({})["verdict"],"SPEC")
        full={g:True for g in H.HOST_GATES}
        self.assertEqual(H.evaluate_host_gates(full)["verdict"],"HOST-BUILT")
        full["boot_log_seated"]=None
        self.assertEqual(H.evaluate_host_gates(full)["verdict"],"SPEC")  # one unknown parts it
    def test_census_real_tree(self):
        c=H.census_avd(WS/"avd")
        self.assertTrue(c["kernel_image"]["exists"])   # stale-script discovery
        self.assertTrue(c["_stale_notes"])
        self.assertIn("system_image",c["_missing"])
    def test_argv_dry_and_hostfwd_refused(self):
        plan=H.build_qemu_argv(WS/"avd"); self.assertTrue(plan["dry_run"])
        self.assertIn("virt,accel=kvm:tcg",plan["argv"])
        with self.assertRaises(GateRefusal): H.build_qemu_argv(WS/"avd",hostfwd="tcp::22-:22")
        with self.assertRaises(GateRefusal): H.build_qemu_argv(WS/"avd",memory_mb=64)
    def test_readiness_blockers_named(self):
        r=H.launch_readiness(WS/"avd",kvm_present=False,qemu_present=False)
        self.assertFalse(r["ready"]); self.assertGreaterEqual(len(r["blockers"]),3)
    def test_config_parse(self):
        cfg=H.parse_config_ini(WS/"avd/clean.avd/config.ini")
        self.assertEqual(cfg["abi.type"],"arm64-v8a")

class HipHop(unittest.TestCase):
    def test_weighings(self):
        self.assertEqual((HH.WEIGHINGS["HIPHOP"],HH.WEIGHINGS["KANYE"],HH.WEIGHINGS["CLEOPATRA"]),(72,56,91))
        self.assertEqual(HH.WEIGHINGS["NEGRVM"]+HH.WEIGHINGS["ALBVM"]+HH.WEIGHINGS["REDRVM"],209)
    def test_source_duplicate_detected(self):
        paths=sorted((WS/"pontifex/research/cleopatra-kanye-attestation/uploads").glob("NEGRVM*.pdf"))
        c=HH.census_sources(paths); self.assertEqual(len(paths),2)
        self.assertEqual(len(c["duplicate_groups"]),1)  # identical hashes, marked not vanished
    def test_slots_refuse_unseated_claim(self):
        s=HH.DoctrineSlots(); self.assertEqual(s.census()["NEGRVM"],"EMPTY-NOT-SEATED")
        with self.assertRaises(GateRefusal): s.seat_claim("NEGRVM","claim","","","")
        s.seat_claim("NEGRVM","c","src.pdf","1","reasoning seated")
        self.assertEqual(s.census()["NEGRVM"],1)
    def test_bar_math(self):
        self.assertEqual(HH.bar_math(120,16)["total_sec"],32.0)
        with self.assertRaises(GateRefusal): HH.bar_math(1000)
    def test_rhyme_scheme_floor(self):
        self.assertEqual(HH.rhyme_scheme(["one light","two light","three stone"])["scheme"],"AAB")
    def test_track_package_law(self):
        with self.assertRaises(GateRefusal): HH.validate_track_package({"audio":"a.wav"})
        ok={"sheet_music":"s.pdf","lyrics":"l.txt","audio":"a.wav"}
        self.assertEqual(HH.validate_track_package(ok)["verdict"],"PACKAGE-COMPLETE")
        with self.assertRaises(GateRefusal):
            HH.validate_track_package({**ok,"clean_version_requested":True})

class Qash(unittest.TestCase):
    def test_joint(self): self.assertEqual(Q.WEIGHINGS["QASH"],Q.WEIGHINGS["QIRA"])
    def test_default_all_refuse(self):
        q=Q.QashSpec()
        for fn in (lambda:q.mint("a",10),lambda:q.transfer("a","b",1),lambda:q.redeem("a",1)):
            with self.assertRaises(GateRefusal): fn()
    def test_real_value_refuses_even_gated_open(self):
        q=Q.QashSpec(True,True,True,1000,real_value=True)
        with self.assertRaises(GateRefusal): q.mint("a",10)
    def test_testnet_par_identity(self):
        q=Q.QashSpec(True,True,True,1000)
        self.assertEqual(q.mint("a",100)["verdict"],"HOLDS")
        q.transfer("a","b",40); a=q.redeem("b",40)
        self.assertTrue(a["par_identity_holds"]); self.assertEqual(a["house_revenue"],0)
        self.assertEqual((a["reserves"],a["outstanding"]),(60,60))
    def test_cap_and_overdraft_refuse(self):
        q=Q.QashSpec(True,True,True,50)
        with self.assertRaises(GateRefusal): q.mint("a",51)
        q.mint("a",50)
        with self.assertRaises(GateRefusal): q.transfer("a","b",51)

class Inventory(unittest.TestCase):
    def test_audit_recomputes(self):
        import inventory; a=inventory.build_audit()
        self.assertTrue(a["knox"]["chain_verifies"])
        self.assertEqual(a["host_avd"]["host_gates_default"],"SPEC")
        self.assertEqual(len(a["inventory"]),10)

if __name__=="__main__": unittest.main(verbosity=1)
# Method of Science. Aim of Religion. 93 — Live, Love, and let Love, Live.
