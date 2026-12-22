#!/usr/bin/env python3
# 93 -- Do what thou wilt shall be the whole of the Law.
# "A sandbox is a promise about what cannot happen. Keep it in code,
#  or it is only a hope with a command line." -- desk epigraph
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
# sandbox_runner.py -- SLICE B: turns the Roadrunner hardware profile
# into a QEMU command line under an isolation policy, wires the guest
# NIC onto the Roadrunner VPN subnet 10.93.0.0/24, and can validate
# the whole seat in dry-run WITHOUT a qemu binary. If a
# qemu-system-aarch64 is found anywhere on the host, a bounded TCG
# boot probe of the staged kernel Image is attempted and reported
# honestly -- banner seen, timeout, or binary absent. Never a claim
# the evidence did not earn.
#
# MECHANISM: pure command-line construction (list form, no shell),
# policy audit over the constructed argv, slirp user-net with the
# VPN subnet as its DHCP realm + SIP/RTP hostfwd seats, tap mode as
# dry-run-only wiring (creating a tap needs privilege this desk does
# not take), snapshot seats (ephemeral -snapshot / named qemu-img
# snapshot commands), resource caps re-checked at the gate.
# DOCTRINE: refuse by construction, not by vigilance -- the builder
# has no parameter that emits a host share or a privileged device,
# and the auditor refuses any argv that smuggles one in.
import argparse
import json
import os
import shutil
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from roadrunner_hw import default_profile, validate_profile, VPN_SUBNET

# MECHANISM: where a qemu-system binary might legitimately sit on
# this host -- PATH first, then the house tool seats. The probe
# reports every seat checked, so "absent" is a finding, not a shrug.
QEMU_SEARCH_DIRS = [
    os.path.expanduser("~/workspace/bin"),
    os.path.expanduser("~/workspace/avd/tools/x/usr/bin"),
    "/usr/bin", "/usr/local/bin",
]

# MECHANISM: VoIP seats forwarded in user-net mode. SIP signalling
# 5060 tcp+udp; RTP media 10000-10019 udp (ten concurrent calls,
# two ports each). Bounded on purpose: an unbounded forward range
# is an unbounded door.
SIP_PORT = 5060
RTP_FIRST, RTP_LAST = 10000, 10019

# DOCTRINE: argv fragments that break the sandbox promise. The
# auditor refuses the whole command line if any appears -- reasoning
# and proof inline, per the founder's gate law (2026-12-14).
FORBIDDEN = [
    ("virtio-9p", "host filesystem share (9p)"),
    ("fsdev", "host filesystem share (virtfs)"),
    ("usb-host", "host USB passthrough"),
    ("vfio", "host PCI passthrough"),
    ("-enable-kvm", "KVM claimed where /dev/kvm is absent"),
    ("accel=kvm", "KVM claimed where /dev/kvm is absent"),
]


def find_qemu():
    """Locate qemu-system-aarch64; return (path|None, seats_checked)."""
    checked = []
    found = shutil.which("qemu-system-aarch64")
    checked.append("PATH")
    if found:
        return found, checked
    for d in QEMU_SEARCH_DIRS:
        checked.append(d)
        cand = os.path.join(d, "qemu-system-aarch64")
        if os.path.isfile(cand) and os.access(cand, os.X_OK):
            return cand, checked
    return None, checked


