#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
#  FLASHTOOL_TRANSPORTS.PY — TRANSPORT ADAPTERS / DRY-RUN PLAN BUILDERS
#  (Flashtool redesign, Slice B: transports + cross-platform drivers)
#
#  "Method of Science, Aim of Religion."
#  XXII day of December, Dies Martis, Anno V:xii e.n. (2026 e.v.) — 93
#  Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
#  (Greek, -ARR, All Rights Reserved, Without Prejudice).
#  Scientific Illuminism Doctrine: Enterprise • Educational •
#  Research & Development. Flagpole of Claim and Coinage:
#  Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without
#  Prejudice. Right of claim hereby reserved and coined under the
#  authority of the Living Man.
#  All Rights Reserved without Prejudice.
#  Under the Authority of the Living Man, standing in his Reservation.
#  Binding: EE-ARR-FR 1.2 (Source-Available, NOT Open-Source).
#  SPDX: LicenseRef-EE-ARR-FR-1.2
#
#  MECHANISM — WHY PLAN BUILDERS, AND WHY ONE REAL EXECUTOR:
#  Founder order 2026-12-22: redesign Flashtool to the new design,
#  update check tests, all related source unbuilt → built; push when
#  it passes all flashtool checks. Audit fact at the coordinate:
#  no flashtool existed on disk; the related seats are (a) the A16
#  unlocked-variant shim bundles SM-A166B/E/M
#  (pontifex/research/a16-shim-unlocked-2026-12-22/), whose own
#  policy.json seats the truth this file obeys — "Samsung exposes
#  no UEFI shell and no fastboot", download mode / Odin is the
#  Samsung road, EDK2-as-boot.img chainload is the staged road;
#  (b) the 963×990 drivers (codons963-seats990-2026-12-22/drivers/)
#  whose firmware fashion — policy table, seated registers,
#  fail-closed, hash-chained log, every refusal carrying
#  reasoning + proof + lift — this file rewrites natively for the
#  transport seats (mechanism credited, no driver code imported:
#  codon registers are not flash law); (c) the Roadrunner sandbox
#  AVD-as-hardware seat (roadrunner-vpn-sandbox-voip-2026-12-22/
#  slice-b-sandbox/), boot NOT-SEATED for want of qemu — but a
#  sandbox IMAGE FILE needs no qemu to receive bytes honestly.
#  Therefore exactly one transport executes for real here: the
#  sandbox/AVD transport writes a verified bundle into an image
#  directory/file and proves the write by readback hash. Every
#  hardware road is a dry-run PLAN BUILDER: it emits the exact
#  argv steps, preflight checks and refusals, and its execute()
#  refuses until its named lifts are met (device present + armed
#  flag + seated tool binary). There is no bypass flag, no env
#  override, no --force that crosses a hardware gate: a flashtool
#  that can be talked past its own gates is a mouth, not a Vault.
#
#  DOCTRINE: built ≠ wired ≠ flashed. A plan is not a flash; a
#  NOT-APPLICABLE verdict with proof (fastboot on Samsung) is a
#  built seat, not a missing feature; a refusal without reasoning,
#  proof and lift is a CLAIM and does not stand (standing order
#  2026-12-14). Every plan and every execution commits its steps
#  to a hash-chained log so the artifact can be audited against
#  the exact ledger that produced it.
#
#  FOUR-ELEMENT CONTENT TEST:
#    Inputs:     bundle directory (BOOTAA64.EFI + policy.json +
#                SHA256SUMS + README-<model>.md, the seated bundle
#                shape); target model string; sandbox image path;
#                device descriptor + armed flag (hardware roads);
#                host platform (detected, injectable for tests).
#    Processes:  bundle hash verification against SHA256SUMS;
#                AArch64 PE/COFF header check on the EFI binary;
#                preflight evaluation per transport; dry-run plan
#                construction (argv steps, never shell strings);
#                sandbox write + readback verify; hash-chain
#                extend/verify over length-prefixed fields.
#    Outputs:    plan dicts (verdict, seat, preflight, steps, log
#                entries + chain head); sandbox manifest.json in
#                the image seat; GateRefusal with coordinates.
#    Tolerances: exact — any hash mismatch, unknown model shape,
#                unknown host, or unmet gate refuses; chain replay
#                must reproduce every head byte-exact; sandbox
#                readback hashes must equal bundle hashes exactly.
#
#  WELLS (drawn only where genuine):
#  [Well: Measurement] Bundle hashes, PE machine type (0xAA64 =
#    AArch64) and chain heads are recomputed from bytes in the
#    tests, never asserted from this header. [Well: Law] EE-ARR-FR
#    1.2 / SP-ARR-001 v1.2 attribution above; the chain is an
#    integrity seat, not a secret and not a signature; no road in
#    this file unlocks a bootloader, trips a fuse, or bypasses a
#    boot chain — those ops have no row and refuse by construction.
#  [Well: Scripture] "In the mouth of two or three witnesses shall
#    every word be established" (1611, 2 Cor. 13:1) — SHA256SUMS
#    plus readback hash are the two witnesses every sandbox flash
#    carries; plan plus chain head witness every dry run.
#
#  FULL INQUIRY:
#  [I-01] Who? Founder ordered the Flashtool redesign 2026-12-22;
#    desk builds Slice B below 10/10, his pen revises.
#  [I-02] What? Four transport adapters (sandbox/AVD executor,
#    download-mode/Odin plan, fastboot plan, EDK2 chainload plan)
#    + cross-platform host/driver seats + USB enumeration plan.
#  [I-03] Where? flashtool-redesign-2026-12-22/transports/, beside
#    the core slice; bundles read from a16-shim-unlocked seat.
#  [I-04] When? XXII Dec, Anno V:xii e.n. (2026 e.v.).
#  [I-05] Why? The shim bundles exist but no instrument can carry
#    them anywhere; transports must fail closed identically on
#    Linux/macOS/Windows or "cross-platform" is a claim.
#  [I-06] How? Stdlib only (hashlib/json/platform/shutil/struct);
#    argv-list plans; hash-chained logs; refusals with lifts.
#
#  SEAT FRAMING (963/990 register/branch): the 990 seat board is
#  15 registers × 66 branch seats (drivers/policy.py of record).
#  Each transport is seated in one register with a branch seat so
#  plans print in the house register language; the seat is a
#  framing coordinate with reasoning inline, NOT a claim that a
#  codon register governs flashing. Reasoning per assignment is
#  carried in TRANSPORT_SEATS below (standing rule 2026-10-18:
#  a value without its reasoning is not shippable).
# ═══════════════════════════════════════════════════════════════════
"""Flashtool transport adapters: dry-run plan builders + sandbox executor."""

