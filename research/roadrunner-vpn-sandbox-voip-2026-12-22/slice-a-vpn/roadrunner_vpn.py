#!/usr/bin/env python3
# 93
# ROADRUNNER VPN — Slice A: WireGuard config, keys, registry, killswitch
# "Method of Science, Aim of Religion."
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XXII day of December, Dies Martis, Sol in Capricorn,
# Anno V:xii e.n. (2026 e.v.)  [2026-12-22, America/Detroit]
# Classification: Enterprise - Educational - Research & Development
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# SPDX: LicenseRef-EE-ARR-FR-1.2
# Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
# Rights Reserved, Without Prejudice. Right of claim hereby reserved and
# coined under the authority of the Living Man.
#
# DOCTRINE: Roadrunner, as defined by the founder 2026-12-22 04:13 EST,
# is VPN + sandbox AVD-as-hardware + VoIP. This slice builds ONLY the VPN
# seat. It renders configs and firewall text; it opens NO tunnel, touches
# NO interface, and ships NO real private key. Dry-run is the law here:
# a rendered rule is a claim until a host applies and measures it.
# MECHANISM: stdlib-only Python. X25519 via `cryptography` when present,
# else a pure-Python RFC 7748 ladder (NOT constant-time — see boundary
# label in SLICE-A.md; production keys belong to `wg genkey` or a vetted
# backend). Everything else is parsing, allocation, and fail-closed
# validation: when in doubt, refuse and say why (reasoning + proof).
"""Roadrunner VPN (Slice A) — WireGuard seat, dry-run only."""

from __future__ import annotations

import base64
import binascii
import ipaddress
import re
import secrets
from dataclasses import dataclass, field

__all__ = [
    "BACKEND", "HOUSE_NETWORK", "DEFAULT_MTU", "DEFAULT_KEEPALIVE",
    "DEFAULT_LISTEN_PORT", "ValidationError", "KeyPair", "Peer",
    "PeerRegistry", "x25519", "clamp_scalar", "derive_public_key",
    "generate_keypair", "is_valid_wg_key", "recommend_mtu",
    "render_server_config", "render_client_config",
    "render_shared_peer_card", "render_killswitch_nftables",
    "render_killswitch_iptables", "parse_config", "validate_config_text",
    "validate_or_raise",
]

# MECHANISM: house seats. 10.93.0.0/24 — 93, the Will's number, in the
# third octet so every Roadrunner address reads its doctrine at a glance.
# DOCTRINE: an address plan is a correspondence table; reasoning rides
# with the assignment or the assignment does not ship.
HOUSE_NETWORK = ipaddress.ip_network("10.93.0.0/24")
SERVER_ADDRESS = ipaddress.ip_address("10.93.0.1")
DEFAULT_LISTEN_PORT = 51820          # WireGuard's conventional seat
DEFAULT_KEEPALIVE = 25               # seconds; NAT-mapping refresh seat
WG_OVERHEAD_WORST = 80               # bytes: outer IP/UDP + WG header+tag (IPv6 worst)
DEFAULT_MTU = 1500 - WG_OVERHEAD_WORST   # 1420 on a 1500 underlay


class ValidationError(ValueError):
    """Fail-closed refusal. Carries every reason, not just the first."""

    def __init__(self, errors: list[str]):
        self.errors = list(errors)
        super().__init__("; ".join(self.errors))


# ---------------------------------------------------------------- X25519
# MECHANISM: RFC 7748 Montgomery ladder over p = 2^255 - 19, a24 = 121665.
# DOCTRINE: pure Python is a teaching instrument, not a vault — it is not
# constant-time and must not mint production secrets when `wg` or the
# `cryptography` backend is available. The boundary is printed, not hidden.
_P = 2**255 - 19
_A24 = 121665
_BASE_U = (9).to_bytes(32, "little")


def clamp_scalar(raw: bytes) -> bytes:
    """RFC 7748 scalar clamping for X25519."""
    if len(raw) != 32:
        raise ValidationError([f"scalar must be 32 bytes, got {len(raw)}"])
    b = bytearray(raw)
    b[0] &= 248
    b[31] &= 127
    b[31] |= 64
    return bytes(b)


