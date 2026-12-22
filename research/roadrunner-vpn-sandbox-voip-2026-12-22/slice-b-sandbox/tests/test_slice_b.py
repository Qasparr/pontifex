#!/usr/bin/env python3
# 93 -- Do what thou wilt shall be the whole of the Law.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
# SPDX: LicenseRef-EE-ARR-FR-1.2
# Scientific Illuminism -- Method of Science, Aim of Religion.
# XXII day of December, Dies Martis, Sol in Capricorn, Anno V:xii e.n.
#
# test_slice_b.py -- the proof seat. MECHANISM: unittest, stdlib
# only, every claim in SLICE-B.md that can be killed by evidence is
# put in front of the evidence here. DOCTRINE: a test that cannot
# fail proves nothing; the refusal seats are tested by feeding the
# forbidden thing in and watching the gate close.
import copy
import ipaddress
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from roadrunner_hw import (allocate_guest_ip, allocate_mac,
                           default_profile, validate_profile, VPN_SUBNET)
import sandbox_runner as sr
import avd_seat


class TestProfile(unittest.TestCase):
    def test_default_profile_validates(self):
        self.assertEqual(validate_profile(default_profile()), [])

    def test_mac_deterministic_and_local(self):
        a, b = allocate_mac("roadrunner-0"), allocate_mac("roadrunner-0")
        self.assertEqual(a, b)
        self.assertTrue(a.startswith("52:54:00:"))
        self.assertNotEqual(a, allocate_mac("roadrunner-1"))

    def test_guest_ip_in_subnet(self):
        for i in (0, 1, 50, 240):
            ip = ipaddress.ip_address(allocate_guest_ip(i))
            self.assertIn(ip, VPN_SUBNET)
        self.assertEqual(allocate_guest_ip(0), "10.93.0.10")

    def test_guest_ip_overflow_refused(self):
        with self.assertRaises(ValueError):
            allocate_guest_ip(1000)

    def test_caps_enforced(self):
        p = default_profile(); p["smp"] = 64
        self.assertTrue(any("smp" in f for f in validate_profile(p)))
        p = default_profile(); p["ram_mib"] = 65536
        self.assertTrue(any("ram_mib" in f for f in validate_profile(p)))

    def test_boot_chain_order_enforced(self):
        p = default_profile()
        p["boot_chain"] = list(reversed(p["boot_chain"]))
        self.assertTrue(any("boot_chain" in f for f in validate_profile(p)))

    def test_reserved_ip_refused(self):
        for bad in ("10.93.0.1", "10.93.0.0", "10.93.0.255", "10.0.2.15"):
            p = default_profile(); p["nic"]["guest_ip"] = bad
            self.assertTrue(validate_profile(p), bad)

    def test_multicast_mac_refused(self):
        p = default_profile(); p["nic"]["mac"] = "53:54:00:00:00:01"
        self.assertTrue(any("multicast" in f for f in validate_profile(p)))

    def test_isolation_defaults_held(self):
        p = default_profile(); p["isolation"]["host_fs_share"] = True
        self.assertTrue(any("host_fs_share" in f
                            for f in validate_profile(p)))