from __future__ import annotations

import hashlib
import json
import platform
import re
import shutil
import struct
from dataclasses import dataclass, field
from pathlib import Path

# ── Constants of record ────────────────────────────────────────────
# MECHANISM: model shape is the seated bundle family (SM-A166B/E/M
# today); the regex admits the Samsung SM- shape generally so a
# future bundle seats without a code edit, while a non-SM model is
# routed honestly (fastboot may apply there; Odin may not).
SAMSUNG_MODEL_RE = re.compile(r"^SM-[A-Z0-9]+$")
KNOWN_BUNDLE_MODELS = ("SM-A166B", "SM-A166E", "SM-A166M")
EFI_NAME = "BOOTAA64.EFI"
PE_MACHINE_AARCH64 = 0xAA64  # COFF machine type: ARM64/AArch64

# USB vendor/product seats of record (public USB IDs; plan data,
# never probed live by this module — enumeration is a dry-run plan
# whose captured output the parsers below can read).
# Reasoning: Samsung download mode presents 04e8:685d (Galaxy
# download/Odin composite) — the seat the Odin plan waits for;
# Google fastboot presents 18d1:d00d — seated so the fastboot plan
# can name what it would wait for on hardware where it applies,
# and so its absence on Samsung is a measured coordinate.
USB_SEATS = {
    "samsung_download_mode": {"vid": "04e8", "pid": "685d",
                              "label": "Samsung Galaxy download mode (Odin)"},
    "samsung_adb": {"vid": "04e8", "pid": "6860",
                    "label": "Samsung Galaxy ADB/MTP composite"},
    "google_fastboot": {"vid": "18d1", "pid": "d00d",
                        "label": "Google fastboot (non-Samsung road)"},
}

# 963/990 seat framing: register 1..15, branch seat 0..65.
# Reasoning inline per assignment (777 rule):
TRANSPORT_SEATS = {
    # Sandbox executes against a file: first register, first seat —
    # the road that can be proven today leads the board.
    "sandbox": {"register": 1, "branch_seat": 0,
                "reasoning": "only fully implementable road (image file); "
                             "leads the board as the proven seat"},
    # Odin is the Samsung hardware road: register 2, seat 0.
    "odin": {"register": 2, "branch_seat": 0,
             "reasoning": "Samsung download mode is the hardware road of "
                          "record for SM-A166B/E/M; second register, gated"},
    # Fastboot NOT-APPLICABLE on Samsung: register 2 (hardware roads)
    # branch seat 65 — the last seat, the road that ends at the wall.
    "fastboot": {"register": 2, "branch_seat": 65,
                 "reasoning": "hardware-road register, terminal branch seat: "
                              "on Samsung this road ends at a proven wall"},
    # EDK2 chainload staged road: register 3 — beyond the hardware
    # road, because it rides ON the Odin road (boot.img via download
    # mode) and is not yet seated end-to-end.
    "edk2_chainload": {"register": 3, "branch_seat": 0,
                       "reasoning": "staged road riding the Odin seat; own "
                                    "register until mkbootimg+device seat it"},
    # Host/driver seats: register 15, the last — the host is the
    # ground every other seat stands on, seated last like a root.
    "host_drivers": {"register": 15, "branch_seat": 0,
                     "reasoning": "host ground seat; every transport "
                                  "inherits its driver facts from here"},
}
REGISTERS, BRANCH_SEATS = 15, 66  # 15 × 66 = 990 seat board


