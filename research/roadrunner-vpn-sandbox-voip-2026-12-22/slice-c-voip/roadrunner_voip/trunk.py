# 93
# "Method of Science, Aim of Religion."
# ROADRUNNER VoIP -- Slice C: SIP trunk road spec and dry-run call planner.
# XXII day of December, Dies Martis, Sol in Capricorn, 2026 e.v.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# SPDX: LicenseRef-EE-ARR-FR-1.2
#
# MECHANISM: a generic provider-trunk configuration rendered as text with
# credential SEATS, not credentials: the config names environment variables
# (ROADRUNNER_SIP_USERNAME / ROADRUNNER_SIP_PASSWORD by default) and the
# renderer emits ${...} placeholders. There is no password field on the
# dataclass, so a secret cannot be committed through this road. Transport
# is TLS-only and the bind/media address must sit inside the Roadrunner
# VPN subnet 10.93.0.0/24, so registration and media ride the tunnel.
# plan_call() runs the full gate (registry authorize -> REGISTER -> INVITE
# with SDP -> RTP parameters) and returns a dry-run plan: no socket, no
# DNS, no live call, by construction.
#
# DOCTRINE: the provider road is charted before it is traveled. A trunk
# account, verified numbers, E911 registration, and live credentials are
# NOT-SEATED seats with named lifts; the plan prints them instead of
# pretending the road is already open. Emergency destinations are refused
# in the planner until E911 is seated -- a VoIP line that cannot tell
# dispatch where it is must not pretend to be an emergency line.
"""Generic SIP trunk config rendering + dry-run call plan (no live calls)."""

from __future__ import annotations

import re
from dataclasses import dataclass
from datetime import datetime

from .netseat import VPN_SUBNET, validate_local_vpn_ip
from .registry import GateRefusal, OwnedNumberRegistry
from .sip import build_invite, build_register, parse_sdp, validate_registrar_host

_ENV_NAME_RE = re.compile(r"^[A-Z][A-Z0-9_]{2,63}$")
_CODECS = ("PCMU", "PCMA", "OPUS")

# MECHANISM: destinations refused before the registry is even consulted.
_EMERGENCY = {"911", "112", "999", "000", "+1911", "911#"}


@dataclass(frozen=True)
class TrunkConfig:
    """Generic SIP trunk seat. Credentials exist only as env-var names."""

    provider_name: str
    registrar_host: str
    local_vpn_ip: str
    registrar_port: int = 5061
    transport: str = "tls"
    username_env: str = "ROADRUNNER_SIP_USERNAME"
    password_env: str = "ROADRUNNER_SIP_PASSWORD"
    codecs: tuple[str, ...] = _CODECS

    def __post_init__(self) -> None:
        if not self.provider_name or any(
            c in self.provider_name for c in "\r\n"
        ):
            raise GateRefusal(
                code="INVALID_PROVIDER_NAME",
                reasoning="provider_name must be a single line of text",
                proof="the name renders into config comments; line breaks forge config",
                lift="name the provider plainly, e.g. 'Example SIP Trunk Co.'",
            )
        validate_registrar_host(self.registrar_host)
        validate_local_vpn_ip(self.local_vpn_ip)
        if not 1 <= self.registrar_port <= 65535:
            raise ValueError(f"registrar_port out of range: {self.registrar_port}")
        # DOCTRINE: digest credentials and caller-ID assertions never ride
        # cleartext signaling on this road. UDP/TCP are refused, not warned.
        if self.transport != "tls":
            raise GateRefusal(
                code="CLEARTEXT_TRANSPORT_REFUSED",
                reasoning=f"transport {self.transport!r} would expose signaling and credentials",
                proof="SIP digest + identity headers require confidentiality (RFC 3261 §26)",
                lift="use TLS (port 5061) to the provider registrar",
            )
        for field_name, env_name in (
            ("username_env", self.username_env),
            ("password_env", self.password_env),
        ):
            if not _ENV_NAME_RE.match(env_name or ""):
                raise GateRefusal(
                    code="INVALID_ENV_SEAT",
                    reasoning=(
                        f"{field_name} {env_name!r} is not an environment-variable "
                        "NAME; literal credentials are never seated in config"
                    ),
                    proof="secrets in committed config are secrets published",
                    lift="name an env var, e.g. ROADRUNNER_SIP_PASSWORD; set its value outside the repo",
                )
        if self.username_env == self.password_env:
            raise ValueError("username_env and password_env must differ")
        if not self.codecs or any(c not in _CODECS for c in self.codecs):
            raise GateRefusal(
                code="UNSEATED_CODEC",
                reasoning=f"codecs {self.codecs!r} reach outside the seated offer",
                proof="seated offer: PCMU, PCMA, OPUS (opus codec NOT-SEATED)",
                lift="seat codecs with tests before offering them",
            )