def _x25519_pure(scalar: bytes, u_bytes: bytes) -> bytes:
    # MECHANISM: decode little-endian, mask the top bit of u (RFC 7748 §5),
    # run the ladder with conditional swaps, invert z2 once at the end.
    if len(scalar) != 32 or len(u_bytes) != 32:
        raise ValidationError(["X25519 inputs must be 32 bytes each"])
    k = int.from_bytes(clamp_scalar(scalar), "little")
    x1 = int.from_bytes(u_bytes, "little") & ((1 << 255) - 1)
    x2, z2, x3, z3, swap = 1, 0, x1, 1, 0
    for t in range(254, -1, -1):
        bit = (k >> t) & 1
        swap ^= bit
        if swap:
            x2, x3 = x3, x2
            z2, z3 = z3, z2
        swap = bit
        a = (x2 + z2) % _P
        aa = a * a % _P
        b = (x2 - z2) % _P
        bb = b * b % _P
        e = (aa - bb) % _P
        c = (x3 + z3) % _P
        d = (x3 - z3) % _P
        da = d * a % _P
        cb = c * b % _P
        x3 = (da + cb) ** 2 % _P
        z3 = x1 * (da - cb) ** 2 % _P
        x2 = aa * bb % _P
        z2 = e * (aa + _A24 * e) % _P
    if swap:
        x2, x3 = x3, x2
        z2, z3 = z3, z2
    result = x2 * pow(z2, _P - 2, _P) % _P if z2 else 0
    return result.to_bytes(32, "little")


try:  # MECHANISM: prefer the vetted backend when the host provides it.
    from cryptography.hazmat.primitives.asymmetric.x25519 import (
        X25519PrivateKey, X25519PublicKey)
    from cryptography.hazmat.primitives import serialization
    BACKEND = "cryptography"
except ImportError:  # host of record 2026-12-22: module absent
    BACKEND = "pure-python-rfc7748 (not constant-time)"


def x25519(scalar: bytes, u_bytes: bytes) -> bytes:
    """X25519(scalar, u) per RFC 7748. All-zero output = small-order u."""
    if BACKEND == "cryptography":
        if len(scalar) != 32 or len(u_bytes) != 32:
            raise ValidationError(["X25519 inputs must be 32 bytes each"])
        priv = X25519PrivateKey.from_private_bytes(clamp_scalar(scalar))
        pub = X25519PublicKey.from_public_bytes(u_bytes)
        return priv.exchange(pub)
    return _x25519_pure(scalar, u_bytes)


def _b64(raw: bytes) -> str:
    return base64.b64encode(raw).decode("ascii")


def _unb64(text: str) -> bytes:
    return base64.b64decode(text.strip(), validate=True)


def is_valid_wg_key(text: str) -> bool:
    """A WireGuard key is base64 of exactly 32 bytes (44 chars, one '=')."""
    try:
        return len(_unb64(text)) == 32
    except (binascii.Error, ValueError, AttributeError):
        return False


@dataclass(frozen=True)
class KeyPair:
    # DOCTRINE: private material is labelled wherever it travels. The
    # repr redacts it so logs and tracebacks cannot leak it by accident.
    private_key_b64: str
    public_key_b64: str
    ephemeral: bool = True

    def __repr__(self) -> str:  # MECHANISM: redaction by construction
        return (f"KeyPair(public={self.public_key_b64!r}, "
                f"private=<redacted>, ephemeral={self.ephemeral})")


def derive_public_key(private_key_b64: str) -> str:
    if not is_valid_wg_key(private_key_b64):
        raise ValidationError(["private key is not base64 of 32 bytes"])
    return _b64(x25519(_unb64(private_key_b64), _BASE_U))


def generate_keypair() -> KeyPair:
    """Mint an ephemeral keypair. Caller owns custody; nothing is stored.

    MECHANISM: secrets.token_bytes (OS CSPRNG), clamped per RFC 7748 —
    the same shape `wg genkey` emits. DOCTRINE: ephemeral by default;
    a key this module mints is a demonstration until the founder seats
    a custody road for it.
    """
    raw = clamp_scalar(secrets.token_bytes(32))
    return KeyPair(_b64(raw), _b64(x25519(raw, _BASE_U)), ephemeral=True)


