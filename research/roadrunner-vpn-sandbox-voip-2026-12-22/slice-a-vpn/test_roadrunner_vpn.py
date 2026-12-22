#!/usr/bin/env python3
# 93
# ROADRUNNER VPN — Slice A tests. "Method of Science, Aim of Religion."
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XXII day of December, Dies Martis, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# SPDX: LicenseRef-EE-ARR-FR-1.2
# DOCTRINE: every key below is either an RFC 7748 published test vector
# or minted ephemeral inside the test process. No real private key is
# seated in this repository — marked here, enforced by construction.
# MECHANISM: stdlib unittest; run: python3 -m unittest -v
"""Tests for roadrunner_vpn (Slice A)."""

import unittest

from roadrunner_vpn import (
    DEFAULT_MTU, PeerRegistry, ValidationError, clamp_scalar,
    derive_public_key, generate_keypair, is_valid_wg_key, recommend_mtu,
    render_client_config, render_killswitch_iptables,
    render_killswitch_nftables, render_server_config,
    render_shared_peer_card, validate_config_text, x25519,
)

H = bytes.fromhex


class TestX25519(unittest.TestCase):
    def test_rfc7748_vector_1(self):
        # MECHANISM: RFC 7748 §5.2, first X25519 vector (published).
        out = x25519(
            H("a546e36bf0527c9d3b16154b82465edd62144c0ac1fc5a18506a2244ba449ac4"),
            H("e6db6867583030db3594c1a424b15f7c726624ec26b3353b10a903a6d0ab1c4c"))
        self.assertEqual(
            out.hex(),
            "c3da55379de9c6908e94ea4df28d084f32eccf03491c71f754b4075577a28552")

    def test_rfc7748_vector_2(self):
        out = x25519(
            H("4b66e9d4d1b4673c5ad22691957d6af5c11b6421e0ea01d42ca4169e7918ba0d"),
            H("e5210f12786811d3f4b7959d0538ae2c31dbe7106fc03c3efc4cd549c715a493"))
        self.assertEqual(
            out.hex(),
            "95cbde9476e8907d7aade45cb4b873f88b595a68799fa152e6f8f7647aac7957")

    def test_rfc7748_iterated_1(self):
        # MECHANISM: k = u = 09||00..; one iteration, RFC 7748 §5.2.
        k = H("0900000000000000000000000000000000000000000000000000000000000000")
        self.assertEqual(
            x25519(k, k).hex(),
            "422c8e7a6227d7bca1350b3e2bb7279f7897b87bb6854b783c60e80311ae3079")

    def test_clamp_shape(self):
        clamped = clamp_scalar(b"\xff" * 32)
        self.assertEqual(clamped[0] & 7, 0)
        self.assertEqual(clamped[31] & 0x80, 0)
        self.assertEqual(clamped[31] & 0x40, 0x40)

    def test_keypair_roundtrip_and_redaction(self):
        kp = generate_keypair()  # ephemeral, in-process only
        self.assertTrue(is_valid_wg_key(kp.private_key_b64))
        self.assertTrue(is_valid_wg_key(kp.public_key_b64))
        self.assertEqual(derive_public_key(kp.private_key_b64),
                         kp.public_key_b64)
        self.assertNotIn(kp.private_key_b64, repr(kp))

    def test_shared_secret_agrees(self):
        a, b = generate_keypair(), generate_keypair()
        import base64
        s1 = x25519(base64.b64decode(a.private_key_b64),
                    base64.b64decode(b.public_key_b64))
        s2 = x25519(base64.b64decode(b.private_key_b64),
                    base64.b64decode(a.public_key_b64))
        self.assertEqual(s1, s2)
        self.assertNotEqual(s1, b"\x00" * 32)


class TestRegistry(unittest.TestCase):
    def setUp(self):
        self.reg = PeerRegistry()
        self.k1, self.k2 = generate_keypair(), generate_keypair()

    def test_allocation_lowest_free(self):
        p1 = self.reg.add_peer("avd-01", self.k1.public_key_b64)
        p2 = self.reg.add_peer("avd-02", self.k2.public_key_b64)
        self.assertEqual(str(p1.address), "10.93.0.2")  # .1 is the server
        self.assertEqual(str(p2.address), "10.93.0.3")

    def test_duplicate_key_refused(self):
        self.reg.add_peer("avd-01", self.k1.public_key_b64)
        with self.assertRaises(ValidationError):
            self.reg.add_peer("avd-02", self.k1.public_key_b64)

    def test_duplicate_address_refused(self):
        self.reg.add_peer("avd-01", self.k1.public_key_b64, "10.93.0.9")
        with self.assertRaises(ValidationError):
            self.reg.add_peer("avd-02", self.k2.public_key_b64, "10.93.0.9")

    def test_server_and_outside_addresses_refused(self):
        with self.assertRaises(ValidationError):
            self.reg.add_peer("x", self.k1.public_key_b64, "10.93.0.1")
        with self.assertRaises(ValidationError):
            self.reg.add_peer("y", self.k2.public_key_b64, "10.94.0.2")

    def test_bad_key_and_name_refused(self):
        with self.assertRaises(ValidationError):
            self.reg.add_peer("avd-01", "not-a-key")
        with self.assertRaises(ValidationError):
            self.reg.add_peer("../evil", self.k1.public_key_b64)

    def test_remove_frees_address(self):
        self.reg.add_peer("avd-01", self.k1.public_key_b64)
        self.reg.remove_peer("avd-01")
        p = self.reg.add_peer("avd-02", self.k2.public_key_b64)
        self.assertEqual(str(p.address), "10.93.0.2")


