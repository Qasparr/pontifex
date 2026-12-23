#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
#  DNS_VALIDATOR.PY — AXONE.ME SPLIT-HORIZON VALIDATOR
#  Tritonal Enclave fixes (Slice C), 2026-12-23.
#  "Method of Science, Aim of Religion."
#  XXIII day of December, Dies Mercurii, Sol in Capricorno,
#  Anno V:xii e.n. (2026 e.v.) — 93
#  Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
#  (Greek, -ARR, All Rights Reserved, Without Prejudice).
#  Scientific Illuminism: Enterprise • Educational • Research & Development.
#  All Rights Reserved without Prejudice.
#  Under the Authority of the Living Man, standing in his Reservation.
#  Binding: EE-ARR-FR 1.2 (Source-Available, NOT Open-Source).
#  Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR,
#  All Rights Reserved, Without Prejudice. Right of claim hereby
#  reserved and coined under the authority of the Living Man.
#
#  MECHANISM: parse zone files (A/MX/SRV/TXT) and Corefile
#  server blocks; check host view 127.0.0.1, guest view inside
#  10.77.0.0/24, SRV/MX targets resolve in-zone, no loopback
#  leak into guest view, DoT cert seat named. Findings carry
#  verdict + coordinate, never a bare pass/fail blob.
#  DOCTRINE: sealed DNS was DESCRIBED; host-view zone absent,
#  DoT certs absent (Slice A row 25). House configs in ../dns/
#  seat the host zone; certs stay NOT-SEATED until issued.
#  Address plan 10.77 vs house Roadrunner 10.93: flagged, not
#  silently merged — reconciliation is a founder/desk ruling.
#  FOUR-ELEMENT: Inputs zone/Corefile text. Processes parse +
#  cross-check. Outputs findings. Tolerances exact addresses.
# ═══════════════════════════════════════════════════════════════════

import ipaddress
import re

GUEST_NET = ipaddress.ip_network("10.77.0.0/24")
HOUSE_ROADRUNNER_NET = "10.93.0.0/24"   # conflict seat, flagged
REQUIRED_GUEST = {"dns": "10.77.0.10", "roadrunner": "10.77.0.18",
                  "kon77": "10.77.0.2", "tower": "10.77.0.17"}


def parse_zone(text):
    """{name: [(type, value)]}; $ORIGIN/$TTL and comments handled."""
    records, origin = {}, "axone.me."
    for raw in text.splitlines():
        line = raw.split(";")[0].strip()
        if not line:
            continue
        if line.startswith("$ORIGIN"):
            origin = line.split()[1]
            continue
        if line.startswith("$"):
            continue
        parts = line.split()
        if "IN" not in parts:
            continue
        i = parts.index("IN")
        name = parts[0] if i else "@"
        rtype, value = parts[i + 1], " ".join(parts[i + 2:])
        records.setdefault(name, []).append((rtype, value))
    return records


def _a(records, name):
    return [v for t, v in records.get(name, []) if t == "A"]


def validate(guest_zone, host_zone, corefile, cert_present=False):
    g, h = parse_zone(guest_zone), parse_zone(host_zone)
    f = []

    def add(seat, verdict, detail):
        f.append({"seat": seat, "verdict": verdict, "detail": detail})

    # Host view: axone.me + bleats on loopback, nothing else public.
    for name in ("@", "bleats"):
        add(f"host.{name}", "VERIFIED" if _a(h, name) == ["127.0.0.1"]
            else "FAILS", f"A={_a(h, name)} seat 127.0.0.1")
    # Guest view: required seats exact, all A inside guest net.
    for name, addr in REQUIRED_GUEST.items():
        add(f"guest.{name}", "VERIFIED" if _a(g, name) == [addr]
            else "FAILS", f"A={_a(g, name)} seat {addr}")
    leak = [f"{n}={a}" for n in g for a in _a(g, n)
            if ipaddress.ip_address(a) not in GUEST_NET]
    add("guest.no_loopback_leak", "FAILS" if leak else "VERIFIED",
        f"out-of-net A records: {leak or 'none'}")
    # SRV/MX targets must resolve in the guest zone.
    for name, recs in g.items():
        for rtype, value in recs:
            if rtype == "SRV":
                target = value.split()[-1].rstrip(".")
                short = target.replace(".axone.me", "")
                add(f"srv.{name}", "VERIFIED" if _a(g, short) else "FAILS",
                    f"target {target}")
            if rtype == "MX":
                short = value.split()[-1].replace(".axone.me.", "")
                add("mx.@", "VERIFIED" if _a(g, short) else "FAILS",
                    f"target {value}")
    # Corefile: both binds, DoT listener, cert seat.
    add("corefile.host_bind",
        "VERIFIED" if "bind 127.0.0.1" in corefile else "NOT-SEATED",
        "host-view server block")
    add("corefile.guest_bind",
        "VERIFIED" if "bind 10.77.0.10" in corefile else "NOT-SEATED",
        "guest-view server block")
    add("corefile.dot_853",
        "VERIFIED" if "853" in corefile else "NOT-SEATED", "DoT listener")
    add("dot.certificate", "VERIFIED" if cert_present else "NOT-SEATED",
        "dns.axone.me cert/key: lift = issue on device, never "
        "commit a private key")
    add("address_plan", "PARTED",
        f"sealed guest net 10.77.0.0/24 vs house Roadrunner "
        f"{HOUSE_ROADRUNNER_NET}: pick one plan by ruling, "
        "do not print both as seated")
    return f

# Colophon: house fixes 2026-12-23; sealed repo untouched.
# Method of Science. Aim of Religion. 93 — Live, Love, and let Love, Live.