class GateRefusal(Exception):
    """A refusal with coordinates: reasoning + proof + lift.

    Standing order 2026-12-14: a gate without reasoning and proof
    prints as a CLAIM, not a finding. Every refusal raised here
    carries all three, plus the seat coordinate it fired at.
    """

    def __init__(self, gate: str, reasoning: str, proof: str, lift: str):
        self.gate, self.reasoning, self.proof, self.lift = gate, reasoning, proof, lift
        super().__init__(f"[{gate}] {reasoning} | proof: {proof} | lift: {lift}")

    def as_dict(self) -> dict:
        return {"gate": self.gate, "reasoning": self.reasoning,
                "proof": self.proof, "lift": self.lift}


# ── Hash-chained log ───────────────────────────────────────────────
# MECHANISM: length-prefixed field hashing (construction credited
# to the shim/driver cores): each entry head = SHA256(prev_head ||
# len(field)||field for each field). Length prefixes kill the
# field-boundary ambiguity ("ab"+"c" vs "a"+"bc") a naive concat
# chain would silently allow. Genesis head is 32 zero bytes.
GENESIS = "00" * 32


def _chain_head(prev_hex: str, fields: list[str]) -> str:
    h = hashlib.sha256(bytes.fromhex(prev_hex))
    for f in fields:
        b = f.encode("utf-8")
        h.update(struct.pack(">Q", len(b)))
        h.update(b)
    return h.hexdigest()


@dataclass
class HashChain:
    """Append-only measurement log; replay must reproduce heads."""

    entries: list[dict] = field(default_factory=list)

    @property
    def head(self) -> str:
        return self.entries[-1]["head"] if self.entries else GENESIS

    def append(self, kind: str, detail: str) -> dict:
        fields = [kind, detail]
        entry = {"seq": len(self.entries), "kind": kind, "detail": detail,
                 "prev": self.head, "head": _chain_head(self.head, fields)}
        self.entries.append(entry)
        return entry

    def verify(self) -> bool:
        prev = GENESIS
        for i, e in enumerate(self.entries):
            if e["seq"] != i or e["prev"] != prev:
                return False
            if e["head"] != _chain_head(prev, [e["kind"], e["detail"]]):
                return False
            prev = e["head"]
        return True


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


# ── Bundle seat ────────────────────────────────────────────────────
@dataclass
class Bundle:
    """A verified shim bundle directory (the seated bundle shape)."""

    path: Path
    model: str
    files: dict[str, str]  # name -> sha256 (from SHA256SUMS, verified)
    policy: dict

    @property
    def efi_path(self) -> Path:
        return self.path / EFI_NAME


def load_bundle(bundle_dir: str | Path, expect_model: str | None = None) -> Bundle:
    """Load + verify a bundle: SHA256SUMS replay, policy model match.

    Fail-closed: missing file, hash mismatch, or model disagreement
    refuses with coordinates. A bundle that cannot prove itself
    does not travel on any road, sandbox included.
    """
    path = Path(bundle_dir)
    if not path.is_dir():
        raise GateRefusal(
            "bundle:absent",
            f"bundle directory {path} does not exist",
            "Path.is_dir() is False at load time",
            "seat a bundle dir (SM-A166B/E/M under a16-shim-unlocked-2026-12-22/bundles/)")
    sums_file = path / "SHA256SUMS"
    if not sums_file.is_file():
        raise GateRefusal(
            "bundle:no-sums",
            "bundle carries no SHA256SUMS; unverifiable bytes do not travel",
            f"{sums_file} absent",
            "regenerate the bundle with package_bundles.py so SHA256SUMS seats")
    files: dict[str, str] = {}
    for line in sums_file.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        digest, _, name = line.partition("  ")
        name = name.strip().lstrip("*")
        target = path / name
        if not target.is_file():
            raise GateRefusal(
                "bundle:missing-file",
                f"SHA256SUMS names {name} but the file is absent",
                f"{target} not a file",
                "restore the bundle file or regenerate the bundle entire")
        actual = sha256_file(target)
        if actual != digest.strip():
            raise GateRefusal(
                "bundle:hash-mismatch",
                f"{name} hashes {actual}, SHA256SUMS seats {digest.strip()}",
                "SHA-256 recomputed from bytes at load",
                "restore the seated bytes; a mutated bundle is a new bundle "
                "and must be re-seated under its own sums")
        files[name] = actual
    policy_path = path / "policy.json"
    if not policy_path.is_file() or "policy.json" not in files:
        raise GateRefusal(
            "bundle:no-policy",
            "bundle policy.json absent or unseated in SHA256SUMS",
            f"policy file present={policy_path.is_file()}, in sums={'policy.json' in files}",
            "regenerate the bundle; policy travels with the binary or not at all")
    policy = json.loads(policy_path.read_text(encoding="utf-8"))
    model = policy.get("model", "")
    if not SAMSUNG_MODEL_RE.match(model or ""):
        raise GateRefusal(
            "bundle:model-shape",
            f"policy model {model!r} is not a Samsung SM- shape",
            "policy.json model field read at load",
            "seat a bundle whose policy names its SM- model")
    if expect_model is not None and model != expect_model:
        raise GateRefusal(
            "bundle:model-mismatch",
            f"bundle is for {model}, caller asked {expect_model}",
            "policy.json model vs expect_model argument",
            f"load the {expect_model} bundle; cross-model flashing refuses")
    if EFI_NAME not in files:
        raise GateRefusal(
            "bundle:no-efi",
            f"bundle carries no {EFI_NAME} in SHA256SUMS",
            f"seated files: {sorted(files)}",
            "regenerate the bundle with its EFI binary seated")
    return Bundle(path=path, model=model, files=files, policy=policy)


