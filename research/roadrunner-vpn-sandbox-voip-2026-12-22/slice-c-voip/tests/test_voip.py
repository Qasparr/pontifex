# 93
# "Method of Science, Aim of Religion."
# ROADRUNNER VoIP -- Slice C: test battery (stdlib unittest, no network).
# XXII day of December, Dies Martis, Sol in Capricorn, 2026 e.v.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# SPDX: LicenseRef-EE-ARR-FR-1.2
#
# MECHANISM: every gate is tested from the refusing side first -- unowned,
# expired, C-attested, over-attested, injected, off-tunnel, cleartext --
# then the lawful road is proven end-to-end as a dry-run plan. Codec
# vectors pin silence and full-scale; jitter tests pin reorder, duplicate,
# late, loss, and sequence wraparound. A source scan proves no socket,
# DNS, or HTTP client is imported anywhere in the package.
#
# DOCTRINE: a gate that has never been seen to refuse is a claim. These
# tests are the refusal, witnessed.
"""Slice C tests: fail-closed gate first, lawful dry-run second."""

import json
import pathlib
import struct
import sys
import unittest
from datetime import datetime, timedelta, timezone

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))

from roadrunner_voip import (  # noqa: E402
    Attestation,
    GateRefusal,
    JitterBuffer,
    OwnedNumber,
    OwnedNumberRegistry,
    ProofType,
    RtpPacket,
    SipMessage,
    TrunkConfig,
    alaw_decode_sample,
    alaw_encode_pcm16,
    alaw_encode_sample,
    build_ack,
    build_bye,
    build_invite,
    build_register,
    build_sdp,
    mulaw_decode_sample,
    mulaw_decode_to_pcm16,
    mulaw_encode_pcm16,
    mulaw_encode_sample,
    parse_sdp,
    plan_call,
    render_trunk_config,
    validate_e164,
    validate_local_vpn_ip,
)

NOW = datetime(2026, 12, 22, 9, 13, tzinfo=timezone.utc)
OWNED_A = "+13135550123"  # fictional 555-01xx seat for tests
OWNED_B = "+13135550124"
DEST = "+13135550199"


def entry(number=OWNED_A, proof=ProofType.CARRIER_DID, att=Attestation.A,
          verified=NOW - timedelta(days=30), expires=NOW + timedelta(days=335),
          ref="test-proof-ref-001", provider="Test Carrier"):
    return OwnedNumber(
        number=number, proof_type=proof, proof_reference=ref,
        provider=provider, verified_at=verified, expires_at=expires,
        attestation=att,
    )


def registry():
    reg = OwnedNumberRegistry()
    reg.add(entry())
    reg.add(entry(number=OWNED_B, proof=ProofType.PROVIDER_VERIFIED_CALLER_ID,
                  att=Attestation.B, ref="test-verified-record-002"))
    return reg


def trunk():
    return TrunkConfig(
        provider_name="Example SIP Trunk Co.",
        registrar_host="sip.example-provider.com",
        local_vpn_ip="10.93.0.2",
    )


class TestE164(unittest.TestCase):
    def test_valid(self):
        for number in ("+13135550123", "+442071234567", "+81312345678"):
            self.assertEqual(validate_e164(number), number)

    def test_invalid_refused(self):
        for number in ("3135550123", "0013135550123", "+0 313", "+1 313 555 0123",
                       "+1313555012345678", "", "+abc", None, 13135550123):
            with self.assertRaises(GateRefusal, msg=repr(number)):
                validate_e164(number)