class TestRenderAndValidate(unittest.TestCase):
    def setUp(self):
        self.server = generate_keypair()
        self.client = generate_keypair()
        self.reg = PeerRegistry()
        self.peer = self.reg.add_peer("avd-01", self.client.public_key_b64)

    def test_server_config_clean(self):
        text = render_server_config(self.server.private_key_b64, self.reg)
        self.assertIn("ListenPort = 51820", text)
        self.assertIn("AllowedIPs = 10.93.0.2/32", text)
        self.assertEqual(validate_config_text(text, kind="server"), [])
        # MECHANISM: exactly one private key — the server's own.
        self.assertEqual(text.count("PrivateKey"), 1)
        self.assertNotIn(self.client.private_key_b64, text)

    def test_client_split_tunnel_default(self):
        text = render_client_config(self.peer, self.client.private_key_b64,
                                    self.server.public_key_b64,
                                    "example.invalid:51820")
        self.assertIn("AllowedIPs = 10.93.0.0/24", text)
        self.assertIn("PersistentKeepalive = 25", text)
        self.assertIn(f"MTU = {DEFAULT_MTU}", text)
        self.assertEqual(validate_config_text(text, kind="client"), [])

    def test_full_tunnel_refused_without_killswitch_ack(self):
        with self.assertRaises(ValidationError) as ctx:
            render_client_config(self.peer, self.client.private_key_b64,
                                 self.server.public_key_b64,
                                 "example.invalid:51820",
                                 allowed_ips=("0.0.0.0/0", "::/0"))
        self.assertTrue(any("killswitch" in e for e in ctx.exception.errors))

    def test_full_tunnel_allowed_with_ack(self):
        text = render_client_config(self.peer, self.client.private_key_b64,
                                    self.server.public_key_b64,
                                    "example.invalid:51820",
                                    allowed_ips=("0.0.0.0/0", "::/0"),
                                    killswitch_ack=True)
        self.assertEqual(validate_config_text(
            text, kind="client", killswitch_ack=True), [])

    def test_shared_card_has_no_private_key(self):
        text = render_shared_peer_card(self.peer)
        self.assertNotIn("PrivateKey", text)
        self.assertNotIn(self.client.private_key_b64, text)
        self.assertEqual(validate_config_text(text, kind="shared"), [])

    def test_private_key_in_shared_refused(self):
        poisoned = (f"[Peer]\nPublicKey = {self.client.public_key_b64}\n"
                    f"PrivateKey = {self.client.private_key_b64}\n"
                    "AllowedIPs = 10.93.0.2/32\n")
        errors = validate_config_text(poisoned, kind="shared")
        self.assertTrue(any("shared" in e for e in errors))

    def test_duplicate_peer_key_and_ip_in_text_refused(self):
        text = render_server_config(self.server.private_key_b64, self.reg)
        dupe = text + (f"\n[Peer]\nPublicKey = {self.client.public_key_b64}\n"
                       "AllowedIPs = 10.93.0.2/32\n")
        errors = validate_config_text(dupe, kind="server")
        self.assertTrue(any("duplicate public key" in e for e in errors))
        self.assertTrue(any("duplicate address" in e for e in errors))

    def test_two_private_keys_refused(self):
        text = render_client_config(self.peer, self.client.private_key_b64,
                                    self.server.public_key_b64,
                                    "example.invalid:51820")
        poisoned = text + f"\n[Peer]\nPrivateKey = {self.server.private_key_b64}\n"
        errors = validate_config_text(poisoned, kind="client")
        self.assertTrue(any("exactly 1 PrivateKey" in e for e in errors))

    def test_bad_mtu_keepalive_endpoint_dns_refused(self):
        base = render_client_config(self.peer, self.client.private_key_b64,
                                    self.server.public_key_b64,
                                    "example.invalid:51820")
        for bad in (base.replace("MTU = 1420", "MTU = 100"),
                    base.replace("PersistentKeepalive = 25",
                                 "PersistentKeepalive = 9999"),
                    base.replace("example.invalid:51820", "no-port"),
                    base.replace("DNS = 10.93.0.1", "DNS = not-an-ip")):
            self.assertNotEqual(validate_config_text(bad, kind="client"), [])

    def test_mtu_seat_arithmetic(self):
        self.assertEqual(recommend_mtu(1500), 1420)
        self.assertEqual(recommend_mtu(1492), 1412)  # PPPoE underlay
        with self.assertRaises(ValidationError):
            recommend_mtu(600)


class TestKillswitch(unittest.TestCase):
    def test_nftables_policy_drop_and_dns_guard(self):
        text = render_killswitch_nftables(endpoint_ip="203.0.113.7")
        # 203.0.113.0/24 is RFC 5737 TEST-NET-3: documentation only.
        self.assertIn("policy drop", text)
        self.assertIn('oifname "rr0" accept', text)
        self.assertIn("udp dport 53 drop", text)
        self.assertIn("tcp dport 853 drop", text)
        self.assertIn("DRY-RUN", text)

    def test_iptables_policy_drop_and_dns_guard(self):
        text = render_killswitch_iptables(endpoint_ip="203.0.113.7")
        self.assertIn("iptables -P OUTPUT DROP", text)
        self.assertIn("--dport 53 -j DROP", text)
        self.assertIn("DRY-RUN", text)


if __name__ == "__main__":
    unittest.main(verbosity=2)

# 93 — Live, Love, and let Love, Live.