def check_efi_aarch64(efi_path: Path) -> dict:
    """PE/COFF header check: MZ magic, PE signature, machine 0xAA64.

    This is a measured seat, not a claim: the seated BOOTAA64.EFI
    reads MZ / PE\\0\\0 / 0xAA64 from its own bytes. A wrong-arch
    binary refuses here instead of at a device that cannot speak.
    """
    data = Path(efi_path).read_bytes()[:4096]
    if len(data) < 0x40 or data[:2] != b"MZ":
        raise GateRefusal(
            "efi:not-pe",
            f"{efi_path} lacks the MZ DOS magic; not a PE/COFF EFI binary",
            f"first bytes {data[:2]!r}",
            "seat a real BOOTAA64.EFI from the shim build")
    pe_off = struct.unpack_from("<I", data, 0x3C)[0]
    if pe_off + 6 > len(data) or data[pe_off:pe_off + 4] != b"PE\x00\x00":
        raise GateRefusal(
            "efi:no-pe-sig",
            f"PE signature absent at offset {pe_off:#x}",
            "header bytes read at the seated e_lfanew offset",
            "seat a real BOOTAA64.EFI from the shim build")
    machine = struct.unpack_from("<H", data, pe_off + 4)[0]
    if machine != PE_MACHINE_AARCH64:
        raise GateRefusal(
            "efi:wrong-arch",
            f"COFF machine {machine:#06x} is not AArch64 ({PE_MACHINE_AARCH64:#06x})",
            "machine field read from the PE header bytes",
            "build/seat the AArch64 EFI; x86_64 EFI cannot chainload on A16")
    return {"mz": True, "pe_offset": pe_off, "machine": hex(machine),
            "arch": "AArch64", "status": "PASS"}


# ── Host / driver seats (cross-platform, dry-run) ──────────────────
# MECHANISM: host facts are detected with stdlib platform only;
# driver seats are PLANS (what would be installed/checked), never
# installs. This module never writes udev rules, loads kexts, or
# binds WinUSB — a plan builder that installs drivers by side
# effect would be a mouth. `system` is injectable so every host
# seat is testable from any machine (cross-platform claim proven
# by test, not asserted by header).
HOSTS = ("linux", "darwin", "windows")


def detect_host(system: str | None = None) -> dict:
    raw = system if system is not None else platform.system()
    norm = {"linux": "linux", "darwin": "darwin", "windows": "windows"}.get(raw.lower())
    if norm is None:
        raise GateRefusal(
            "host:unknown",
            f"host system {raw!r} has no seated driver plan",
            "platform.system() value at detect time",
            "seat a driver plan for this host before any transport runs on it")
    return {"host": norm, "raw_system": raw,
            "machine": platform.machine(),
            "seat": TRANSPORT_SEATS["host_drivers"]}


def driver_plan(host: str) -> dict:
    """Per-host USB driver seat plan (dry-run; installs nothing)."""
    if host not in HOSTS:
        raise GateRefusal("host:unknown", f"no driver plan seated for {host!r}",
                          f"seated hosts: {list(HOSTS)}",
                          "seat the host plan first (linux/darwin/windows)")
    plans = {
        "linux": {
            "driver_seat": "kernel usbfs + udev rule (plan only)",
            "steps": [
                {"argv": ["lsusb", "-d", "04e8:685d"],
                 "purpose": "confirm Samsung download-mode device enumerated"},
                {"argv": ["ls", "-l", "/dev/bus/usb"],
                 "purpose": "confirm usbfs node permissions for the operator"},
            ],
            "udev_rule_plan": (
                'SUBSYSTEM=="usb", ATTR{idVendor}=="04e8", '
                'ATTR{idProduct}=="685d", MODE="0660", GROUP="plugdev"'),
            "reasoning": "Linux needs no vendor driver for Odin-class bulk "
                         "USB; access is a udev permission seat, planned "
                         "here and installed only by the operator's hand",
        },
        "darwin": {
            "driver_seat": "IOKit user client, no kext (plan only)",
            "steps": [
                {"argv": ["system_profiler", "SPUSBDataType"],
                 "purpose": "confirm Samsung download-mode device enumerated"},
            ],
            "udev_rule_plan": None,
            "reasoning": "macOS binds no kernel driver to the Odin "
                         "interface by default; user-space IOKit access "
                         "is the seat, and DriverKit is NOT-SEATED "
                         "until a signed extension is the founder's order",
        },
        "windows": {
            "driver_seat": "WinUSB binding for 04e8:685d (plan only)",
            "steps": [
                {"argv": ["pnputil", "/enum-devices", "/connected"],
                 "purpose": "confirm Samsung download-mode device enumerated"},
            ],
            "udev_rule_plan": None,
            "reasoning": "Windows needs a WinUSB-class binding on the "
                         "download-mode interface before any Odin-class "
                         "tool can claim it; the binding is planned, "
                         "never performed by this module",
        },
    }
    return {"host": host, **plans[host], "executes": False,
            "seat": TRANSPORT_SEATS["host_drivers"]}


