# 93
# "Method of Science, Aim of Religion."
# ROADRUNNER VoIP -- Slice C: SIP message builder/parser and SDP offer seat.
# XXII day of December, Dies Martis, Sol in Capricorn, 2026 e.v.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# SPDX: LicenseRef-EE-ARR-FR-1.2
#
# MECHANISM: RFC 3261 request builders (REGISTER / INVITE / ACK / BYE) and a
# strict parser (start line, headers, Content-Length verified against the
# body byte count). The INVITE builder takes an Authorization token from
# the owned-number registry and NO From parameter: the caller ID in From
# and P-Asserted-Identity is copied from the token, so an unowned number
# cannot be expressed at this API at all. Every interpolated value is
# screened for CR/LF and token-unsafe characters -- header injection is a
# spoofing road and it is closed by construction. SDP offers PCMU (0),
# PCMA (8), and opus (dynamic 111, codec seat NOT-SEATED), media address
# inside the Roadrunner VPN subnet only.
#
# DOCTRINE: identity is asserted exactly as far as proof carries it, and
# no farther. The stack renders messages; it opens no socket and places no
# call. Live transport is a later seat under separate authorization.
"""SIP (RFC 3261) builder/parser + SDP (RFC 4566) audio offer."""

from __future__ import annotations

import re
import uuid
from dataclasses import dataclass, field

from .netseat import validate_local_vpn_ip
from .registry import Authorization, GateRefusal, validate_e164
from .rtp import PT_OPUS, PT_PCMA, PT_PCMU

_METHODS = {"REGISTER", "INVITE", "ACK", "BYE", "CANCEL", "OPTIONS"}
_TOKEN_RE = re.compile(r"^[A-Za-z0-9\-._~!$&'()*+,;=:@%]+$")
_HOST_RE = re.compile(
    r"^(?=.{1,253}$)[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?"
    r"(?:\.[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?)*$"
)


def _screen(value: str, field_name: str) -> str:
    """Refuse CR/LF or whitespace in any interpolated header component."""
    if not isinstance(value, str) or not value or any(
        c in value for c in "\r\n \t"
    ):
        raise GateRefusal(
            code="HEADER_INJECTION_REFUSED",
            reasoning=f"{field_name} {value!r} contains whitespace or line breaks",
            proof="RFC 3261 header grammar; embedded CRLF forges headers (identity included)",
            lift=f"supply a single token-safe {field_name} with no spaces or line breaks",
        )
    return value


def _token(value: str, field_name: str) -> str:
    _screen(value, field_name)
    if not _TOKEN_RE.match(value):
        raise GateRefusal(
            code="HEADER_INJECTION_REFUSED",
            reasoning=f"{field_name} {value!r} carries characters outside the SIP token seat",
            proof="RFC 3261 token grammar",
            lift=f"supply a token-safe {field_name} (letters, digits, -._~ and friends)",
        )
    return value


def validate_registrar_host(host: str) -> str:
    """A bare hostname: no scheme, no port, no userinfo, no path."""
    _screen(host, "registrar host")
    if not _HOST_RE.match(host):
        raise GateRefusal(
            code="INVALID_REGISTRAR_HOST",
            reasoning=f"registrar host {host!r} is not a bare hostname",
            proof="scheme/port/userinfo smuggled into a host field reroutes identity and auth",
            lift="supply the provider registrar hostname alone, e.g. sip.example-provider.com",
        )
    return host


def _new_id(prefix: str) -> str:
    return f"{prefix}-{uuid.uuid4().hex}"