# ------------------------------------------------------------------ peers
@dataclass
class Peer:
    name: str
    public_key_b64: str
    address: ipaddress.IPv4Address          # tunnel address, /32 seat
    allowed_ips: tuple[str, ...] = ()       # defaults to address/32
    endpoint: str | None = None             # host:port, client side only
    keepalive: int = DEFAULT_KEEPALIVE
    preshared_key_b64: str | None = None    # optional; never rendered shared

    def effective_allowed_ips(self) -> tuple[str, ...]:
        return self.allowed_ips or (f"{self.address}/32",)


class PeerRegistry:
    """Address allocation + duplicate refusal over the house /24.

    MECHANISM: lowest-free-host allocation, deterministic so two runs of
    the same enrolment order produce the same table (auditable).
    DOCTRINE: duplicate key or duplicate address is a hard refusal —
    in WireGuard a duplicate AllowedIP silently steals another peer's
    traffic (cryptokey routing), so the registry fails closed.
    """

    def __init__(self, network=HOUSE_NETWORK, server_address=SERVER_ADDRESS):
        self.network = ipaddress.ip_network(network)
        self.server_address = ipaddress.ip_address(server_address)
        if self.server_address not in self.network:
            raise ValidationError(["server address outside house network"])
        self._peers: dict[str, Peer] = {}

    def _used_addresses(self) -> set:
        return {self.server_address} | {p.address for p in self._peers.values()}

    def allocate_address(self) -> ipaddress.IPv4Address:
        used = self._used_addresses()
        for host in self.network.hosts():   # skips network + broadcast
            if host not in used:
                return host
        raise ValidationError([f"house network {self.network} exhausted"])

    def add_peer(self, name: str, public_key_b64: str,
                 address: str | None = None, **kw) -> Peer:
        errors = []
        if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,63}", name or ""):
            errors.append(f"peer name {name!r} is not a safe identifier")
        if name in self._peers:
            errors.append(f"duplicate peer name {name!r}")
        if not is_valid_wg_key(public_key_b64):
            errors.append(f"peer {name!r}: public key is not base64 of 32 bytes")
        if any(p.public_key_b64 == public_key_b64 for p in self._peers.values()):
            errors.append(f"duplicate public key (peer {name!r}) — refused")
        addr = None
        if address is not None:
            try:
                addr = ipaddress.ip_address(address)
            except ValueError:
                errors.append(f"peer {name!r}: bad address {address!r}")
            else:
                if addr not in self.network:
                    errors.append(f"peer {name!r}: {addr} outside {self.network}")
                if addr in (self.network.network_address,
                            self.network.broadcast_address):
                    errors.append(f"peer {name!r}: {addr} is network/broadcast")
                if addr in self._used_addresses():
                    errors.append(f"duplicate address {addr} (peer {name!r}) — refused")
        if errors:
            raise ValidationError(errors)
        peer = Peer(name=name, public_key_b64=public_key_b64,
                    address=addr or self.allocate_address(), **kw)
        self._peers[name] = peer
        return peer

    def remove_peer(self, name: str) -> Peer:
        if name not in self._peers:
            raise ValidationError([f"no such peer {name!r}"])
        return self._peers.pop(name)

    def peers(self) -> list[Peer]:
        return [self._peers[k] for k in sorted(self._peers)]


def recommend_mtu(underlay_mtu: int = 1500) -> int:
    """MECHANISM: underlay minus worst-case WireGuard overhead (80 B).
    DOCTRINE: the seat is computed, not copied — change the underlay
    (PPPoE 1492, tunnel-in-tunnel) and the MTU follows by arithmetic."""
    mtu = underlay_mtu - WG_OVERHEAD_WORST
    if not 576 <= mtu <= 9000:
        raise ValidationError([f"computed MTU {mtu} outside 576..9000"])
    return mtu


# --------------------------------------------------------------- rendering
_HEADER = ("# Roadrunner VPN (Slice A) — DRY-RUN RENDER, not applied.\n"
           "# All Rights Reserved without Prejudice.\n"
           "# Under the Authority of the Living Man, standing in his Reservation.\n")