def usb_enumeration_plan(host: str) -> dict:
    """Dry-run USB enumeration plan: argv steps + seats waited for."""
    if host not in HOSTS:
        raise GateRefusal("host:unknown", f"no enumeration plan for {host!r}",
                          f"seated hosts: {list(HOSTS)}",
                          "seat the host plan first (linux/darwin/windows)")
    argv = {"linux": ["lsusb"], "darwin": ["system_profiler", "SPUSBDataType"],
            "windows": ["pnputil", "/enum-devices", "/connected"]}[host]
    return {"host": host, "executes": False,
            "steps": [{"argv": argv, "purpose": "enumerate USB devices (dry-run plan)"}],
            "seats_waited_for": USB_SEATS,
            "seat": TRANSPORT_SEATS["host_drivers"]}


_LSUSB_RE = re.compile(r"ID\s+([0-9a-fA-F]{4}):([0-9a-fA-F]{4})\s*(.*)")


def parse_lsusb(captured: str) -> list[dict]:
    """Parse captured `lsusb` output into VID:PID seats (pure)."""
    out = []
    for line in captured.splitlines():
        m = _LSUSB_RE.search(line)
        if m:
            vid, pid = m.group(1).lower(), m.group(2).lower()
            seat = next((k for k, v in USB_SEATS.items()
                         if v["vid"] == vid and v["pid"] == pid), None)
            out.append({"vid": vid, "pid": pid, "label": m.group(3).strip(),
                        "seat": seat})
    return out


def parse_system_profiler(captured: str) -> list[dict]:
    """Parse captured `system_profiler SPUSBDataType` VID/PID pairs."""
    out, vid = [], None
    for line in captured.splitlines():
        s = line.strip()
        if s.startswith("Vendor ID:"):
            m = re.search(r"0x([0-9a-fA-F]{4})", s)
            vid = m.group(1).lower() if m else None
        elif s.startswith("Product ID:") and vid:
            m = re.search(r"0x([0-9a-fA-F]{4})", s)
            if m:
                pid = m.group(1).lower()
                seat = next((k for k, v in USB_SEATS.items()
                             if v["vid"] == vid and v["pid"] == pid), None)
                out.append({"vid": vid, "pid": pid, "label": "", "seat": seat})
            vid = None
    return out


# ── Preflight + plan scaffolding ───────────────────────────────────
def _check(name: str, status: str, reasoning: str, lift: str = "") -> dict:
    # status ∈ PASS / FAIL / NOT-SEATED / NOT-APPLICABLE. NOT-SEATED
    # is honest absence with a lift, never a silent skip.
    return {"name": name, "status": status, "reasoning": reasoning, "lift": lift}


def _plan(transport: str, verdict: str, bundle: Bundle, preflight: list[dict],
          steps: list[dict], chain: HashChain, extra: dict | None = None) -> dict:
    chain.append("plan", f"{transport}:{bundle.model}:{verdict}")
    plan = {"transport": transport, "verdict": verdict, "model": bundle.model,
            "seat": TRANSPORT_SEATS[transport], "preflight": preflight,
            "steps": steps, "executes": False,
            "log": chain.entries, "chain_head": chain.head,
            "chain_valid": chain.verify()}
    if extra:
        plan.update(extra)
    return plan


def _bundle_preflight(bundle: Bundle) -> list[dict]:
    checks = [_check("bundle-hashes", "PASS",
                     f"{len(bundle.files)} files replayed against SHA256SUMS exact")]
    try:
        info = check_efi_aarch64(bundle.efi_path)
        checks.append(_check("efi-aarch64", "PASS",
                             f"PE machine {info['machine']} = AArch64, read from bytes"))
    except GateRefusal as r:
        checks.append(_check("efi-aarch64", "FAIL", r.reasoning, r.lift))
    known = bundle.model in KNOWN_BUNDLE_MODELS
    checks.append(_check(
        "model-seated", "PASS" if known else "NOT-SEATED",
        f"{bundle.model} is a seated bundle model" if known else
        f"{bundle.model} is SM-shaped but not a seated bundle model",
        "" if known else "founder seats the new variant bundle + policy"))
    return checks