def render_trunk_config(config: TrunkConfig) -> str:
    """Render generic trunk config text. Placeholders only, never secrets."""
    codec_names = {"PCMU": "ulaw", "PCMA": "alaw", "OPUS": "opus"}
    lines = [
        "# Roadrunner VoIP -- generic SIP trunk seat (Slice C, dry-run)",
        f"# Provider: {config.provider_name}",
        "# Credentials are environment-variable seats; values never render here.",
        "[roadrunner-trunk]",
        f"registrar = {config.registrar_host}",
        f"registrar_port = {config.registrar_port}",
        f"transport = {config.transport}",
        f"bind_address = {config.local_vpn_ip}  ; inside {VPN_SUBNET}, rides the tunnel",
        f"media_address = {config.local_vpn_ip}",
        f"username = ${{{config.username_env}}}",
        f"password = ${{{config.password_env}}}",
        "codecs = " + ",".join(codec_names[c] for c in config.codecs),
        "caller_id_policy = owned_registry_only",
        "attestation_required = A_or_B",
        "p_asserted_identity = proven_number_only",
        "dry_run = true  ; live calls require a later, separately authorized slice",
        "e911 = not_seated  ; emergency calling refused until E911 is registered",
    ]
    return "\n".join(lines) + "\n"


@dataclass(frozen=True)
class CallPlan:
    """A complete dry-run: gate verdict, messages, media, network path."""

    dry_run: bool
    live: bool
    from_number: str
    to_number: str
    attestation: str
    proof_type: str
    provider: str
    steps: tuple[str, ...]
    register_message: str
    invite_message: str
    rtp: dict
    network: dict
    not_seated: tuple[str, ...]

    def to_dict(self) -> dict:
        return {
            "dry_run": self.dry_run,
            "live": self.live,
            "from_number": self.from_number,
            "to_number": self.to_number,
            "attestation": self.attestation,
            "proof_type": self.proof_type,
            "provider": self.provider,
            "steps": list(self.steps),
            "register_message": self.register_message,
            "invite_message": self.invite_message,
            "rtp": self.rtp,
            "network": self.network,
            "not_seated": list(self.not_seated),
        }


