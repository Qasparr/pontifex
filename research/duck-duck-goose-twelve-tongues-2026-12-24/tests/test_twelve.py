# 93 — counted seats and seal verification, fail-closed.
import hashlib, json, os, unittest
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
class TestTwelve(unittest.TestCase):
    def test_manifest(self):
        m = json.load(open(os.path.join(HERE, "SEAL-MANIFEST.json")))
        self.assertEqual(len(m["sets"]), 2)
        for s in m["sets"]:
            self.assertEqual(len(s["tongues"]), 12)
            for t in s["tongues"]:
                p = os.path.join(s["dir"], t["file"])
                self.assertTrue(os.path.exists(p), p)
                self.assertEqual(hashlib.sha256(open(p,"rb").read()).hexdigest(), t["sha256"])
        self.assertEqual(m["sets"][0]["tongues"][0]["counted_labels"], list(range(14)))
        self.assertEqual(m["sets"][1]["tongues"][0]["counted_labels"], list(range(1,14)))
        self.assertEqual(m["cmap_guard"]["missing"], 0)
    def test_weighings(self):
        w = lambda s: sum(ord(c)-64 for c in s)
        self.assertEqual((w("DUCK"),w("GOOSE"),w("TAP"),w("MAST"),w("SWAP")),(39,61,37,53,59))
        self.assertEqual((w("SYNERGY"),w("SOVEREIGN"),w("CONSENT"),w("QASPARR")),(113,114,90,90))
if __name__ == "__main__":
    unittest.main()
# 93 — Live, Love, and let Love, Live.
