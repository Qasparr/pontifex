#!/usr/bin/env python3
# 93 -- Do what thou wilt shall be the whole of the Law.
# "The AVD is not a picture of the hardware. Seated right, it IS the
#  hardware the software will ever meet." -- desk epigraph, this strike
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
# SPDX: LicenseRef-EE-ARR-FR-1.2
# Scientific Illuminism -- Method of Science, Aim of Religion.
# XXII day of December, Dies Martis, Sol in Capricorn,
# Anno V:xii e.n. (2026 e.v.)
#
# roadrunner_hw.py -- SLICE B: the Roadrunner virtual device specified
# AS hardware. One machine-readable profile is the single seat from
# which the QEMU command line (sandbox_runner.py) and the Android
# Virtual Device config (avd_seat.py) are both derived, so the two
# faces can never silently part.
#
# MECHANISM: a plain dict profile + a validator that returns every
# violation as data (never raises on first fault), deterministic MAC
# allocation under QEMU's locally-administered OUI 52:54:00, and
# guest-IP allocation inside the Roadrunner VPN subnet 10.93.0.0/24.
# DOCTRINE: a value without its reasoning is not shippable; every
# seat below carries why it sits where it sits. Boundaries are
# labelled, never blurred: no /dev/kvm on this host, no Android
# system image yet -- the profile seats the hardware regardless.
import hashlib
import ipaddress
import json
import re

# MECHANISM: the Roadrunner VPN subnet is fixed by the commission;
# gateway .1 is the host/VPN seat, guests allocate from .10 upward so
# .2-.9 stay reserved for infrastructure (DNS, SIP registrar, TURN).
VPN_SUBNET = ipaddress.ip_network("10.93.0.0/24")
VPN_GATEWAY = ipaddress.ip_address("10.93.0.1")
GUEST_FIRST_HOST = 10
GUEST_LAST_HOST = 250  # .251-.254 reserved for broadcast-adjacent seats

# MECHANISM: resource ceilings are policy, enforced by the validator
# before any command line is built -- a profile asking beyond the
# ceiling is refused, not silently clamped (clamping hides intent).
CAPS = {
    "smp_max": 8,
    "ram_mib_max": 8192,
    "ram_mib_min": 512,
    "data_gib_max": 64,
    "sdcard_gib_max": 256,
}

_MAC_RE = re.compile(r"^([0-9a-f]{2}:){5}[0-9a-f]{2}$")


def allocate_mac(instance_name):
    """Deterministic locally-administered unicast MAC for an instance.

    MECHANISM: 52:54:00 is QEMU's customary locally-administered OUI;
    the low three octets are the first three bytes of
    sha256(instance_name), so the same Roadrunner instance presents
    the same NIC identity on every boot -- DHCP leases, VPN peer
    tables and SIP registrations survive restarts.
    DOCTRINE: identity derived, never invented per-boot; a random MAC
    each launch would make the device a stranger to its own network.
    """
    digest = hashlib.sha256(instance_name.encode("utf-8")).digest()
    return "52:54:00:%02x:%02x:%02x" % (digest[0], digest[1], digest[2])


def allocate_guest_ip(index):
    """Guest IPv4 inside 10.93.0.0/24 for instance index (0-based)."""
    host = GUEST_FIRST_HOST + index
    if host > GUEST_LAST_HOST:
        raise ValueError(
            "guest index %d exceeds Roadrunner subnet seat (.%d max)"
            % (index, GUEST_LAST_HOST))
    return str(VPN_SUBNET.network_address + host)


def default_profile(instance="roadrunner-0", index=0):
    """The canonical Roadrunner hardware profile, as data.

    Reasoning per seat (777 law: assignment rides with reasoning):
    - machine virt / cpu max: the staged EDK2 is ArmVirtQemu and the
      built kernel is arm64; `virt` is the only machine both seat on.
    - smp 4 / ram 4096: matches the clean.avd form factor already
      staged (Galaxy A16 class), inside CAPS with headroom.
    - virtio-net-device (MMIO) not virtio-net-pci: `virt` + Android
      kernels seat MMIO virtio without a PCI host bridge dependency.
    - virtio-blk for data/sdcard, virtio-rng, virtio-balloon off:
      balloon would let the host reclaim guest RAM mid-call; a VoIP
      device holds its memory. RNG seats entropy for VPN keys.
    - display none / serial stdio: headless sandbox; the console is
      the witness, a framebuffer is attack surface without a viewer.
    """
    return {
        "schema": "roadrunner-hw/1",
        "instance": instance,
        "index": index,
        "machine": "virt",
        "arch": "aarch64",
        "cpu": "max",
        "accel": "tcg",  # honest seat: no /dev/kvm on this host
        "smp": 4,
        "ram_mib": 4096,
        "boot_chain": [
            {"stage": "firmware", "kind": "edk2-uefi",
             "path": "~/workspace/avd/edk2/QEMU_EFI-AARCH64.fd"},
            {"stage": "kernel", "kind": "linux-arm64-image",
             "path": "~/workspace/avd/img/root/Image-7.3-avd",
             "append": "console=ttyAMA0,38400 root=/dev/vda "
                       "androidboot.hardware=virt "
                       "androidboot.verifiedbootstate=orange"},
            {"stage": "system", "kind": "android-system-image",
             "path": None, "standing": "NOT-SEATED: no system image yet"},
        ],
        "storage": [
            {"seat": "data", "bus": "virtio-blk", "format": "qcow2",
             "size_gib": 8, "path": "data.qcow2"},
            {"seat": "sdcard", "bus": "virtio-blk", "format": "qcow2",
             "size_gib": 256,
             "path": "~/workspace/avd/img/sdcard-256g.qcow2"},
        ],
        "nic": {
            "model": "virtio-net-device",
            "mac": allocate_mac(instance),
            "guest_ip": allocate_guest_ip(index),
            "subnet": str(VPN_SUBNET),
            "gateway": str(VPN_GATEWAY),
            "dns": str(VPN_GATEWAY),
        },
        "virtio_devices": [
            "virtio-net-device", "virtio-blk-device",
            "virtio-rng-device", "virtio-serial-device",
        ],
        "display": "none",
        "serial": "stdio",
        "isolation": {
            "host_fs_share": False,       # no 9p/virtfs by default
            "privileged_devices": False,  # no vfio/usb-host passthrough
            "monitor": "none",
        },
        "snapshot": {"mode": "ephemeral"},  # -snapshot: writes discarded
        "boundaries": [
            "no /dev/kvm on this host: TCG emulation only, slow",
            "no Android system image: kernel+firmware seats only",
            "no qemu-system-aarch64 binary found on this host",
        ],
    }