def render_server_config(server_private_key_b64: str, registry: PeerRegistry,
                         listen_port: int = DEFAULT_LISTEN_PORT,
                         mtu: int = DEFAULT_MTU) -> str:
    """wg-quick server config. Contains ONE private key: the server's."""
    lines = [_HEADER, "[Interface]",
             f"Address = {registry.server_address}/{registry.network.prefixlen}",
             f"ListenPort = {listen_port}",
             f"PrivateKey = {server_private_key_b64}",
             f"MTU = {mtu}", ""]
    for peer in registry.peers():
        lines += [f"# peer: {peer.name}", "[Peer]",
                  f"PublicKey = {peer.public_key_b64}"]
        if peer.preshared_key_b64:
            lines.append(f"PresharedKey = {peer.preshared_key_b64}")
        lines += [f"AllowedIPs = {', '.join(peer.effective_allowed_ips())}", ""]
    text = "\n".join(lines)
    validate_or_raise(text, kind="server")
    return text


def render_client_config(peer: Peer, peer_private_key_b64: str,
                         server_public_key_b64: str, endpoint: str,
                         allowed_ips: tuple[str, ...] = ("10.93.0.0/24",),
                         dns: tuple[str, ...] = ("10.93.0.1",),
                         mtu: int = DEFAULT_MTU,
                         killswitch_ack: bool = False) -> str:
    """wg-quick client config. Full-tunnel (0.0.0.0/0) requires the
    killswitch acknowledgement — see validator; split-tunnel is default.
    DOCTRINE: default posture is the narrow road; the wide road is an
    explicit, signed choice, never an accident of a copied example."""
    lines = [_HEADER, "[Interface]",
             f"Address = {peer.address}/32",
             f"PrivateKey = {peer_private_key_b64}"]
    if dns:
        lines.append(f"DNS = {', '.join(dns)}")
    lines += [f"MTU = {mtu}", "", "[Peer]",
              f"PublicKey = {server_public_key_b64}"]
    if peer.preshared_key_b64:
        lines.append(f"PresharedKey = {peer.preshared_key_b64}")
    lines += [f"Endpoint = {endpoint}",
              f"AllowedIPs = {', '.join(allowed_ips)}",
              f"PersistentKeepalive = {peer.keepalive}", ""]
    text = "\n".join(lines)
    validate_or_raise(text, kind="client", killswitch_ack=killswitch_ack)
    return text


def render_shared_peer_card(peer: Peer) -> str:
    """The shareable enrolment card: public material ONLY.
    MECHANISM: built from the Peer record, which holds no private key,
    so leakage is impossible by construction — and the validator still
    re-checks the rendered text (defence in depth, fail closed)."""
    text = (_HEADER + f"# enrolment card: {peer.name}\n[Peer]\n"
            f"PublicKey = {peer.public_key_b64}\n"
            f"AllowedIPs = {', '.join(peer.effective_allowed_ips())}\n")
    validate_or_raise(text, kind="shared")
    return text


# -------------------------------------------------------------- killswitch
def render_killswitch_nftables(interface: str = "rr0",
                               endpoint_ip: str = "<ENDPOINT_IP>",
                               endpoint_port: int = DEFAULT_LISTEN_PORT,
                               dns_ip: str = "10.93.0.1") -> str:
    """nftables killswitch + DNS-leak guard, TEXT ONLY (dry-run).

    MECHANISM: output policy drop; the only exits are loopback, the
    tunnel interface, DHCP, and UDP to the endpoint itself. DNS (53,
    and DoT 853) may leave only through the tunnel to the house resolver.
    DOCTRINE: a killswitch that has not been applied and leak-tested on
    the target host is a SPEC, not a shield — labelled as such.
    Boundary: DoH (443 to a resolver) cannot be closed by port rules;
    it needs resolver policy in the browser/app. Printed, not hidden.
    """
    return f"""# Roadrunner killswitch (nftables) — DRY-RUN TEXT, DO NOT APPLY BLIND.
# Replace {endpoint_ip} with the resolved endpoint address first.
# All Rights Reserved without Prejudice.
table inet roadrunner {{
    chain output {{
        type filter hook output priority 0; policy drop;
        oifname "lo" accept
        oifname "{interface}" accept
        # DHCP so the underlay can (re)acquire its address
        udp sport 68 udp dport 67 accept
        # the tunnel itself: UDP to the endpoint, nothing else outside
        ip daddr {endpoint_ip} udp dport {endpoint_port} accept
        # DNS leak guard: resolver traffic only inside the tunnel
        oifname "{interface}" ip daddr {dns_ip} udp dport 53 accept
        oifname "{interface}" ip daddr {dns_ip} tcp dport 53 accept
        udp dport 53 drop
        tcp dport 53 drop
        tcp dport 853 drop
    }}
    chain input {{
        type filter hook input priority 0; policy drop;
        iifname "lo" accept
        ct state established,related accept
        iifname "{interface}" accept
    }}
}}
"""