# ── (1) Sandbox / AVD transport — the real executor ────────────────
# MECHANISM: Roadrunner sandbox is AVD-as-hardware with boot
# NOT-SEATED (no qemu); the image seat is a directory/file today.
# Flashing to it = writing the verified bundle into
# <image>/flashtool/<model>/ with a manifest, then proving the
# write by readback hash. Overwrite refuses without explicit
# replace=True (a silent overwrite would vanish the prior seat —
# dispositions are marked, never vanished). Writing inside the
# bundle source refuses (the source is evidence, not a target).
class SandboxTransport:
    name = "sandbox"

    def plan(self, bundle: Bundle, image_path: str | Path) -> dict:
        chain = HashChain()
        chain.append("preflight", f"sandbox:{bundle.model}")
        pre = _bundle_preflight(bundle)
        target = Path(image_path) / "flashtool" / bundle.model
        pre.append(_check("image-seat", "PASS",
                          f"target seat {target} (created at execute; "
                          "Roadrunner boot itself stays NOT-SEATED, no qemu)",
                          "qemu seated + AVD boot proven lifts boot, not this write"))
        steps = [{"argv": ["cp", str(bundle.path / n), str(target / n)],
                  "purpose": f"write {n} into sandbox image seat"}
                 for n in sorted(bundle.files)]
        steps.append({"argv": ["sha256sum", "-c", "SHA256SUMS"],
                      "purpose": "readback verify inside the image seat"})
        return _plan(self.name, "READY", bundle, pre, steps, chain,
                     {"target": str(target)})

    def execute(self, bundle: Bundle, image_path: str | Path,
                replace: bool = False) -> dict:
        """Actually flash the bundle into the sandbox image seat."""
        image = Path(image_path)
        target = image / "flashtool" / bundle.model
        if bundle.path.resolve() == target.resolve() or \
                bundle.path.resolve() in target.resolve().parents:
            raise GateRefusal(
                "sandbox:target-is-source",
                "sandbox target sits inside the bundle source; evidence "
                "is not a flash target",
                f"source {bundle.path} contains target {target}",
                "point image_path at the Roadrunner sandbox image seat")
        if target.exists() and any(target.iterdir()) and not replace:
            raise GateRefusal(
                "sandbox:seat-occupied",
                f"{target} already holds a flash; silent overwrite "
                "would vanish the prior seat",
                "target directory non-empty at execute time",
                "pass replace=True to mark-and-replace, or choose a fresh image seat")
        chain = HashChain()
        chain.append("execute", f"sandbox:{bundle.model}:{target}")
        target.mkdir(parents=True, exist_ok=True)
        written = {}
        for name in sorted(bundle.files):
            dst = target / name
            shutil.copyfile(bundle.path / name, dst)
            readback = sha256_file(dst)
            if readback != bundle.files[name]:
                raise GateRefusal(
                    "sandbox:readback-mismatch",
                    f"{name} readback {readback} != bundle {bundle.files[name]}",
                    "SHA-256 recomputed from the written bytes",
                    "investigate the image seat medium; the flash is not proven")
            written[name] = readback
            chain.append("write", f"{name}:{readback}")
        manifest = {"transport": self.name, "model": bundle.model,
                    "seat": TRANSPORT_SEATS[self.name], "files": written,
                    "source_bundle": str(bundle.path),
                    "log": chain.entries, "chain_head": chain.head}
        (target / "manifest.json").write_text(
            json.dumps(manifest, indent=2, sort_keys=True), encoding="utf-8")
        chain.append("manifest", f"manifest.json:{sha256_file(target / 'manifest.json')}")
        return {"transport": self.name, "verdict": "FLASHED-SANDBOX",
                "model": bundle.model, "target": str(target),
                "files": written, "manifest": str(target / "manifest.json"),
                "log": chain.entries, "chain_head": chain.head,
                "chain_valid": chain.verify(), "executes": True,
                "note": "sandbox image seat only; Roadrunner AVD boot "
                        "remains NOT-SEATED (no qemu) — built ≠ booted"}


