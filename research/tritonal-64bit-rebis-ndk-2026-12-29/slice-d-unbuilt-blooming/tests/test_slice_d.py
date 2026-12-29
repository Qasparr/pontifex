# 93. Slice D tests. Authorship: Johnathan 'Qasparr' Monroe (Greek, -ARR,
# All Rights Reserved, Without Prejudice). $axoneme. Scientific Illuminism.
import pathlib, sys, unittest
sys.path.insert(0, str(pathlib.Path(__file__).parent.parent))
import blooming, branch_anchorages, damn_sgr, daw_and_avf, rebis_api_adapter, register

class T(unittest.TestCase):
    def test_register_gates_carry_proof(self):
        for s in register.SEATS: self.assertTrue(s.validate())
        self.assertEqual(len(register.SEATS), 39)
    def test_reiterate_converges(self):
        import copy; seats = copy.deepcopy(register.SEATS)
        log, terminal = blooming.reiterate(seats, register.builders())
        self.assertEqual(log[-1]["velocity"], 0); self.assertEqual(log[-1]["buildable_residual"], [])
        self.assertEqual(sum(s.cls == "BUILT-THIS-STRIKE" for s in seats), 10)
        self.assertTrue(all(s.lift for s in terminal))
    def test_branch_five_outputs(self):
        d = branch_anchorages.build_all(); self.assertEqual(len(d), 11)
        for v in d.values():
            for k in ("offset_map","shared_values","partings","gap_applications","null_results"): self.assertIn(k, v)
        self.assertGreater(d["BR-57"]["tally"]["cells"], 0)
    def test_sgr(self):
        self.assertEqual(damn_sgr.parse_sgr([38,5,196])["fg"].to_rgb(), (255,0,0))
        self.assertEqual(damn_sgr.parse_sgr([48,2,1,2,3])["bg"].values, (1,2,3))
        with self.assertRaises(damn_sgr.GateRefusal): damn_sgr.parse_sgr([38,5,999])
        self.assertTrue(damn_sgr.blink_phase(0.1)); self.assertFalse(damn_sgr.blink_phase(0.6))
        a = damn_sgr.PagedAtlas(); a.assign(range(300)); self.assertEqual(a.pages_needed(), 2)
        self.assertEqual(len(set(a.slots.values())), 300)
    def test_daw_avf(self):
        d = daw_and_avf.daw_drift(); self.assertIn("timeline_mirrored", d)
        pr = daw_and_avf.PianoRoll().add(60,0,1)
        with self.assertRaises(ValueError): pr.add(60,0.5,1)
        self.assertAlmostEqual(daw_and_avf.warp_map(10,20,[(5,10)])(5), 10)
        self.assertIn("REFUSED", daw_and_avf.avf_census({}, model="SM-S166V"))
        self.assertIn("NOT-SEATED", daw_and_avf.avf_census({}))
        full = {p: True for p in daw_and_avf.AVF_PROBES}
        self.assertEqual(daw_and_avf.avf_census(full), "AVF-PROTECTED-READY")
        self.assertEqual(daw_and_avf.ndk_registry([{"name":"x"}])["x"], "DESCRIBED")
        self.assertEqual(daw_and_avf.ndk_registry([{"name":"x","artifact_sha256":"a"*64}])["x"], "BUILT")
        self.assertIn("cube", daw_and_avf.watch_case_spec()["openscad"])
    def test_rebis_api(self):
        self.assertEqual(rebis_api_adapter.dispatch("GET","/rebis")[0], 200)
        self.assertEqual(rebis_api_adapter.dispatch("POST","/chorus/run",{"stimulus":0.5})[0], 200)
        self.assertEqual(rebis_api_adapter.dispatch("POST","/chorus/run",{"stimulus":0.5,"runner":"model"})[0], 403)
        self.assertEqual(rebis_api_adapter.dispatch("POST","/terminal-board/reopen",{"seat":"H01"})[0], 403)
        self.assertEqual(rebis_api_adapter.dispatch("POST","/terminal-board/reopen",
            {"seat":"H01","lift_evidence":"host","fresh_order":"go"})[0], 200)
if __name__ == "__main__": unittest.main()
# 93 — Live, Love, and let Love, Live.