class TestRegistryGate(unittest.TestCase):
    def test_authorize_owned_a_and_b(self):
        reg = registry()
        auth_a = reg.authorize(OWNED_A, DEST, now=NOW)
        self.assertEqual(auth_a.attestation, Attestation.A)
        auth_b = reg.authorize(OWNED_B, DEST, now=NOW)
        self.assertEqual(auth_b.attestation, Attestation.B)
        self.assertEqual(auth_b.proof_type, ProofType.PROVIDER_VERIFIED_CALLER_ID)

    def test_unowned_from_refused_fail_closed(self):
        with self.assertRaises(GateRefusal) as caught:
            registry().authorize("+12025550100", DEST, now=NOW)
        self.assertEqual(caught.exception.code, "UNOWNED_CALLER_ID")
        # Gate law: reasoning, proof, and lift all ride the refusal.
        self.assertTrue(caught.exception.reasoning)
        self.assertIn("227(e)", caught.exception.proof)
        self.assertTrue(caught.exception.lift)

    def test_expired_proof_refused(self):
        reg = OwnedNumberRegistry()
        reg.add(entry(expires=NOW - timedelta(seconds=1)))
        with self.assertRaises(GateRefusal) as caught:
            reg.authorize(OWNED_A, DEST, now=NOW)
        self.assertEqual(caught.exception.code, "PROOF_EXPIRED")

    def test_not_yet_verified_refused(self):
        reg = OwnedNumberRegistry()
        reg.add(entry(verified=NOW + timedelta(days=1),
                      expires=NOW + timedelta(days=365)))
        with self.assertRaises(GateRefusal) as caught:
            reg.authorize(OWNED_A, DEST, now=NOW)
        self.assertEqual(caught.exception.code, "PROOF_NOT_YET_VALID")

    def test_c_attestation_refused_at_door(self):
        with self.assertRaises(GateRefusal) as caught:
            entry(att=Attestation.C)
        self.assertEqual(caught.exception.code, "C_ATTESTATION_REFUSED")

    def test_over_attestation_refused(self):
        with self.assertRaises(GateRefusal) as caught:
            entry(proof=ProofType.PROVIDER_VERIFIED_CALLER_ID, att=Attestation.A)
        self.assertEqual(caught.exception.code, "OVER_ATTESTATION")

    def test_missing_proof_reference_refused(self):
        with self.assertRaises(GateRefusal):
            entry(ref="  ")

    def test_duplicate_refused(self):
        reg = registry()
        with self.assertRaises(GateRefusal):
            reg.add(entry())

    def test_naive_timestamp_refused(self):
        with self.assertRaises(GateRefusal):
            entry(verified=datetime(2026, 1, 1))

    def test_example_file_is_expired_by_design(self):
        path = (pathlib.Path(__file__).resolve().parents[1]
                / "examples" / "owned-numbers.example.json")
        data = json.loads(path.read_text())
        reg = OwnedNumberRegistry.from_records(data["numbers"])
        self.assertEqual(len(reg), 3)
        with self.assertRaises(GateRefusal) as caught:
            reg.authorize(OWNED_A, DEST, now=NOW)
        self.assertEqual(caught.exception.code, "PROOF_EXPIRED")