# ── (2) Download-mode / Odin transport — plan only, gated ──────────
# MECHANISM: download mode is the Samsung road of record. The plan
# names heimdall-class argv steps (open-source Odin protocol) —
# as a PLAN. execute() refuses without BOTH a named device and
# the armed flag, and refuses further until a seated tool binary
# + live device probe exist. No bypass: there is deliberately no
# parameter, env var, or subclass hook that skips these gates.
class OdinTransport:
    name = "odin"

    def plan(self, bundle: Bundle, host: str | None = None) -> dict:
        host = host or detect_host()["host"]
        chain = HashChain()
        chain.append("preflight", f"odin:{bundle.model}:{host}")
        pre = _bundle_preflight(bundle)
        pre.append(_check("host-driver-seat", "PASS",
                          driver_plan(host)["reasoning"]))
        pre.append(_check(
            "device-present", "NOT-SEATED",
            "no live device probe in a dry-run plan; download-mode "
            "seat 04e8:685d is waited for, not assumed",
            "device in download mode + enumeration capture naming 04e8:685d"))
        pre.append(_check(
            "armed", "NOT-SEATED",
            "hardware flash requires the operator's explicit armed flag",
            "operator arms the flash by name for this device + bundle"))
        steps = [
            {"argv": usb_enumeration_plan(host)["steps"][0]["argv"],
             "purpose": "enumerate USB; wait for 04e8:685d download-mode seat"},
            {"argv": ["heimdall", "detect"],
             "purpose": "confirm Odin-protocol device answers (plan only)"},
            {"argv": ["heimdall", "print-pit"],
             "purpose": "read partition table; verify model before any write"},
            {"argv": ["heimdall", "flash", "--BOOT", "<boot.img>"],
             "purpose": "STAGED: only the EDK2 chainload boot.img rides "
                        "this road; raw EFI has no partition seat on Samsung"},
        ]
        return _plan(self.name, "PLAN-ONLY", bundle, pre, steps, chain,
                     {"host": host, "usb_seat": USB_SEATS["samsung_download_mode"]})

    def execute(self, bundle: Bundle, device: str | None = None,
                armed: bool = False) -> dict:
        if not device:
            raise GateRefusal(
                "odin:no-device",
                "Odin execute refuses without a named device",
                "device argument absent; dry-run plans never guess hardware",
                "name the download-mode device (04e8:685d) after enumeration")
        if not armed:
            raise GateRefusal(
                "odin:not-armed",
                "Odin execute refuses without the armed flag",
                "armed=False; a plan is not permission",
                "operator arms this exact device + bundle by name")
        # Device + armed still do not flash from this build: no
        # heimdall binary is seated and no live probe has run.
        # Naming the wall honestly is the built seat; pretending
        # to flash would be the claim.
        raise GateRefusal(
            "odin:tool-not-seated",
            "device named and armed, but no Odin-class tool binary is "
            "seated in this build and no live device probe has run",
            "shutil.which('heimdall') seat unchecked-by-design in Slice B; "
            "plan steps are argv data, never executed here",
            "seat heimdall (or Odin) + prove detect/print-pit against the "
            "named device, then wire execute under founder order")


# ── (3) Fastboot transport — NOT-APPLICABLE on Samsung, with proof ─
# MECHANISM: Samsung handsets expose no fastboot interface; the
# bootloader speaks download mode (Odin protocol). This is seated
# in the bundle's own policy (efi_seat: "Samsung exposes no UEFI
# shell and no fastboot") and in the A16 shim record. The verdict
# is therefore NOT-APPLICABLE by construction for SM- models —
# a proven wall with coordinates, not an unimplemented feature.
# A non-Samsung model gets the generic fastboot plan shape so the
# adapter is honest about where the road does exist.
class FastbootTransport:
    name = "fastboot"

    def plan(self, bundle: Bundle, model: str | None = None) -> dict:
        model = model or bundle.model
        chain = HashChain()
        chain.append("preflight", f"fastboot:{model}")
        if SAMSUNG_MODEL_RE.match(model):
            pre = [_check(
                "fastboot-interface", "NOT-APPLICABLE",
                f"{model} is Samsung: no fastboot interface exists to "
                "plan against; download mode (Odin) is the road",
                "none on Samsung hardware; road is OdinTransport / "
                "Edk2ChainloadTransport")]
            return _plan(self.name, "NOT-APPLICABLE", bundle, pre, [], chain,
                         {"proof": "bundle policy.json efi_seat seats 'Samsung "
                                   "exposes no UEFI shell and no fastboot'; "
                                   "A16 shim record concurs (no fastboot on "
                                   "Samsung, download mode/Odin is the road)",
                          "road_instead": ["odin", "edk2_chainload", "sandbox"]})
        pre = _bundle_preflight(bundle)
        pre.append(_check("device-present", "NOT-SEATED",
                          "generic fastboot plan; no live probe in dry-run",
                          "device in fastboot mode (18d1:d00d) + armed flag"))
        steps = [
            {"argv": ["fastboot", "devices"],
             "purpose": "confirm fastboot device answers (plan only)"},
            {"argv": ["fastboot", "getvar", "product"],
             "purpose": "verify product matches target model before write"},
            {"argv": ["fastboot", "flash", "boot", "<boot.img>"],
             "purpose": "flash boot image (plan only, gated like Odin)"},
        ]
        return _plan(self.name, "PLAN-ONLY", bundle, pre, steps, chain,
                     {"model": model, "usb_seat": USB_SEATS["google_fastboot"]})

    def execute(self, bundle: Bundle, model: str | None = None,
                device: str | None = None, armed: bool = False) -> dict:
        model = model or bundle.model
        if SAMSUNG_MODEL_RE.match(model):
            raise GateRefusal(
                "fastboot:not-applicable-samsung",
                f"{model} exposes no fastboot interface; execute is "
                "refused by construction, armed or not",
                "bundle policy efi_seat + A16 shim record: no fastboot "
                "on Samsung; download mode/Odin is the road",
                "no lift on Samsung hardware; use OdinTransport plan or "
                "the EDK2 chainload staged road")
        if not device or not armed:
            raise GateRefusal(
                "fastboot:not-armed",
                "fastboot execute refuses without named device + armed flag",
                f"device={device!r} armed={armed}",
                "name the fastboot device and arm by name")
        raise GateRefusal(
            "fastboot:tool-not-seated",
            "no fastboot binary seated in this build; plan only",
            "Slice B seats plans, not hardware execution",
            "seat platform-tools fastboot + live probe under founder order")