def netdev_arg(profile, mode):
    """The -netdev value wiring the guest NIC to 10.93.0.0/24.

    MECHANISM (user): slirp with net=/host=/dhcpstart= seats the
    guest inside the Roadrunner subnet itself -- guest .10, gateway
    .1 -- so VPN addressing is identical whether the far end is
    slirp today or a real WireGuard peer tomorrow. hostfwd opens
    only the VoIP seats.
    MECHANISM (tap): names the tap device the VPN bridge will own;
    script=no because interface creation is a privileged host act
    outside this runner's authority -- dry-run wiring only here.
    """
    nic = profile["nic"]
    if mode == "user":
        fwds = ["hostfwd=tcp::%d-:%d" % (SIP_PORT, SIP_PORT),
                "hostfwd=udp::%d-:%d" % (SIP_PORT, SIP_PORT)]
        fwds += ["hostfwd=udp::%d-:%d" % (p, p)
                 for p in range(RTP_FIRST, RTP_LAST + 1)]
        return ("user,id=net0,net=%s,host=%s,dhcpstart=%s,%s"
                % (VPN_SUBNET, nic["gateway"], nic["guest_ip"],
                   ",".join(fwds)))
    if mode == "tap":
        return ("tap,id=net0,ifname=rr-%s,script=no,downscript=no"
                % profile["instance"])
    raise ValueError("net mode must be user|tap, got %r" % mode)


def build_command(profile, qemu="qemu-system-aarch64", net_mode="user",
                  sandbox_dir="."):
    """Construct the QEMU argv for the profile. Pure; runs nothing."""
    boot = {s["stage"]: s for s in profile["boot_chain"]}
    expand = lambda p: os.path.expanduser(p) if p else p
    argv = [
        qemu,
        "-machine", "%s,accel=%s" % (profile["machine"], profile["accel"]),
        "-cpu", profile["cpu"],
        "-smp", str(profile["smp"]),
        "-m", "%dM" % profile["ram_mib"],
        "-bios", expand(boot["firmware"]["path"]),
        "-kernel", expand(boot["kernel"]["path"]),
        "-append", boot["kernel"]["append"],
    ]
    for s in profile["storage"]:
        path = s["path"]
        if not os.path.isabs(os.path.expanduser(path)):
            path = os.path.join(sandbox_dir, path)
        argv += ["-drive", "file=%s,format=%s,if=virtio"
                 % (expand(path), s["format"])]
    argv += [
        "-device", "virtio-net-device,netdev=net0,mac=%s"
                   % profile["nic"]["mac"],
        "-netdev", netdev_arg(profile, net_mode),
        "-device", "virtio-rng-device",
        "-serial", profile["serial"],
        "-display", profile["display"],
        "-monitor", profile["isolation"]["monitor"],
    ]
    # Snapshot seat: ephemeral discards all writes on exit (the
    # rollback is total and free); named/off leave the disk standing
    # and rollback rides qemu-img snapshot commands (below).
    if profile["snapshot"]["mode"] == "ephemeral":
        argv.append("-snapshot")
    return argv


def snapshot_commands(profile, action, name="roadrunner-base",
                      sandbox_dir="."):
    """qemu-img snapshot argv list for named snapshot/rollback seats.

    MECHANISM: create = snapshot -c, rollback = snapshot -a,
    list = snapshot -l, per qcow2 drive. Returned as data; the
    caller decides execution, dry-run prints them.
    """
    flag = {"create": "-c", "rollback": "-a", "list": "-l"}[action]
    cmds = []
    for s in profile["storage"]:
        if s["format"] != "qcow2":
            continue
        path = s["path"]
        if not os.path.isabs(os.path.expanduser(path)):
            path = os.path.join(sandbox_dir, path)
        cmd = ["qemu-img", "snapshot", flag]
        if action in ("create", "rollback"):
            cmd.append(name)
        cmd.append(os.path.expanduser(path))
        cmds.append(cmd)
    return cmds


def audit_command(argv):
    """Isolation audit over a constructed argv. Returns violations.

    DOCTRINE: every refusal carries reasoning + proof + lift. Proof
    here is the offending argv element itself; the lift is removing
    it -- no other road seats a forbidden device.
    """
    v = []
    joined = " ".join(argv)
    for frag, why in FORBIDDEN:
        if frag in joined:
            v.append("REFUSED %r: %s. Proof: argv contains it. "
                     "Lift: remove the device; policy has no exception "
                     "seat." % (frag, why))
    if "-snapshot" not in argv and "ephemeral" in joined:
        v.append("snapshot seat claimed ephemeral but -snapshot absent")
    return v