class TestSip(unittest.TestCase):
    def setUp(self):
        self.auth = registry().authorize(OWNED_A, DEST, now=NOW)

    def test_invite_identity_from_token_only(self):
        invite = build_invite(authorization=self.auth,
                              registrar_host="sip.example-provider.com",
                              local_vpn_ip="10.93.0.2",
                              call_id="call-1", branch="z9hG4bK-1",
                              from_tag="tag-1")
        text = invite.render()
        self.assertIn(f"From: <sip:{OWNED_A}@sip.example-provider.com>;tag=tag-1", text)
        self.assertIn(f"P-Asserted-Identity: <sip:{OWNED_A}@sip.example-provider.com>", text)
        self.assertIn(f"INVITE sip:{DEST}@sip.example-provider.com SIP/2.0", text)
        parsed = SipMessage.parse(text)
        self.assertEqual(parsed.method, "INVITE")
        sdp = parse_sdp(parsed.body)
        self.assertEqual(sdp["connection_ip"], "10.93.0.2")
        self.assertEqual(sdp["payload_types"], [0, 8, 111])
        self.assertEqual(sdp["codecs"][0], "PCMU/8000")
        self.assertEqual(sdp["codecs"][8], "PCMA/8000")
        self.assertEqual(sdp["codecs"][111], "opus/48000/2")

    def test_invite_has_no_from_parameter(self):
        # The spoofing road is unexpressible: no from_number kwarg exists.
        with self.assertRaises(TypeError):
            build_invite(authorization=self.auth, from_number="+12025550100",
                         registrar_host="sip.example-provider.com",
                         local_vpn_ip="10.93.0.2")

    def test_invite_without_token_refused(self):
        with self.assertRaises(GateRefusal):
            build_invite(authorization=OWNED_A,
                         registrar_host="sip.example-provider.com",
                         local_vpn_ip="10.93.0.2")

    def test_header_injection_refused(self):
        for kwargs in ({"call_id": "x\r\nFrom: <sip:+12025550100@evil.example>"},
                       {"from_tag": "a b"},
                       {"branch": "z\r\nP-Asserted-Identity: <sip:+1@evil>"}):
            with self.assertRaises(GateRefusal, msg=str(kwargs)):
                build_invite(authorization=self.auth,
                             registrar_host="sip.example-provider.com",
                             local_vpn_ip="10.93.0.2", **kwargs)

    def test_registrar_host_smuggling_refused(self):
        for host in ("sip.example.com:5060", "user@sip.example.com",
                     "sip://sip.example.com", "sip.example.com/path"):
            with self.assertRaises(GateRefusal, msg=host):
                build_invite(authorization=self.auth, registrar_host=host,
                             local_vpn_ip="10.93.0.2")

    def test_register_ack_bye_roundtrip(self):
        register = build_register(authorization=self.auth,
                                  registrar_host="sip.example-provider.com",
                                  local_vpn_ip="10.93.0.2",
                                  call_id="reg-1", branch="z9hG4bK-reg")
        parsed = SipMessage.parse(register.render())
        self.assertEqual(parsed.method, "REGISTER")
        self.assertIn("10.93.0.2", parsed.header("Contact"))
        for builder, method in ((build_ack, "ACK"), (build_bye, "BYE")):
            msg = builder(authorization=self.auth,
                          registrar_host="sip.example-provider.com",
                          local_vpn_ip="10.93.0.2", call_id="call-1",
                          from_tag="tag-1", to_tag="tag-2", cseq=2)
            parsed = SipMessage.parse(msg.render())
            self.assertEqual(parsed.method, method)
            self.assertIn(OWNED_A, parsed.header("From"))

    def test_parser_refuses_lying_content_length(self):
        invite = build_invite(authorization=self.auth,
                              registrar_host="sip.example-provider.com",
                              local_vpn_ip="10.93.0.2")
        text = invite.render().replace(
            f"Content-Length: {len(invite.body.encode())}", "Content-Length: 1")
        with self.assertRaises(ValueError):
            SipMessage.parse(text)

    def test_parser_response(self):
        msg = SipMessage.parse(
            "SIP/2.0 200 OK\r\nCall-ID: call-1\r\nContent-Length: 0\r\n\r\n")
        self.assertEqual(msg.status_code, 200)

    def test_sdp_off_tunnel_and_odd_port_refused(self):
        with self.assertRaises(GateRefusal):
            build_sdp(local_vpn_ip="192.168.1.50", rtp_port=4000, session_id=1)
        with self.assertRaises(GateRefusal):
            build_sdp(local_vpn_ip="10.93.0.2", rtp_port=4001, session_id=1)


class TestVpnSeat(unittest.TestCase):
    def test_inside_subnet(self):
        self.assertEqual(validate_local_vpn_ip("10.93.0.1"), "10.93.0.1")
        self.assertEqual(validate_local_vpn_ip("10.93.0.254"), "10.93.0.254")

    def test_outside_and_unusable_refused(self):
        for address in ("10.93.1.2", "192.168.0.2", "8.8.8.8",
                        "10.93.0.0", "10.93.0.255", "not-an-ip"):
            with self.assertRaises(GateRefusal, msg=address):
                validate_local_vpn_ip(address)