class TestRunner(unittest.TestCase):
    def setUp(self):
        self.p = default_profile()

    def test_user_net_wires_vpn_subnet(self):
        nd = sr.netdev_arg(self.p, "user")
        self.assertIn("net=10.93.0.0/24", nd)
        self.assertIn("host=10.93.0.1", nd)
        self.assertIn("dhcpstart=10.93.0.10", nd)

    def test_voip_hostfwd_seats(self):
        nd = sr.netdev_arg(self.p, "user")
        self.assertIn("hostfwd=udp::5060-:5060", nd)
        self.assertIn("hostfwd=tcp::5060-:5060", nd)
        self.assertIn("hostfwd=udp::10000-:10000", nd)
        self.assertIn("hostfwd=udp::10019-:10019", nd)
        self.assertNotIn("10020", nd)  # bounded door

    def test_tap_mode_wiring(self):
        nd = sr.netdev_arg(self.p, "tap")
        self.assertIn("tap,id=net0,ifname=rr-roadrunner-0", nd)
        self.assertIn("script=no", nd)

    def test_bad_net_mode_refused(self):
        with self.assertRaises(ValueError):
            sr.netdev_arg(self.p, "bridge")

    def test_command_shape(self):
        argv = sr.build_command(self.p)
        joined = " ".join(argv)
        self.assertIn("virt,accel=tcg", joined)
        self.assertIn("-cpu max", joined)
        self.assertIn("virtio-net-device,netdev=net0,mac=52:54:00:", joined)
        self.assertIn("-snapshot", argv)
        self.assertIn("-display none", joined)
        self.assertNotIn("kvm", joined)  # honest accel seat

    def test_audit_refuses_smuggled_share(self):
        argv = sr.build_command(self.p) + ["-device", "virtio-9p-device"]
        faults = sr.audit_command(argv)
        self.assertTrue(any("REFUSED" in f and "Lift:" in f
                            for f in faults))

    def test_audit_refuses_passthrough_and_kvm_claim(self):
        for bad in ("vfio-pci", "usb-host", "accel=kvm"):
            argv = sr.build_command(self.p) + ["-device", bad]
            self.assertTrue(sr.audit_command(argv), bad)

    def test_audit_clean_command_passes(self):
        self.assertEqual(sr.audit_command(sr.build_command(self.p)), [])

    def test_snapshot_commands(self):
        create = sr.snapshot_commands(self.p, "create")
        rollback = sr.snapshot_commands(self.p, "rollback")
        self.assertTrue(all(c[:3] == ["qemu-img", "snapshot", "-c"]
                            for c in create))
        self.assertTrue(all(c[:3] == ["qemu-img", "snapshot", "-a"]
                            for c in rollback))
        self.assertEqual(len(create), 2)  # data + sdcard qcow2 seats

    def test_dry_run_passes_without_qemu(self):
        report = sr.dry_run(self.p)
        self.assertEqual(report["standing"], "PASS")
        self.assertEqual(report["faults"], [])
        # Staged firmware+kernel are real files on this host.
        self.assertTrue(report["staged_files_present"]["firmware"])
        self.assertTrue(report["staged_files_present"]["kernel"])

    def test_probe_reports_honestly(self):
        # Whatever the host holds, the probe must name a standing
        # from the honest set -- never an unearned boot claim.
        result = sr.boot_probe(self.p, timeout=5)
        self.assertIn(result["standing"],
                      ("NOT-SEATED", "BANNER-SEEN", "EXITED-NO-BANNER",
                       "TIMEOUT-NO-BANNER"))
        if result["standing"] == "NOT-SEATED":
            self.assertIn("lift", result)
            self.assertTrue(result["seats_checked"])


class TestAvdSeat(unittest.TestCase):
    def setUp(self):
        self.p = default_profile()

    def test_config_ini_seats(self):
        text = avd_seat.render_config_ini(self.p)
        for seat in ("abi.type=arm64-v8a", "hw.cpu.arch=arm64",
                     "hw.ramSize=4096", "hw.cpu.ncore=4",
                     "qemu.machine=virt", "qemu.accel=tcg",
                     "roadrunner.nic.guest_ip=10.93.0.10",
                     "roadrunner.nic.subnet=10.93.0.0/24",
                     "NOT-SEATED", "NO /dev/kvm"):
            self.assertIn(seat, text)

    def test_config_matches_profile(self):
        # The two faces cannot part: MAC/IP/RAM in config == profile.
        text = avd_seat.render_config_ini(self.p)
        self.assertIn("roadrunner.nic.mac=%s" % self.p["nic"]["mac"], text)
        self.assertIn("hw.ramSize=%d" % self.p["ram_mib"], text)

    def test_write_avd_seat(self):
        with tempfile.TemporaryDirectory() as d:
            paths = avd_seat.write_avd_seat(self.p, d)
            for path in paths:
                self.assertTrue(os.path.isfile(path))
            with open(paths[0]) as f:
                self.assertIn("AvdId=Roadrunner", f.read())

    def test_invalid_profile_mints_nothing(self):
        bad = copy.deepcopy(self.p); bad["smp"] = 999
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(ValueError):
                avd_seat.write_avd_seat(bad, d)
            self.assertEqual(os.listdir(d), [])


if __name__ == "__main__":
    unittest.main()

# Love is the law, love under will. 93