def dry_run(profile, net_mode="user", sandbox_dir="."):
    """Validate everything without a qemu binary. Returns a report.

    MECHANISM: profile validation, argv construction, isolation
    audit, staged-file existence, qemu discovery -- each seat
    reported with its standing, so the dry-run is the audit.
    """
    faults = validate_profile(profile)
    argv = build_command(profile, net_mode=net_mode,
                         sandbox_dir=sandbox_dir)
    faults += audit_command(argv)
    staged = {}
    for s in profile["boot_chain"]:
        if s.get("path"):
            staged[s["stage"]] = os.path.isfile(
                os.path.expanduser(s["path"]))
    qemu, checked = find_qemu()
    return {
        "standing": "PASS" if not faults else "FAULTS",
        "faults": faults,
        "net_mode": net_mode,
        "argv": argv,
        "staged_files_present": staged,
        "qemu_system_aarch64": qemu,
        "qemu_seats_checked": checked,
        "kvm_present": os.path.exists("/dev/kvm"),
        "snapshot_create": snapshot_commands(profile, "create",
                                             sandbox_dir=sandbox_dir),
        "snapshot_rollback": snapshot_commands(profile, "rollback",
                                               sandbox_dir=sandbox_dir),
    }


def boot_probe(profile, timeout=20):
    """Attempt a bounded TCG boot of the staged kernel, if qemu exists.

    MECHANISM: -nographic serial capture under timeout; success
    evidence is the kernel banner / 'Booting Linux' in output.
    Absent binary or silent timeout are reported as exactly that.
    """
    qemu, checked = find_qemu()
    if not qemu:
        return {"standing": "NOT-SEATED",
                "reason": "no qemu-system-aarch64 binary on this host",
                "seats_checked": checked,
                "lift": "install qemu-system-arm (apt) or seat the "
                        "binary under ~/workspace/bin; then re-probe"}
    argv = build_command(profile, qemu=qemu)
    argv = [a if a != "stdio" else "mon:stdio" for a in argv]
    try:
        proc = subprocess.run(argv, capture_output=True, text=True,
                              timeout=timeout, stdin=subprocess.DEVNULL)
        out = (proc.stdout or "") + (proc.stderr or "")
        banner = ("Linux version" in out) or ("Booting Linux" in out)
        return {"standing": "BANNER-SEEN" if banner else "EXITED-NO-BANNER",
                "returncode": proc.returncode, "output_tail": out[-2000:]}
    except subprocess.TimeoutExpired as e:
        out = ((e.stdout or b"") + (e.stderr or b""))
        if isinstance(out, bytes):
            out = out.decode("utf-8", "replace")
        banner = ("Linux version" in out) or ("Booting Linux" in out)
        return {"standing": "BANNER-SEEN" if banner else "TIMEOUT-NO-BANNER",
                "timeout_s": timeout, "output_tail": out[-2000:]}


def main():
    ap = argparse.ArgumentParser(description="Roadrunner sandbox runner")
    ap.add_argument("--net", choices=["user", "tap"], default="user")
    ap.add_argument("--instance", default="roadrunner-0")
    ap.add_argument("--index", type=int, default=0)
    ap.add_argument("--dry-run", action="store_true",
                    help="validate and print the seat; run nothing")
    ap.add_argument("--probe", action="store_true",
                    help="attempt bounded TCG boot probe if qemu exists")
    args = ap.parse_args()
    profile = default_profile(args.instance, args.index)
    here = os.path.dirname(os.path.abspath(__file__))
    if args.probe:
        print(json.dumps(boot_probe(profile), indent=2))
        return 0
    report = dry_run(profile, net_mode=args.net, sandbox_dir=here)
    print(json.dumps(report, indent=2))
    return 0 if report["standing"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())

# Love is the law, love under will. 93