@dataclass
class SipMessage:
    """A SIP request or response: start line, ordered headers, body."""

    method: str | None = None
    request_uri: str | None = None
    status_code: int | None = None
    reason: str | None = None
    headers: list[tuple[str, str]] = field(default_factory=list)
    body: str = ""

    def header(self, name: str) -> str | None:
        for key, value in self.headers:
            if key.lower() == name.lower():
                return value
        return None

    def render(self) -> str:
        if self.method:
            start = f"{self.method} {self.request_uri} SIP/2.0"
        else:
            start = f"SIP/2.0 {self.status_code} {self.reason}"
        lines = [start]
        body_bytes = self.body.encode("utf-8")
        wrote_length = False
        for name, value in self.headers:
            _screen(name, "header name")
            if "\r" in value or "\n" in value:
                raise GateRefusal(
                    code="HEADER_INJECTION_REFUSED",
                    reasoning=f"header {name} value contains line breaks",
                    proof="RFC 3261 header grammar",
                    lift="render one header per value; never embed CRLF",
                )
            if name.lower() == "content-length":
                value = str(len(body_bytes))
                wrote_length = True
            lines.append(f"{name}: {value}")
        if not wrote_length:
            lines.append(f"Content-Length: {len(body_bytes)}")
        return "\r\n".join(lines) + "\r\n\r\n" + self.body

    @classmethod
    def parse(cls, text: str) -> "SipMessage":
        """Parse strictly: bad start line or lying Content-Length refuses."""
        if "\r\n\r\n" in text:
            head, body = text.split("\r\n\r\n", 1)
            lines = head.split("\r\n")
        elif "\n\n" in text:
            head, body = text.split("\n\n", 1)
            lines = head.split("\n")
        else:
            raise ValueError("SIP message has no header/body separator")
        if not lines or not lines[0]:
            raise ValueError("SIP message has no start line")
        start = lines[0]
        method = request_uri = reason = None
        status_code = None
        request_match = re.match(r"^([A-Z]+) (\S+) SIP/2\.0$", start)
        response_match = re.match(r"^SIP/2\.0 (\d{3})(?: (.*))?$", start)
        if request_match:
            method, request_uri = request_match.groups()
            if method not in _METHODS:
                raise ValueError(f"un-seated SIP method: {method}")
        elif response_match:
            status_code = int(response_match.group(1))
            reason = response_match.group(2) or ""
        else:
            raise ValueError(f"malformed SIP start line: {start!r}")
        headers: list[tuple[str, str]] = []
        for line in lines[1:]:
            if line[:1] in (" ", "\t"):
                raise ValueError("folded SIP headers are not seated in this parser")
            if ":" not in line:
                raise ValueError(f"malformed SIP header line: {line!r}")
            name, value = line.split(":", 1)
            headers.append((name.strip(), value.strip()))
        message = cls(
            method=method,
            request_uri=request_uri,
            status_code=status_code,
            reason=reason,
            headers=headers,
            body=body,
        )
        declared = message.header("Content-Length")
        if declared is not None:
            if not declared.isdigit() or int(declared) != len(body.encode("utf-8")):
                raise ValueError(
                    f"Content-Length {declared!r} does not match body "
                    f"({len(body.encode('utf-8'))} bytes)"
                )
        return message


# --------------------------------------------------------------------------
# SDP offer seat (RFC 4566): PCMU / PCMA / opus, media inside the tunnel
# --------------------------------------------------------------------------
_CODEC_LINES = {
    "PCMU": (PT_PCMU, "PCMU/8000"),
    "PCMA": (PT_PCMA, "PCMA/8000"),
    "OPUS": (PT_OPUS, "opus/48000/2"),
}