# ── (4) EDK2 chainload boot.img transport — the staged road ───────
# MECHANISM: Samsung will not run a bare BOOTAA64.EFI (no UEFI
# shell seat on the handset); the staged road packages the EDK2
# EFI as an Android boot.img kernel payload and flashes THAT via
# download mode on unlocked variants (SM-A166B/E/M), where AVB
# orange-state law is the owner's. This builder plans the
# packaging (mkbootimg argv), the AVB/vbmeta considerations, and
# the Odin handoff — and refuses execute until mkbootimg + device
# + armed all seat. Knox fuse law rides along: on unlocked
# variants the owner spends it knowingly or not at all (bundle
# policy vault:knox-fuse row); this plan never trips it silently.
class Edk2ChainloadTransport:
    name = "edk2_chainload"

    def plan(self, bundle: Bundle, host: str | None = None) -> dict:
        host = host or detect_host()["host"]
        chain = HashChain()
        chain.append("preflight", f"edk2_chainload:{bundle.model}:{host}")
        pre = _bundle_preflight(bundle)
        pre.append(_check(
            "unlocked-variant", "PASS" if bundle.model in KNOWN_BUNDLE_MODELS
            else "NOT-SEATED",
            f"{bundle.model} bundle is an unlocked-variant seat"
            if bundle.model in KNOWN_BUNDLE_MODELS else
            f"{bundle.model} unlock state unseated",
            "" if bundle.model in KNOWN_BUNDLE_MODELS else
            "founder seats the variant + unlock state; locked units refuse"))
        pre.append(_check(
            "mkbootimg-seated", "NOT-SEATED",
            "no mkbootimg binary seated in this build; packaging is planned",
            "seat mkbootimg (AOSP) + prove a boot.img header round-trip"))
        pre.append(_check(
            "knox-fuse", "NOT-SEATED",
            "custom boot image on Samsung spends the Knox warranty "
            "fuse; FUSE weighs 51, spent once, spent forever",
            "owner spends it knowingly by name, or the road stays staged"))
        steps = [
            {"argv": ["mkbootimg", "--kernel", str(bundle.efi_path),
                      "--ramdisk", "<empty-ramdisk>", "--header_version", "4",
                      "--output", f"boot-{bundle.model}.img"],
             "purpose": "package EDK2 BOOTAA64.EFI as boot.img payload (plan)"},
            {"argv": ["avbtool", "add_hash_footer", "--image",
                      f"boot-{bundle.model}.img", "--partition_name", "boot",
                      "--partition_size", "<from-pit>"],
             "purpose": "AVB hash footer under orange-state law (plan)"},
            {"argv": ["heimdall", "flash", "--BOOT", f"boot-{bundle.model}.img"],
             "purpose": "download-mode handoff via OdinTransport gates (plan)"},
        ]
        return _plan(self.name, "STAGED-PLAN", bundle, pre, steps, chain,
                     {"host": host, "rides": "odin",
                      "efi_sha256": bundle.files[EFI_NAME]})

    def execute(self, bundle: Bundle, device: str | None = None,
                armed: bool = False) -> dict:
        if not device or not armed:
            raise GateRefusal(
                "edk2:not-armed",
                "chainload execute refuses without named device + armed flag",
                f"device={device!r} armed={armed}",
                "name the download-mode device and arm by name, Knox "
                "consequence stated aloud")
        raise GateRefusal(
            "edk2:staged-not-seated",
            "staged road: mkbootimg unseated, no live device probe, "
            "boot.img round-trip unproven in this build",
            "preflight seats mkbootimg-seated + knox-fuse NOT-SEATED",
            "seat mkbootimg, prove boot.img packaging in the sandbox "
            "seat first, then wire execute under founder order")


TRANSPORTS = {"sandbox": SandboxTransport, "odin": OdinTransport,
              "fastboot": FastbootTransport, "edk2_chainload": Edk2ChainloadTransport}


def all_plans(bundle: Bundle, image_path: str | Path,
              host: str | None = None) -> dict:
    """Every transport's plan for one bundle — the redesign board."""
    host = host or detect_host()["host"]
    return {
        "model": bundle.model, "host": detect_host(host),
        "driver_plan": driver_plan(host),
        "usb_enumeration": usb_enumeration_plan(host),
        "plans": {
            "sandbox": SandboxTransport().plan(bundle, image_path),
            "odin": OdinTransport().plan(bundle, host),
            "fastboot": FastbootTransport().plan(bundle),
            "edk2_chainload": Edk2ChainloadTransport().plan(bundle, host),
        },
    }


if __name__ == "__main__":  # pragma: no cover - operator dry-run face
    import argparse
    ap = argparse.ArgumentParser(description="Flashtool transports (dry-run plans)")
    ap.add_argument("bundle", help="bundle directory (SM-A166B/E/M seat)")
    ap.add_argument("--image", default="roadrunner-sandbox-image",
                    help="sandbox image seat path (plan target)")
    ap.add_argument("--host", default=None, choices=list(HOSTS))
    args = ap.parse_args()
    print(json.dumps(all_plans(load_bundle(args.bundle), args.image, args.host),
                     indent=2, sort_keys=True))
# 93 — Live, Love, and let Love, Live.