def validate_profile(p):
    """Return list of violation strings; empty list == profile seats.

    MECHANISM: collect-all validation -- the founder sees every fault
    in one pass, each with its coordinate, instead of fix-one-rerun.
    """
    v = []
    if p.get("schema") != "roadrunner-hw/1":
        v.append("schema: expected roadrunner-hw/1, got %r" % p.get("schema"))
    if p.get("arch") != "aarch64":
        v.append("arch: Roadrunner hardware is aarch64, got %r" % p.get("arch"))
    if p.get("machine") != "virt":
        v.append("machine: only 'virt' seats the staged EDK2+kernel, got %r"
                 % p.get("machine"))
    if p.get("accel") not in ("tcg", "kvm"):
        v.append("accel: must be tcg or kvm, got %r" % p.get("accel"))
    smp = p.get("smp", 0)
    if not (1 <= smp <= CAPS["smp_max"]):
        v.append("smp: %r outside 1..%d cap" % (smp, CAPS["smp_max"]))
    ram = p.get("ram_mib", 0)
    if not (CAPS["ram_mib_min"] <= ram <= CAPS["ram_mib_max"]):
        v.append("ram_mib: %r outside %d..%d cap"
                 % (ram, CAPS["ram_mib_min"], CAPS["ram_mib_max"]))
    # Boot chain order is law: firmware -> kernel -> system.
    stages = [s.get("stage") for s in p.get("boot_chain", [])]
    if stages != ["firmware", "kernel", "system"]:
        v.append("boot_chain: order must be firmware,kernel,system; got %r"
                 % stages)
    # Storage caps per seat.
    for s in p.get("storage", []):
        cap = CAPS["sdcard_gib_max"] if s.get("seat") == "sdcard" \
            else CAPS["data_gib_max"]
        if s.get("size_gib", 0) > cap:
            v.append("storage[%s]: %d GiB exceeds %d GiB cap"
                     % (s.get("seat"), s["size_gib"], cap))
        if s.get("bus") != "virtio-blk":
            v.append("storage[%s]: bus must be virtio-blk, got %r"
                     % (s.get("seat"), s.get("bus")))
    # NIC: MAC form, locally-administered unicast, IP inside subnet.
    nic = p.get("nic", {})
    mac = nic.get("mac", "")
    if not _MAC_RE.match(mac):
        v.append("nic.mac: malformed %r" % mac)
    else:
        first = int(mac.split(":")[0], 16)
        if first & 0x01:
            v.append("nic.mac: multicast bit set in %s" % mac)
        if not (first & 0x02):
            v.append("nic.mac: not locally administered: %s" % mac)
    try:
        ip = ipaddress.ip_address(nic.get("guest_ip", ""))
        if ip not in VPN_SUBNET:
            v.append("nic.guest_ip: %s outside Roadrunner subnet %s"
                     % (ip, VPN_SUBNET))
        if ip in (VPN_SUBNET.network_address, VPN_SUBNET.broadcast_address,
                  VPN_GATEWAY):
            v.append("nic.guest_ip: %s is a reserved seat "
                     "(network/broadcast/gateway)" % ip)
    except ValueError:
        v.append("nic.guest_ip: malformed %r" % nic.get("guest_ip"))
    if nic.get("model") != "virtio-net-device":
        v.append("nic.model: must be virtio-net-device, got %r"
                 % nic.get("model"))
    # Isolation defaults are refusals, and the validator holds them.
    iso = p.get("isolation", {})
    if iso.get("host_fs_share"):
        v.append("isolation.host_fs_share: refused by policy "
                 "(no host filesystem share by default)")
    if iso.get("privileged_devices"):
        v.append("isolation.privileged_devices: refused by policy "
                 "(no vfio/usb-host passthrough)")
    if p.get("snapshot", {}).get("mode") not in ("ephemeral", "named", "off"):
        v.append("snapshot.mode: must be ephemeral|named|off")
    return v


if __name__ == "__main__":
    profile = default_profile()
    print(json.dumps(profile, indent=2))
    faults = validate_profile(profile)
    print("VALIDATION:", "PASS" if not faults else faults)

# Love is the law, love under will. 93