class TestG711(unittest.TestCase):
    def test_mulaw_vectors(self):
        self.assertEqual(mulaw_encode_sample(0), 0xFF)       # silence
        self.assertEqual(mulaw_decode_sample(0xFF), 0)
        self.assertEqual(mulaw_encode_sample(32635), 0x80)   # full-scale +
        self.assertEqual(mulaw_decode_sample(0x80), 32124)
        self.assertEqual(mulaw_decode_sample(0x00), -32124)  # full-scale -

    def test_alaw_vectors(self):
        self.assertEqual(alaw_encode_sample(0), 0xD5)        # silence
        self.assertEqual(alaw_decode_sample(0xD5), 8)
        self.assertEqual(alaw_decode_sample(0x55), -8)

    def test_roundtrip_bounded_error(self):
        for encode, decode in ((mulaw_encode_sample, mulaw_decode_sample),
                               (alaw_encode_sample, alaw_decode_sample)):
            for sample in range(-32000, 32001, 997):
                error = abs(decode(encode(sample)) - sample)
                # Companding step grows with magnitude; bound is relative.
                self.assertLessEqual(error, max(64, abs(sample) // 16),
                                     msg=f"{sample} err {error}")

    def test_frame_helpers(self):
        pcm = struct.pack("<160h", *([0] * 160))  # 20 ms silence at 8 kHz
        frame = mulaw_encode_pcm16(pcm)
        self.assertEqual(frame, bytes([0xFF]) * 160)
        self.assertEqual(mulaw_decode_to_pcm16(frame), pcm)
        self.assertEqual(alaw_encode_pcm16(pcm), bytes([0xD5]) * 160)
        with self.assertRaises(ValueError):
            mulaw_encode_pcm16(b"\x00")  # half a sample


class TestRtp(unittest.TestCase):
    def test_roundtrip(self):
        packet = RtpPacket(payload_type=0, sequence=65535, timestamp=160000,
                           ssrc=0xDEADBEEF, payload=bytes([0xFF]) * 160,
                           marker=True)
        parsed = RtpPacket.from_bytes(packet.to_bytes())
        self.assertEqual(parsed, packet)
        self.assertEqual(len(packet.to_bytes()), 12 + 160)

    def test_parse_refuses_garbage(self):
        with self.assertRaises(ValueError):
            RtpPacket.from_bytes(b"\x80\x00\x00")          # truncated
        bad_version = bytearray(RtpPacket(0, 1, 0, 1, b"x").to_bytes())
        bad_version[0] = 0x40                              # version 1
        with self.assertRaises(ValueError):
            RtpPacket.from_bytes(bytes(bad_version))

    def test_parse_csrc_and_padding(self):
        packet = RtpPacket(payload_type=8, sequence=7, timestamp=80, ssrc=1,
                           payload=b"abcd", csrcs=(111, 222))
        self.assertEqual(RtpPacket.from_bytes(packet.to_bytes()), packet)
        raw = bytearray(RtpPacket(0, 1, 0, 1, b"ab").to_bytes())
        raw[0] |= 0x20                                     # padding bit
        raw += b"\x00\x02"                                 # 2 pad bytes
        self.assertEqual(RtpPacket.from_bytes(bytes(raw)).payload, b"ab")


def pkt(seq):
    return RtpPacket(payload_type=0, sequence=seq, timestamp=seq * 160,
                     ssrc=42, payload=bytes([0xFF]) * 160)


class TestJitterBuffer(unittest.TestCase):
    def test_reorder(self):
        buf = JitterBuffer(target_depth=3)
        for seq in (10, 12, 11, 13):
            self.assertTrue(buf.push(pkt(seq)))
        self.assertEqual([buf.pop().sequence for _ in range(4)],
                         [10, 11, 12, 13])

    def test_duplicate_and_late_dropped(self):
        buf = JitterBuffer()
        buf.push(pkt(5))
        self.assertFalse(buf.push(pkt(5)))
        self.assertEqual(buf.duplicates, 1)
        self.assertEqual(buf.pop().sequence, 5)
        self.assertFalse(buf.push(pkt(5)))  # already played past
        self.assertEqual(buf.late, 1)

    def test_loss_declared_at_depth(self):
        buf = JitterBuffer(target_depth=2)
        buf.push(pkt(20))
        self.assertEqual(buf.pop().sequence, 20)
        buf.push(pkt(22))
        self.assertIsNone(buf.pop())        # depth 1: still waiting for 21
        self.assertEqual(buf.lost_declared, 0)
        buf.push(pkt(23))
        self.assertIsNone(buf.pop())        # depth 2: 21 declared lost
        self.assertEqual(buf.lost_declared, 1)
        self.assertEqual(buf.pop().sequence, 22)

    def test_wraparound(self):
        buf = JitterBuffer()
        for seq in (65534, 0, 65535, 1):
            buf.push(pkt(seq))
        self.assertEqual([buf.pop().sequence for _ in range(4)],
                         [65534, 65535, 0, 1])


class TestTrunkAndPlan(unittest.TestCase):
    def test_render_has_env_seats_no_secrets(self):
        text = render_trunk_config(trunk())
        self.assertIn("${ROADRUNNER_SIP_USERNAME}", text)
        self.assertIn("${ROADRUNNER_SIP_PASSWORD}", text)
        self.assertIn("bind_address = 10.93.0.2", text)
        self.assertIn("caller_id_policy = owned_registry_only", text)
        self.assertIn("dry_run = true", text)

    def test_cleartext_and_off_tunnel_refused(self):
        with self.assertRaises(GateRefusal):
            TrunkConfig(provider_name="X", registrar_host="sip.example.com",
                        local_vpn_ip="10.93.0.2", transport="udp")
        with self.assertRaises(GateRefusal):
            TrunkConfig(provider_name="X", registrar_host="sip.example.com",
                        local_vpn_ip="192.168.1.2")

    def test_literal_credential_seat_refused(self):
        with self.assertRaises(GateRefusal):
            TrunkConfig(provider_name="X", registrar_host="sip.example.com",
                        local_vpn_ip="10.93.0.2",
                        password_env="hunter2-not-an-env-name")

    def test_dry_run_plan_end_to_end(self):
        plan = plan_call(registry=registry(), trunk=trunk(),
                         from_number=OWNED_B, to_number=DEST, now=NOW)
        self.assertTrue(plan.dry_run)
        self.assertFalse(plan.live)
        self.assertEqual(plan.attestation, "B")
        self.assertIn("REGISTER", plan.register_message)
        self.assertIn(f"From: <sip:{OWNED_B}@", plan.invite_message)
        self.assertEqual(plan.network["vpn_subnet"], "10.93.0.0/24")
        self.assertEqual(plan.rtp["rtcp_port"], plan.rtp["rtp_port"] + 1)
        self.assertTrue(any("no socket opened" in s for s in plan.steps))
        as_dict = plan.to_dict()
        self.assertEqual(as_dict["from_number"], OWNED_B)
        json.dumps(as_dict)  # plan is serializable evidence

    def test_plan_unowned_from_refused(self):
        with self.assertRaises(GateRefusal) as caught:
            plan_call(registry=registry(), trunk=trunk(),
                      from_number="+12025550100", to_number=DEST, now=NOW)
        self.assertEqual(caught.exception.code, "UNOWNED_CALLER_ID")

    def test_plan_emergency_and_premium_refused(self):
        for dest, code in (("911", "EMERGENCY_NOT_SEATED"),
                           ("+19005550100", "PREMIUM_DESTINATION_REFUSED")):
            with self.assertRaises(GateRefusal) as caught:
                plan_call(registry=registry(), trunk=trunk(),
                          from_number=OWNED_A, to_number=dest, now=NOW)
            self.assertEqual(caught.exception.code, code)


class TestNoNetworkByConstruction(unittest.TestCase):
    def test_package_imports_no_network_modules(self):
        package = pathlib.Path(__file__).resolve().parents[1] / "roadrunner_voip"
        banned = ("import socket", "import urllib", "import http",
                  "import requests", "socket.", "urlopen")
        for path in sorted(package.glob("*.py")):
            source = path.read_text()
            for needle in banned:
                self.assertNotIn(needle, source, msg=f"{path.name}: {needle}")


if __name__ == "__main__":
    unittest.main(verbosity=2)

# 93 -- Live, Love, and let Love, Live.