def render_killswitch_iptables(interface: str = "rr0",
                               endpoint_ip: str = "<ENDPOINT_IP>",
                               endpoint_port: int = DEFAULT_LISTEN_PORT,
                               dns_ip: str = "10.93.0.1") -> str:
    """iptables equivalent of the nftables seat — same policy, TEXT ONLY.
    MECHANISM: PostUp/PostDown-shaped command list for wg-quick hooks;
    the founder's host decides which firewall dialect it speaks."""
    return f"""# Roadrunner killswitch (iptables) — DRY-RUN TEXT, DO NOT APPLY BLIND.
# Replace {endpoint_ip} with the resolved endpoint address first.
# All Rights Reserved without Prejudice.
iptables -P OUTPUT DROP
iptables -A OUTPUT -o lo -j ACCEPT
iptables -A OUTPUT -o {interface} -j ACCEPT
iptables -A OUTPUT -p udp --sport 68 --dport 67 -j ACCEPT
iptables -A OUTPUT -d {endpoint_ip} -p udp --dport {endpoint_port} -j ACCEPT
iptables -A OUTPUT -o {interface} -d {dns_ip} -p udp --dport 53 -j ACCEPT
iptables -A OUTPUT -o {interface} -d {dns_ip} -p tcp --dport 53 -j ACCEPT
iptables -A OUTPUT -p udp --dport 53 -j DROP
iptables -A OUTPUT -p tcp --dport 53 -j DROP
iptables -A OUTPUT -p tcp --dport 853 -j DROP
# teardown (PostDown): iptables -P OUTPUT ACCEPT; iptables -F OUTPUT
"""


# --------------------------------------------------------------- validator
def parse_config(text: str) -> list[tuple[str, dict[str, str]]]:
    """Parse wg-quick text into [(section, {key: value}), ...]."""
    sections: list[tuple[str, dict[str, str]]] = []
    current: dict[str, str] | None = None
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("[") and line.endswith("]"):
            current = {}
            sections.append((line[1:-1].strip(), current))
        elif "=" in line and current is not None:
            key, _, value = line.partition("=")
            current[key.strip()] = value.strip()
        else:
            raise ValidationError([f"unparseable config line: {raw!r}"])
    return sections