def plan_call(
    *,
    registry: OwnedNumberRegistry,
    trunk: TrunkConfig,
    from_number: str,
    to_number: str,
    now: datetime | None = None,
    rtp_port: int = 4000,
    session_id: int = 1,
    call_id: str = "roadrunner-dry-run-call",
    branch: str = "z9hG4bK-roadrunner-dry-run",
    from_tag: str = "roadrunner-tag",
) -> CallPlan:
    """Plan one call end-to-end without touching a network.

    MECHANISM: emergency and premium destinations refuse first; then the
    registry gate decides identity; only then are REGISTER/INVITE rendered.
    Deterministic ids by default so a plan can be diffed and audited.
    """
    if to_number in _EMERGENCY:
        raise GateRefusal(
            code="EMERGENCY_NOT_SEATED",
            reasoning=f"destination {to_number!r} is an emergency number and E911 is not seated",
            proof="VoIP emergency calling requires registered location (E911) with the provider",
            lift="register E911 location with the provider and seat it in the trunk config first",
        )
    if to_number.startswith("+1900"):
        raise GateRefusal(
            code="PREMIUM_DESTINATION_REFUSED",
            reasoning=f"destination {to_number} is a NANP premium-rate (900) number",
            proof="house seat: premium-rate outbound is refused by construction",
            lift="a deliberate, separately authorized premium-call seat (none exists)",
        )
    authorization = registry.authorize(from_number, to_number, now=now)
    register = build_register(
        authorization=authorization,
        registrar_host=trunk.registrar_host,
        local_vpn_ip=trunk.local_vpn_ip,
        call_id=f"{call_id}-register",
        branch=f"{branch}-register",
    )
    invite = build_invite(
        authorization=authorization,
        registrar_host=trunk.registrar_host,
        local_vpn_ip=trunk.local_vpn_ip,
        rtp_port=rtp_port,
        session_id=session_id,
        codecs=trunk.codecs,
        call_id=call_id,
        branch=branch,
        from_tag=from_tag,
    )
    sdp = parse_sdp(invite.body)
    steps = (
        f"1. Gate: {authorization.from_number} proven owned "
        f"({authorization.proof_type.value} via {authorization.provider}), "
        f"attestation seat {authorization.attestation.value}",
        f"2. REGISTER AOR sip:{authorization.from_number}@{trunk.registrar_host} "
        f"over TLS from {trunk.local_vpn_ip} (inside {VPN_SUBNET}, rides the tunnel); "
        "digest challenge answered from env-var seats at live time",
        f"3. INVITE sip:{authorization.to_number}@{trunk.registrar_host} with "
        "From/P-Asserted-Identity copied from the authorization token only",
        f"4. SDP offer: audio RTP port {sdp['rtp_port']} at {sdp['connection_ip']}, "
        f"codecs {sdp['codecs']}, ptime 20 ms",
        "5. Media (live seat, not run): RTP G.711 frames through the jitter "
        "buffer; SRTP keying NOT-SEATED",
        "6. Teardown (live seat, not run): ACK on answer, BYE to close, "
        "CSeq advanced inside the authorized dialog",
        "DRY-RUN: no socket opened, no DNS resolved, no call placed.",
    )
    return CallPlan(
        dry_run=True,
        live=False,
        from_number=authorization.from_number,
        to_number=authorization.to_number,
        attestation=authorization.attestation.value,
        proof_type=authorization.proof_type.value,
        provider=authorization.provider,
        steps=steps,
        register_message=register.render(),
        invite_message=invite.render(),
        rtp={
            "local_ip": trunk.local_vpn_ip,
            "rtp_port": sdp["rtp_port"],
            "rtcp_port": sdp["rtp_port"] + 1,
            "codecs": {str(pt): name for pt, name in sdp["codecs"].items()},
            "ptime_ms": 20,
            "samples_per_frame_8khz": 160,
        },
        network={
            "vpn_subnet": str(VPN_SUBNET),
            "bind_address": trunk.local_vpn_ip,
            "registrar": trunk.registrar_host,
            "registrar_port": trunk.registrar_port,
            "transport": trunk.transport,
            "path": (
                f"{trunk.local_vpn_ip} -> Roadrunner VPN tunnel -> "
                f"{trunk.registrar_host}:{trunk.registrar_port}/TLS"
            ),
        },
        not_seated=(
            "live provider trunk account and credentials (env-var seats only)",
            "digest-auth challenge/response against a real registrar",
            "E911 registered location (emergency destinations refused)",
            "SRTP media encryption keying (SDES/DTLS-SRTP)",
            "opus codec encode/decode (SDP seat only)",
            "NAT traversal beyond the tunnel bind (ICE/STUN/TURN)",
            "AVD/hardware audio path (Roadrunner AS hardware sandbox slice)",
        ),
    )


# 93 -- Live, Love, and let Love, Live.