def build_sdp(
    *,
    local_vpn_ip: str,
    rtp_port: int,
    session_id: int,
    codecs: tuple[str, ...] = ("PCMU", "PCMA", "OPUS"),
) -> str:
    """Render an audio SDP offer. Media address must ride the tunnel."""
    ip = validate_local_vpn_ip(local_vpn_ip)
    if not 1024 <= rtp_port <= 65534 or rtp_port % 2:
        raise GateRefusal(
            code="INVALID_RTP_PORT",
            reasoning=f"RTP port {rtp_port} must be even, 1024-65534 (RTCP rides port+1)",
            proof="RFC 3550 port pairing convention",
            lift="choose an even RTP port, e.g. 4000",
        )
    if not codecs or any(c not in _CODEC_LINES for c in codecs):
        raise GateRefusal(
            code="UNSEATED_CODEC",
            reasoning=f"codecs {codecs!r} reach outside the seated offer",
            proof="seated offer: PCMU (0), PCMA (8), OPUS (111, codec NOT-SEATED)",
            lift="offer only seated codecs; seat a new codec with tests first",
        )
    payload_types = " ".join(str(_CODEC_LINES[c][0]) for c in codecs)
    lines = [
        "v=0",
        f"o=- {session_id} {session_id} IN IP4 {ip}",
        "s=Roadrunner VoIP",
        f"c=IN IP4 {ip}",
        "t=0 0",
        f"m=audio {rtp_port} RTP/AVP {payload_types}",
    ]
    for codec in codecs:
        pt, encoding = _CODEC_LINES[codec]
        lines.append(f"a=rtpmap:{pt} {encoding}")
        if codec == "OPUS":
            lines.append(f"a=fmtp:{pt} minptime=10;useinbandfec=1")
    lines += ["a=ptime:20", "a=sendrecv"]
    return "\r\n".join(lines) + "\r\n"


def parse_sdp(body: str) -> dict:
    """Extract the seats the tests and planner judge: address, port, codecs."""
    result: dict = {"codecs": {}}
    for line in body.replace("\r\n", "\n").split("\n"):
        if line.startswith("c=IN IP4 "):
            result["connection_ip"] = line.removeprefix("c=IN IP4 ").strip()
        elif line.startswith("m=audio "):
            parts = line.split()
            result["rtp_port"] = int(parts[1])
            result["payload_types"] = [int(p) for p in parts[3:]]
        elif line.startswith("a=rtpmap:"):
            pt, encoding = line.removeprefix("a=rtpmap:").split(None, 1)
            result["codecs"][int(pt)] = encoding.strip()
    return result


# --------------------------------------------------------------------------
# Request builders. INVITE/ACK/BYE demand the registry's Authorization.
# --------------------------------------------------------------------------
def _via(local_vpn_ip: str, branch: str, transport: str = "TLS") -> str:
    return f"SIP/2.0/{transport} {local_vpn_ip}:5061;branch={branch};rport"


def _require_authorization(authorization: Authorization) -> Authorization:
    if not isinstance(authorization, Authorization):
        raise GateRefusal(
            code="NO_AUTHORIZATION_TOKEN",
            reasoning="SIP identity builders accept only a registry Authorization token",
            proof="the token is issued solely for numbers proven owned in the registry",
            lift="authorize the call through OwnedNumberRegistry.authorize() first",
        )
    validate_e164(authorization.from_number, field="authorized From number")
    validate_e164(authorization.to_number, field="authorized destination")
    return authorization


def build_register(
    *,
    authorization: Authorization,
    registrar_host: str,
    local_vpn_ip: str,
    expires: int = 3600,
    call_id: str | None = None,
    branch: str | None = None,
    cseq: int = 1,
) -> SipMessage:
    """REGISTER the authorized number's AOR via the tunnel address.

    MECHANISM: digest authentication is a challenge/response seat for the
    live slice; no credential is rendered here, ever. The username seat
    lives in an environment variable named by the trunk config.
    """
    auth = _require_authorization(authorization)
    host = validate_registrar_host(registrar_host)
    ip = validate_local_vpn_ip(local_vpn_ip)
    if not 60 <= expires <= 86400:
        raise ValueError(f"REGISTER expires out of seat range: {expires}")
    aor = f"sip:{auth.from_number}@{host}"
    return SipMessage(
        method="REGISTER",
        request_uri=f"sip:{host}",
        headers=[
            ("Via", _via(ip, _token(branch or _new_id("z9hG4bK"), "branch"))),
            ("Max-Forwards", "70"),
            ("To", f"<{aor}>"),
            ("From", f"<{aor}>;tag={_token(_new_id('tag'), 'From tag')}"),
            ("Call-ID", _token(call_id or _new_id("call"), "Call-ID")),
            ("CSeq", f"{cseq} REGISTER"),
            ("Contact", f"<sip:{auth.from_number}@{ip}:5061;transport=tls>"),
            ("Expires", str(expires)),
        ],
    )


