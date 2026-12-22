# 93
# "Method of Science, Aim of Religion."
# ROADRUNNER VoIP -- Slice C: the VPN bind seat (calls ride the tunnel).
# XXII day of December, Dies Martis, Sol in Capricorn, 2026 e.v.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# SPDX: LicenseRef-EE-ARR-FR-1.2
#
# MECHANISM: one constant, one validator. The Roadrunner VPN subnet is
# 10.93.0.0/24; every local address this stack will bind, advertise in a
# Contact header, or offer in SDP must live inside it (network and
# broadcast addresses excluded). An address outside the tunnel is refused
# at construction, so a call cannot silently leak onto a bare interface.
#
# DOCTRINE: 93 in the second octet is the Will's number seated in the
# addressing itself -- the tunnel is charted, not accidental. The seat
# verifies the chart; it does not claim the tunnel is up (that proof
# belongs to the VPN slice and its own tests).
"""Roadrunner VPN subnet validation (10.93.0.0/24)."""

from __future__ import annotations

import ipaddress

from .registry import GateRefusal

VPN_SUBNET = ipaddress.ip_network("10.93.0.0/24")


def validate_local_vpn_ip(address: str) -> str:
    """Return ``address`` if it is a usable host inside 10.93.0.0/24."""
    try:
        ip = ipaddress.ip_address(address)
    except ValueError:
        raise GateRefusal(
            code="INVALID_LOCAL_ADDRESS",
            reasoning=f"local address {address!r} is not an IP address",
            proof="bind/contact/SDP addresses must parse before they can be judged",
            lift="supply the Roadrunner VPN interface address, e.g. 10.93.0.2",
        ) from None
    if ip not in VPN_SUBNET:
        raise GateRefusal(
            code="OUTSIDE_VPN_SUBNET",
            reasoning=(
                f"local address {address} is outside the Roadrunner VPN "
                f"subnet {VPN_SUBNET}; signaling/media would not ride the tunnel"
            ),
            proof="Slice C design seat: registration and media bind inside 10.93.0.0/24 only",
            lift="bind to the VPN interface address inside 10.93.0.0/24",
        )
    if ip in (VPN_SUBNET.network_address, VPN_SUBNET.broadcast_address):
        raise GateRefusal(
            code="UNUSABLE_VPN_ADDRESS",
            reasoning=f"{address} is the subnet network/broadcast address, not a host",
            proof="10.93.0.0 and 10.93.0.255 cannot seat a host in a /24",
            lift="choose a host address 10.93.0.1 - 10.93.0.254",
        )
    return str(ip)


# 93 -- Live, Love, and let Love, Live.