def validate_config_text(text: str, kind: str = "client",
                         killswitch_ack: bool = False) -> list[str]:
    """Fail-closed validator. Returns [] only when the config is clean.

    Refusals (each with reasoning, per house gate law):
    * 0.0.0.0/0 or ::/0 without killswitch_ack — full tunnel with no
      killswitch leaks everything the moment the tunnel drops.
    * duplicate public keys / duplicate tunnel addresses — cryptokey
      routing would silently hand one peer's traffic to another.
    * PrivateKey anywhere in a `shared` config; more than one
      PrivateKey in any config — private material travels alone.
    * malformed keys, addresses, endpoints, MTU, keepalive, DNS.
    """
    errors: list[str] = []
    if kind not in ("server", "client", "shared"):
        return [f"unknown config kind {kind!r}"]
    try:
        sections = parse_config(text)
    except ValidationError as exc:
        return exc.errors
    if not sections:
        return ["empty config"]
    private_keys = [s for _, s in sections if "PrivateKey" in s]
    if kind == "shared" and private_keys:
        errors.append("private key in shared config — refused")
    if kind != "shared" and len(private_keys) != 1:
        errors.append(f"expected exactly 1 PrivateKey, found {len(private_keys)}")
    for section in private_keys:
        if not is_valid_wg_key(section["PrivateKey"]):
            errors.append("PrivateKey is not base64 of 32 bytes")
    public_keys: list[str] = []
    addresses: list[str] = []
    for name, section in sections:
        if name == "Interface":
            for cidr in _split(section.get("Address", "")):
                addresses.append(cidr.split("/")[0])
                _check_cidr(cidr, errors, "Address")
            if "MTU" in section:
                _check_int(section["MTU"], 576, 9000, "MTU", errors)
            if "ListenPort" in section:
                _check_int(section["ListenPort"], 1, 65535, "ListenPort", errors)
            for dns in _split(section.get("DNS", "")):
                try:
                    ipaddress.ip_address(dns)
                except ValueError:
                    errors.append(f"DNS {dns!r} is not an IP address")
        elif name == "Peer":
            pub = section.get("PublicKey", "")
            if not is_valid_wg_key(pub):
                errors.append("Peer PublicKey is not base64 of 32 bytes")
            public_keys.append(pub)
            if "PresharedKey" in section and not is_valid_wg_key(
                    section["PresharedKey"]):
                errors.append("PresharedKey is not base64 of 32 bytes")
            for cidr in _split(section.get("AllowedIPs", "")):
                _check_cidr(cidr, errors, "AllowedIPs")
                if cidr in ("0.0.0.0/0", "::/0") and not killswitch_ack:
                    errors.append(
                        f"AllowedIPs {cidr} (full tunnel) without killswitch "
                        "acknowledgement — refused")
                if cidr.endswith("/32"):
                    addresses.append(cidr.split("/")[0])
            if "Endpoint" in section:
                _check_endpoint(section["Endpoint"], errors)
            if "PersistentKeepalive" in section:
                _check_int(section["PersistentKeepalive"], 0, 300,
                           "PersistentKeepalive", errors)
        else:
            errors.append(f"unknown section [{name}]")
    for label, values in (("public key", public_keys), ("address", addresses)):
        dupes = {v for v in values if values.count(v) > 1 and v}
        # Interface /24 address vs peer /32s share no string seat; a
        # repeated /32 or repeated key is the cryptokey-routing hazard.
        if label == "address":
            dupes = {v for v in dupes
                     if sum(1 for _, s in sections
                            if f"{v}/32" in s.get("AllowedIPs", "")) > 1
                     or values.count(v) > 2}
        for dupe in sorted(dupes):
            errors.append(f"duplicate {label} {dupe!r} — refused")
    return errors


def _split(value: str) -> list[str]:
    return [v.strip() for v in value.split(",") if v.strip()]


def _check_cidr(cidr: str, errors: list[str], field_name: str) -> None:
    try:
        ipaddress.ip_network(cidr, strict=False)
    except ValueError:
        errors.append(f"{field_name} {cidr!r} is not a valid CIDR")


def _check_int(value: str, lo: int, hi: int, field_name: str,
               errors: list[str]) -> None:
    try:
        number = int(value)
    except ValueError:
        errors.append(f"{field_name} {value!r} is not an integer")
        return
    if not lo <= number <= hi:
        errors.append(f"{field_name} {number} outside {lo}..{hi}")


def _check_endpoint(endpoint: str, errors: list[str]) -> None:
    host, sep, port = endpoint.rpartition(":")
    if not sep or not host:
        errors.append(f"Endpoint {endpoint!r} is not host:port")
        return
    _check_int(port, 1, 65535, "Endpoint port", errors)


def validate_or_raise(text: str, kind: str = "client",
                      killswitch_ack: bool = False) -> str:
    errors = validate_config_text(text, kind=kind,
                                  killswitch_ack=killswitch_ack)
    if errors:
        raise ValidationError(errors)
    return text


if __name__ == "__main__":  # MECHANISM: redacted dry-run demonstration
    server = generate_keypair()
    client = generate_keypair()
    registry = PeerRegistry()
    peer = registry.add_peer("avd-seat-01", client.public_key_b64)
    print(f"# backend: {BACKEND}")
    print(render_shared_peer_card(peer))
    print("# server/client renders validate clean; private keys redacted "
          "in this demo — ephemeral, never seated, never stored.")
    render_server_config(server.private_key_b64, registry)
    render_client_config(peer, client.private_key_b64,
                         server.public_key_b64, "example.invalid:51820")
    print("# OK: split-tunnel client + server render + validate (dry-run)")

# 93 — Live, Love, and let Love, Live.
# Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
# Rights Reserved, Without Prejudice. Right of claim hereby reserved and
# coined under the authority of the Living Man.
