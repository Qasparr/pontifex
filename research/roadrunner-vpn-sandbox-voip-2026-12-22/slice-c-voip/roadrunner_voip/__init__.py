# 93
# "Method of Science, Aim of Religion."
# ROADRUNNER VoIP -- Slice C: package seat.
# XXII day of December, Dies Martis, Sol in Capricorn, 2026 e.v.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# SPDX: LicenseRef-EE-ARR-FR-1.2
#
# MECHANISM: one import surface for the registry gate, SIP/SDP builders,
# RTP/G.711/jitter media seat, VPN bind seat, and trunk planner. Stdlib
# only; no sockets anywhere in the package.
#
# DOCTRINE: identity first, then signaling, then media -- the export order
# is the call order, and the gate stands at the head of it.
"""Roadrunner VoIP Slice C: lawful caller ID by construction, dry-run only."""

from .netseat import VPN_SUBNET, validate_local_vpn_ip
from .registry import (
    Attestation,
    Authorization,
    GateRefusal,
    OwnedNumber,
    OwnedNumberRegistry,
    ProofType,
    validate_e164,
)
from .rtp import (
    JitterBuffer,
    RtpPacket,
    alaw_decode_sample,
    alaw_decode_to_pcm16,
    alaw_encode_pcm16,
    alaw_encode_sample,
    mulaw_decode_sample,
    mulaw_decode_to_pcm16,
    mulaw_encode_pcm16,
    mulaw_encode_sample,
)
from .sip import (
    SipMessage,
    build_ack,
    build_bye,
    build_invite,
    build_register,
    build_sdp,
    parse_sdp,
)
from .trunk import CallPlan, TrunkConfig, plan_call, render_trunk_config

__all__ = [
    "VPN_SUBNET",
    "validate_local_vpn_ip",
    "Attestation",
    "Authorization",
    "GateRefusal",
    "OwnedNumber",
    "OwnedNumberRegistry",
    "ProofType",
    "validate_e164",
    "JitterBuffer",
    "RtpPacket",
    "alaw_decode_sample",
    "alaw_decode_to_pcm16",
    "alaw_encode_pcm16",
    "alaw_encode_sample",
    "mulaw_decode_sample",
    "mulaw_decode_to_pcm16",
    "mulaw_encode_pcm16",
    "mulaw_encode_sample",
    "SipMessage",
    "build_ack",
    "build_bye",
    "build_invite",
    "build_register",
    "build_sdp",
    "parse_sdp",
    "CallPlan",
    "TrunkConfig",
    "plan_call",
    "render_trunk_config",
]

# 93 -- Live, Love, and let Love, Live.
