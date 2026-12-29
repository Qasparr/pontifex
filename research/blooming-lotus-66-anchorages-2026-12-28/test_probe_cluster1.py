# 93 — Tests for the Cluster 1 probe (own code only). ARR, Without Prejudice.
import unittest
from probe_cluster1 import probe
class T(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.r = probe()
    def test_host_is_linux_x86_64(self):
        self.assertEqual(self.r["host"]["system"], "Linux")
        self.assertEqual(self.r["host"]["machine"], "x86_64")
    def test_no_handset_claim(self):
        self.assertFalse(self.r["handset"]["access_claimed"])
        self.assertEqual(self.r["handset"]["target_excluded"], "SM-S166V")
    def test_repos_present(self):
        for k, v in self.r["repos"].items(): self.assertTrue(v, k)
    def test_avd_artifacts_present(self):
        for k, v in self.r["avd_artifacts"].items(): self.assertTrue(v, k)
    def test_virt_state_measured_not_assumed(self):
        # Whatever the truth is, it must be a measured bool/None, never prose.
        self.assertIsInstance(self.r["virt"]["dev_kvm"], bool)
if __name__ == "__main__": unittest.main()