def build_invite(
    *,
    authorization: Authorization,
    registrar_host: str,
    local_vpn_ip: str,
    rtp_port: int = 4000,
    session_id: int = 1,
    codecs: tuple[str, ...] = ("PCMU", "PCMA", "OPUS"),
    call_id: str | None = None,
    branch: str | None = None,
    from_tag: str | None = None,
    cseq: int = 1,
) -> SipMessage:
    """INVITE whose caller ID comes from the token and nowhere else.

    There is deliberately no ``from_number`` parameter: what cannot be
    expressed cannot be spoofed through this API.
    """
    auth = _require_authorization(authorization)
    host = validate_registrar_host(registrar_host)
    ip = validate_local_vpn_ip(local_vpn_ip)
    body = build_sdp(
        local_vpn_ip=ip, rtp_port=rtp_port, session_id=session_id, codecs=codecs
    )
    return SipMessage(
        method="INVITE",
        request_uri=f"sip:{auth.to_number}@{host}",
        headers=[
            ("Via", _via(ip, _token(branch or _new_id("z9hG4bK"), "branch"))),
            ("Max-Forwards", "70"),
            ("To", f"<sip:{auth.to_number}@{host}>"),
            (
                "From",
                f"<sip:{auth.from_number}@{host}>"
                f";tag={_token(from_tag or _new_id('tag'), 'From tag')}",
            ),
            # Asserted identity equals the proven number; the provider
            # signs STIR/SHAKEN on its own evidence at its attestation seat.
            ("P-Asserted-Identity", f"<sip:{auth.from_number}@{host}>"),
            ("Call-ID", _token(call_id or _new_id("call"), "Call-ID")),
            ("CSeq", f"{cseq} INVITE"),
            ("Contact", f"<sip:{auth.from_number}@{ip}:5061;transport=tls>"),
            ("Content-Type", "application/sdp"),
        ],
        body=body,
    )


def _build_dialog_request(
    method: str,
    *,
    authorization: Authorization,
    registrar_host: str,
    local_vpn_ip: str,
    call_id: str,
    from_tag: str,
    to_tag: str,
    cseq: int,
    branch: str | None = None,
) -> SipMessage:
    auth = _require_authorization(authorization)
    host = validate_registrar_host(registrar_host)
    ip = validate_local_vpn_ip(local_vpn_ip)
    return SipMessage(
        method=method,
        request_uri=f"sip:{auth.to_number}@{host}",
        headers=[
            ("Via", _via(ip, _token(branch or _new_id("z9hG4bK"), "branch"))),
            ("Max-Forwards", "70"),
            ("To", f"<sip:{auth.to_number}@{host}>;tag={_token(to_tag, 'To tag')}"),
            (
                "From",
                f"<sip:{auth.from_number}@{host}>;tag={_token(from_tag, 'From tag')}",
            ),
            ("Call-ID", _token(call_id, "Call-ID")),
            ("CSeq", f"{cseq} {method}"),
        ],
    )


def build_ack(**kwargs) -> SipMessage:
    """ACK inside the authorized dialog (same CSeq as the INVITE)."""
    return _build_dialog_request("ACK", **kwargs)


def build_bye(**kwargs) -> SipMessage:
    """BYE inside the authorized dialog (CSeq advanced by the caller)."""
    return _build_dialog_request("BYE", **kwargs)


# 93 -- Live, Love, and let Love, Live.
