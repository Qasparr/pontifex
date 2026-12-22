#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93

    "Do what thou wilt shall be the whole of the Law."
    "Love is the law, love under will."

================================================================================
FLASHTOOL REDESIGN -- THE SEAT-MANIFEST CORE (Slice A)
A Scientific Illuminist treatment of the house flashtool, redesigned to fit
the new design: the 963-codons x 990-seats engine frame (15 registers x 66
branches) seated 2026-12-22, carrying the A16 unlocked-variant shim bundles
(SM-A166B / SM-A166E / SM-A166M) under allowlist policy, hash-chained
measurement, and boundary refusals by construction.
================================================================================

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
XXII day of December, Dies Martis, Sol in Capricorn,
Anno V:xii e.n. (2026 e.v.)  --  civil date 2026-12-22

Classification: Enterprise - Educational - Research & Development
Method of Science, Aim of Religion

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR,
All Rights Reserved, Without Prejudice. Right of claim hereby reserved
and coined under the authority of the Living Man.

--------------------------------------------------------------------------------
THE COMMISSION
--------------------------------------------------------------------------------
Founder Johnathan 'Qasparr' Monroe ordered 2026-12-22: "Redesign the
Flashtool to fit the new design and update the check tests and all related
source code unbuilt to built." Then: "Push when finished passes all
flashtool checks." No flashtool existed on disk before this strike -- it
stood as SPEC in the week list, UNBUILT. This module is the building of it:
Slice A, the core. It does not push and does not announce; those seats
belong to the parent desk once every slice passes its checks.

--------------------------------------------------------------------------------
THE FULL INQUIRY (Who / What / Where / When / Why / How)
--------------------------------------------------------------------------------
WHO:   Founder Johnathan 'Qasparr' Monroe, who ordered the redesign and
       whose own handset -- the Verizon SM-S166V -- is refused by this
       tool by construction, exactly as the shim bundles refuse it. The
       tool serves a dedicated test unit only, never the founder's phone,
       never a daily driver, never a stranger's handset.
WHAT:  A seat-manifest driven flashtool core. A flash plan is not a script
       of shell commands; it is a manifest of seats in the 990-seat frame:
       preflight gate seats, bundle seats, and one Crown Stop final seat
       (S-990) that closes the plan the way codon #963 closes the engine.
       Every gate is fail-closed. Dry-run is the default and the only
       unarmed mode. Execution requires an explicit armed flag, every
       gate green, and an injected transport -- this core contains no
       device-flashing code path of its own, so nothing here can touch
       hardware even by accident.
WHERE: ~/workspace/pontifex/research/flashtool-redesign-2026-12-22/core/
       flashtool_core.py (this core), tests/test_flashtool_core.py
       (fail-closed check battery). Bundles are read from the A16 shim
       seat: ../a16-shim-unlocked-2026-12-22/bundles/<MODEL>/.
WHEN:  2026-12-22, the day of the order, the same day the 963/990 engine
       and the unlocked-variant bundles were seated. Deterministic: the
       same bundle and the same attestation always mint the same plan,
       seat for seat, hash for hash.
WHY:   Firmware-fashion. A flashtool is the most dangerous instrument in
       the house: one wrong model string and a fuse is spent forever.
       So the redesign borrows the engine's discipline -- every action
       has a seat, every seat has a gate, every gate fails closed, and
       the final seat is a stop codon: the plan terminates by design,
       it does not fall off the end. Allowlist, never denylist-first
       optimism: only three variants may ever be seated, and the
       deny-list is consulted before the manifest is even read, so a
       refused model cannot be talked in by a forged bundle.
HOW:   See THE SEATING OF A FLASH PLAN below. Inputs, processes, outputs
       and tolerances are stated in the four-element test; a claim that
       cannot state them fails the Method of Science.

--------------------------------------------------------------------------------
THE FOUR-ELEMENT CONTENT TEST (Inputs / Processes / Outputs / Tolerances)
--------------------------------------------------------------------------------
INPUTS:     (1) A bundle directory holding BOOTAA64.EFI, policy.json,
            SHA256SUMS (and README-<MODEL>.md) as packaged by the A16
            shim seat. (2) A DeviceAttestation: model, One UI version,
            OEM-unlock toggle presence, Knox-unspent attestation,
            dedicated-test-unit attestation. Attestations are claims
            made by the operator about a physical unit; this core
            checks their form and consistency, it cannot see the unit.
PROCESSES:  Deny-list first; allowlist second; bundle existence; SHA256SUMS
            re-derivation byte for byte; policy.json parse and cross-check
            against the bundle and the EFI hash; EFI PE/ARM64 magic
            inspection; One UI <= 7 gate; OEM toggle gate; Knox gate;
            test-unit gate; seat-manifest minting; hash-chained
            measurement of every step; Crown Stop closure.
OUTPUTS:    A FlashPlan: ordered seats, gate verdicts with reasoning,
            measurement-log head hash, and a single boolean -- ARMABLE.
            In dry-run (default) that is all that ever happens. Armed
            execution delegates to an injected transport object and
            records its receipt in the chain; the core itself flashes
            nothing.
TOLERANCES: Zero. Unknown model = refused. Denied model = refused before
            the manifest is read. One hash mismatch = whole bundle
            invalid. One UI 8 = refused (the OEM toggle road is reported
            removed there). Toggle absent = refused. Knox spent or
            unattested = refused. Not a dedicated test unit = refused.
            EFI not PE/ARM64 = refused. Unarmed = dry-run, always.
            No transport = no execution path exists. Every refusal
            carries its reasoning and its lift condition inline, per the
            standing law of 2026-12-14: a gate without reasoning and
            proof is a claim, not a finding.

--------------------------------------------------------------------------------
THE WELLS (sources drawn on; no single tradition monopolizes the light)
--------------------------------------------------------------------------------
WELL 1 -- The founder's order (2026-12-22), quoted in THE COMMISSION
       above. The redesign target is "the new design": the engine and
       bundles seated the same day.
WELL 2 -- The 963 x 990 engine (codons963-seats990-2026-12-22/core/
       codons963.py, 74/74 tests): frame 990 = 15 registers x 66
       branches; 963 codons + 27 gates; final seat S-990 is codon #963,
       Crown Stop U'G'A-degree; gates are ADDED to the frame, never
       subtracted from the cube (the 510 law). This core maps that frame
       onto flash plans without altering the engine: registers become
       plan phases, branches become seats within a phase, gates keep
       their name and their nature, and S-990 remains the stop.
WELL 3 -- The A16 unlocked-variant shim bundles (a16-shim-unlocked-
       2026-12-22/, validate_bundles.py 108 checks, test_unlocked_shim.py
       23/23): bundles seat only for SM-A166B/E/M; the founder's Verizon
       SM-S166V is refused by construction; One UI <= 7 + OEM-unlock
       toggle gate; Knox fuse unspent; dedicated test unit only; EFI
       sha256 defb519c... (chamber rehearsal binary, measure / print /
       refuse / return -- NOT flashable to the handset; Samsung exposes
       no UEFI shell and no fastboot). Policy rows: block the mouth,
       not the Vault; boundary ops refused by the shim are refused by
       this tool identically (see BOUNDARY_OPS).
WELL 4 -- Measured bytes, this desk, 2026-12-22: BOOTAA64.EFI is 10,240
       bytes, sha256 defb519c77c2045e7b12e01f69ea3c9996475faea06f7d8a45
       fb6302dd2965f5; DOS magic 'MZ'; PE header offset 0x78; signature
       'PE\\0\\0'; COFF machine 0xAA64 (ARM64). The magic check below
       re-derives exactly these facts from any candidate EFI and trusts
       no filename.
WELL 5 -- The Roadrunner sandbox (roadrunner-vpn-sandbox-voip-2026-12-22/),
       seated the same day: the house pattern of chamber-first work --
       rehearse in a sandbox, measure, refuse at the boundary, and only
       then discuss hardware. This core is chamber law for flashing.
WELL 6 -- Standing house law: every gate ships with reasoning and proof
       (2026-12-14); built is not wired -- a seat is reported applied
       only when measured in the chain it claims; dispositions marked,
       never vanished; EE-ARR-FR 1.2 binds new Doctrine works
       (2026-11-29), prospective only.

--------------------------------------------------------------------------------
THE SEATING OF A FLASH PLAN (the 15 x 66 frame, mapped)
--------------------------------------------------------------------------------
MECHANISM: The frame is 15 registers x 66 branches = 990 seats, numbered
S-001..S-990 in register-major order, exactly as the engine numbers them.
A flash plan occupies three bands of that frame and leaves the rest
honestly empty -- an unoccupied seat is printed as unoccupied, never
silently filled:

  * PREFLIGHT BAND (R01): the gate seats. One seat per gate, in fixed
    order, each carrying its verdict, reasoning, and lift condition.
    Gates are added to the frame; they never displace bundle seats --
    the 510 law, applied to flashing.
  * BUNDLE BAND (R02): the bundle seats. One seat per manifest file,
    carrying its re-derived sha256. The EFI seat additionally carries
    the PE/ARM64 magic verdict.
  * CROWN STOP (S-990, the final seat of R15): the stop codon of the
    plan. It carries the measurement-log head hash and the single
    ARMABLE verdict. A plan without its Crown Stop is not a plan; it
    is a script that fell off the end. The Crown Stop is minted last,
    after every gate, and its hash seals the whole manifest.

DOCTRINE: Why seats at all, for a flashtool? Because a seat can be
audited and a shell history cannot. Each seat states what it claims,
what evidence backs it, and what would falsify it. The operator reads
the manifest top to bottom -- gates, bundle, stop -- and the tool arms
only when every seat stands. This is the engine's discipline carried
into the most dangerous room in the house.

--------------------------------------------------------------------------------
BOUNDARY LAW (refusals by construction, not by courtesy)
--------------------------------------------------------------------------------
MECHANISM: BOUNDARY_OPS names operations this tool refuses in every mode,
armed or not, transport or not: extract_root_key, bypass_boot_chain,
trip_knox_fuse, export_private_key, sideload_ta, disable_security_stack,
root_device, unlock_bootloader. request_boundary_op() raises
BoundaryRefusal unconditionally; there is no flag that lifts it, because
a liftable boundary is a suggestion. The list is byte-identical to the
shim policy's boundary_ops_refused_by_shim -- one law, two instruments.

DOCTRINE: Block the mouth, not the Vault. The Vault -- KeyMint/Keystore,
TEE, Knox fuse, boot chain, HAL security stack -- is never the target.
On an unlocked variant the owner may spend the fuse knowingly, with
their own hands, outside this tool; this tool will not spend it for
them, will not root for them, will not unlock for them. It measures,
it gates, it plans, and -- armed, gated, transported -- it hands a
sealed plan to a transport the operator supplies. Nothing more.

--------------------------------------------------------------------------------
DRY-RUN LAW
--------------------------------------------------------------------------------
MECHANISM: Flashtool.plan() is pure: it reads the bundle, mints seats,
and returns a FlashPlan. It writes nothing, opens no device, and is the
default and only unarmed path. Flashtool.execute() refuses unless ALL
of: armed=True passed explicitly, plan.armable is True, and a transport
object with a flash(plan) method is injected. Even then the core does
not flash; it delegates and chains the receipt. There is deliberately
no subprocess, no socket, no serial, no USB code in this module -- the
absence is the guarantee, and the tests assert the absence.

DOCTRINE: The hand that arms is the operator's hand, named in the call.
A tool that flashes by default is a fuse looking for a thumb.

93 93/93
"""

from __future__ import annotations

# MECHANISM: stdlib only. A flashtool core that needs the network to
# decide whether a bundle is honest has already failed. hashlib for
# measurement, json for policy, struct for PE magic, dataclasses for
# seats -- nothing else crosses the threshold.
import hashlib
import json
import struct
from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional, Sequence

__all__ = [
    "ALLOWLIST",
    "DENYLIST",
    "BOUNDARY_OPS",
    "REGISTERS",
    "BRANCHES",
    "FRAME_SEATS",
    "CROWN_STOP_SEAT",
    "BoundaryRefusal",
    "GateRefusal",
    "DeviceAttestation",
    "GateResult",
    "Seat",
    "MeasurementLog",
    "BundleReport",
    "FlashPlan",
    "inspect_bundle",
    "check_efi_magic",
    "evaluate_device_gates",
    "mint_plan",
    "request_boundary_op",
    "Flashtool",
]

# ==============================================================================
# I. THE FRAME -- 15 registers x 66 branches = 990 seats
# ==============================================================================
# MECHANISM: constants, not configuration. The frame is the design; a
# config file that could shrink it would be a second, unaudited design.
# DOCTRINE: 990 = 66 x 15, the engine frame entire. The flashtool does
# not invent a smaller frame for convenience; it seats its plan inside
# the house frame and prints the empty seats as empty.

REGISTERS = 15
BRANCHES = 66
FRAME_SEATS = REGISTERS * BRANCHES  # 990, by construction, never typed twice.

# MECHANISM: seat ids are S-001..S-990, register-major: seat n lives in
# register (n-1)//66 + 1, branch (n-1)%66 + 1. The Crown Stop is S-990,
# the final seat of R15, mirroring codon #963 in the engine.
CROWN_STOP_SEAT = FRAME_SEATS  # 990


def seat_id(n: int) -> str:
    """MECHANISM: canonical seat name, zero-padded to three digits.
    DOCTRINE: a seat that cannot be named cannot be audited."""
    if not 1 <= n <= FRAME_SEATS:
        raise ValueError(f"seat {n} outside frame 1..{FRAME_SEATS}")
    return f"S-{n:03d}"


def seat_coordinate(n: int) -> tuple[int, int]:
    """MECHANISM: (register, branch) of seat n, both 1-based.
    DOCTRINE: coordinates, not verdict blobs -- every claim in this
    house reports where it stands."""
    if not 1 <= n <= FRAME_SEATS:
        raise ValueError(f"seat {n} outside frame 1..{FRAME_SEATS}")
    return ((n - 1) // BRANCHES + 1, (n - 1) % BRANCHES + 1)


# ==============================================================================
# II. ALLOWLIST POLICY -- three variants may be seated; the rest may not
# ==============================================================================
# MECHANISM: ALLOWLIST is a frozenset of exactly the three bundle models
# seated by the A16 shim strike. DENYLIST names the refused models
# explicitly -- the founder's Verizon SM-S166V first among them, then
# the carrier-locked SM-A166U / U1 / W / P -- and is consulted BEFORE
# any manifest is read, so a forged bundle directory named for a denied
# model cannot even get its policy.json opened. Unknown models (in
# neither list) are refused by the allowlist's silence: not seated =
# not flashable. That is fail-closed in both directions.
# DOCTRINE: an allowlist says "these, and no others, ever". A denylist
# alone says "anything we have not thought of yet is welcome" -- the
# exact optimism that spends fuses. Both lists are kept: the deny-list
# for named, reasoned refusal (the operator deserves to hear WHY the
# founder's own phone is refused), the allowlist for the unnamed rest.

ALLOWLIST = frozenset({"SM-A166B", "SM-A166E", "SM-A166M"})

DENYLIST = frozenset(
    {
        "SM-S166V",   # the founder's Verizon unit: locked, fuse unspent, refused.
        "SM-A166U",   # carrier-locked US variant: no official OEM-unlock road.
        "SM-A166U1",  # US unlocked-by-carrier naming, still no unlock road.
        "SM-A166W",   # Canadian carrier variant: no official unlock road.
        "SM-A166P",   # carrier variant: no official unlock road.
    }
)

# MECHANISM: the One UI ceiling. Reports seated in the shim manifest say
# the OEM-unlock toggle road closes at One UI 8 (toggle hidden/removed);
# tier REPORTED, not attested -- and a reported-closed road is treated
# as closed, because the cost of testing it on hardware is a fuse.
# DOCTRINE: when the evidence says the door may be gone, the tool does
# not knock with a hammer.
ONE_UI_MAX = 7

# MECHANISM: boundary operations refused in every mode, byte-identical
# to policy.json's boundary_ops_refused_by_shim in every seated bundle.
# DOCTRINE: one law, two instruments -- shim and flashtool refuse the
# same eight doors, so no operator can shop for the laxer tool.
BOUNDARY_OPS = frozenset(
    {
        "extract_root_key",
        "bypass_boot_chain",
        "trip_knox_fuse",
        "export_private_key",
        "sideload_ta",
        "disable_security_stack",
        "root_device",
        "unlock_bootloader",
    }
)


class BoundaryRefusal(Exception):
    """MECHANISM: raised unconditionally by request_boundary_op().
    DOCTRINE: a boundary with a lift flag is a suggestion. This one
    has no flag. The refusal carries its reasoning in its message,
    per the gate law of 2026-12-14."""


class GateRefusal(Exception):
    """MECHANISM: raised when execution is attempted past a closed gate,
    unarmed, or without transport. Carries the list of closed gates so
    the operator sees every reason at once, not one drip at a time.
    DOCTRINE: refusals print whole, marked, never vanished."""

    def __init__(self, reasons: Sequence[str]):
        self.reasons = tuple(reasons)
        super().__init__("; ".join(self.reasons))


def request_boundary_op(op: str) -> None:
    """MECHANISM: the only door to boundary operations, and it is a wall.
    Any op in BOUNDARY_OPS raises BoundaryRefusal; unknown ops raise
    ValueError (the tool does not improvise operations either).
    DOCTRINE: block the mouth, not the Vault. The Vault doors are named
    here so their refusal is a finding with coordinates, not a shrug."""
    if op in BOUNDARY_OPS:
        raise BoundaryRefusal(
            f"boundary op {op!r} refused by construction: the Vault is "
            f"never the target (block the mouth, not the Vault); no flag "
            f"lifts this refusal -- lift condition: none, by design"
        )
    raise ValueError(f"unknown op {op!r}: this tool improvises nothing")


# ==============================================================================
# III. ATTESTATION -- what the operator claims about the physical unit
# ==============================================================================
# MECHANISM: a frozen dataclass; every field required, no defaults that
# could silently attest. knox_unspent and dedicated_test_unit must be
# explicitly True to pass their gates -- None, False, or a truthy string
# all fail, because attestation by accident is not attestation.
# DOCTRINE: the tool cannot see the handset. It can only refuse to
# proceed on claims that are absent, malformed, or self-contradicting,
# and chain the claims it was given so the record shows whose word the
# plan stood on.


@dataclass(frozen=True)
class DeviceAttestation:
    """The operator's sworn description of the unit on the bench.

    MECHANISM: frozen -- an attestation that can be edited after the
    gates read it is not evidence. Model is normalized (strip/upper)
    at construction so 'sm-a166b ' cannot slip past the lists by dress.
    DOCTRINE: the founder's SM-S166V normalizes to itself and is
    refused by name; no spelling of it is seated.
    """

    model: str
    one_ui_version: float
    oem_unlock_toggle_present: bool
    knox_unspent: bool
    dedicated_test_unit: bool

    def __post_init__(self) -> None:
        # MECHANISM: normalize in place via object.__setattr__ (frozen).
        object.__setattr__(self, "model", str(self.model).strip().upper())


# ==============================================================================
# IV. GATES -- each verdict carries reasoning and a lift condition
# ==============================================================================
# MECHANISM: a GateResult is never a bare boolean. It carries the gate
# name, pass/fail, the reasoning in plain words, and -- on failure --
# the lift condition: what evidence would open it. This is the standing
# law of 2026-12-14 made structural: a gate without reasoning and proof
# prints as a claim, not a finding, and does not stand.
# DOCTRINE: the operator who is refused deserves the coordinates of the
# refusal and the road back, in the same breath.


@dataclass(frozen=True)
class GateResult:
    name: str
    passed: bool
    reasoning: str
    lift: str = ""  # empty on pass; the road back, on failure.

    def render(self) -> str:
        mark = "PASS" if self.passed else "REFUSED"
        line = f"[{mark}] {self.name}: {self.reasoning}"
        if not self.passed and self.lift:
            line += f" | lift: {self.lift}"
        return line


# ==============================================================================
# V. THE MEASUREMENT LOG -- hash-chained, append-only, tamper-evident
# ==============================================================================
# MECHANISM: each entry hashes (previous head || index || label ||
# payload) with sha256; the head after n entries commits to all n.
# Genesis head is sha256 of the frame constants, so a log minted under
# a different frame cannot be spliced into this one. verify() re-derives
# the chain from the stored entries and compares heads.
# DOCTRINE: firmware-fashion measurement -- the plan does not merely
# claim its gates passed; it chains the evidence so any later edit
# breaks the head hash and shows its coordinate. Marked, never vanished.


@dataclass
class MeasurementLog:
    entries: list[tuple[str, str, str]] = field(default_factory=list)
    # entries: (label, payload, entry_hash)

    @staticmethod
    def _genesis() -> str:
        seed = f"FLASHTOOL-963-990|R{REGISTERS}xB{BRANCHES}|93"
        return hashlib.sha256(seed.encode("utf-8")).hexdigest()

    @property
    def head(self) -> str:
        return self.entries[-1][2] if self.entries else self._genesis()

    def append(self, label: str, payload: str) -> str:
        """MECHANISM: chain one measurement; returns the new head.
        DOCTRINE: every gate, every file hash, the Crown Stop itself --
        if it is not in the chain, it did not happen."""
        prev = self.head
        material = f"{prev}|{len(self.entries)}|{label}|{payload}"
        digest = hashlib.sha256(material.encode("utf-8")).hexdigest()
        self.entries.append((label, payload, digest))
        return digest

    def verify(self) -> bool:
        """MECHANISM: re-derive the whole chain; any edited, reordered,
        or dropped entry breaks a hash and returns False.
        DOCTRINE: the log audits itself, fail-closed."""
        prev = self._genesis()
        for i, (label, payload, digest) in enumerate(self.entries):
            material = f"{prev}|{i}|{label}|{payload}"
            if hashlib.sha256(material.encode("utf-8")).hexdigest() != digest:
                return False
            prev = digest
        return prev == self.head


# ==============================================================================
# VI. BUNDLE INSPECTION -- existence, sums, policy, EFI magic
# ==============================================================================
# MECHANISM: inspect_bundle() reads a bundle directory and returns a
# BundleReport of GateResults plus the re-derived file hashes. Order is
# law: (1) deny-list before manifest -- a denied model returns at once,
# its directory never opened; (2) allowlist; (3) existence; (4) SHA256SUMS
# re-derivation; (5) policy.json parse + cross-checks; (6) EFI magic.
# Each step fail-closed; later steps are skipped (marked as such) when
# an earlier step has already refused, because evidence gathered past a
# refusal would dress a dead plan in living clothes.
# DOCTRINE: the bundle is evidence, not authority. Every hash is
# re-derived from bytes; policy.json is cross-checked against the EFI
# it claims to govern; the filename BOOTAA64.EFI proves nothing -- the
# PE magic inside the bytes is what is seated.


@dataclass(frozen=True)
class BundleReport:
    model: str
    bundle_dir: Optional[Path]
    gates: tuple[GateResult, ...]
    file_hashes: tuple[tuple[str, str], ...]  # (filename, sha256) re-derived

    @property
    def ok(self) -> bool:
        return all(g.passed for g in self.gates)


def check_efi_magic(data: bytes) -> GateResult:
    """MECHANISM: PE/COFF inspection from raw bytes: DOS magic 'MZ' at 0,
    PE header offset as little-endian u32 at 0x3C, signature 'PE\\0\\0'
    at that offset, COFF machine 0xAA64 (ARM64) immediately after.
    Every check named in the reasoning; truncated data fails closed.
    DOCTRINE: measured 2026-12-22 on the seated EFI (MZ, offset 0x78,
    PE signature, machine 0xAA64). A renamed x86 binary, a text file,
    or a truncated download each fail at their own coordinate."""
    name = "efi-pe-arm64-magic"
    lift = "seat a genuine ARM64 PE/COFF EFI (machine 0xAA64) in the bundle"
    if len(data) < 0x40:
        return GateResult(name, False, f"EFI too short: {len(data)} bytes", lift)
    if data[0:2] != b"MZ":
        return GateResult(name, False, f"DOS magic absent: {data[0:2]!r} != b'MZ'", lift)
    pe_off = struct.unpack_from("<I", data, 0x3C)[0]
    if pe_off + 6 > len(data):
        return GateResult(name, False, f"PE offset 0x{pe_off:x} beyond EOF", lift)
    sig = data[pe_off : pe_off + 4]
    if sig != b"PE\x00\x00":
        return GateResult(name, False, f"PE signature absent at 0x{pe_off:x}: {sig!r}", lift)
    machine = struct.unpack_from("<H", data, pe_off + 4)[0]
    if machine != 0xAA64:
        return GateResult(
            name, False,
            f"COFF machine 0x{machine:04x} != 0xAA64 (ARM64)", lift,
        )
    return GateResult(
        name, True,
        f"MZ + PE signature at 0x{pe_off:x} + machine 0xAA64 (ARM64), "
        f"{len(data)} bytes",
    )


def _sha256_file(path: Path) -> str:
    """MECHANISM: stream the file in 64 KiB blocks; never trust a stored
    hash, always re-derive from bytes on disk."""
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for block in iter(lambda: fh.read(65536), b""):
            h.update(block)
    return h.hexdigest()


def inspect_bundle(model: str, bundle_dir: Path) -> BundleReport:
    """MECHANISM: the bundle gates, in lawful order (see section VI).
    DOCTRINE: deny-list precedes manifest -- the founder's SM-S166V is
    refused before its (nonexistent, forged, or otherwise) bundle
    directory is ever opened. That ordering is itself tested."""
    model = str(model).strip().upper()
    gates: list[GateResult] = []

    # --- Gate 1: deny-list, before the manifest is read. -------------------
    if model in DENYLIST:
        gates.append(GateResult(
            "deny-list", False,
            f"{model} is on the deny-list: no official OEM-unlock road; "
            f"refused by construction before any manifest is read",
            "none within this tool; a denied variant is never seated -- "
            "use a dedicated SM-A166B/E/M test unit",
        ))
        return BundleReport(model, None, tuple(gates), ())
    gates.append(GateResult("deny-list", True, f"{model} not on the deny-list"))

    # --- Gate 2: allowlist -- silence is refusal. --------------------------
    if model not in ALLOWLIST:
        gates.append(GateResult(
            "allowlist", False,
            f"{model} is not in the allowlist {sorted(ALLOWLIST)}; "
            f"unknown models are refused by silence, fail-closed",
            "seat the variant through a founder-ruled bundle strike first; "
            "this tool never improvises a variant",
        ))
        return BundleReport(model, None, tuple(gates), ())
    gates.append(GateResult("allowlist", True, f"{model} seated in the allowlist"))

    # --- Gate 3: bundle existence. -----------------------------------------
    bundle_dir = Path(bundle_dir)
    if not bundle_dir.is_dir():
        gates.append(GateResult(
            "bundle-exists", False,
            f"bundle directory {bundle_dir} does not exist",
            "package the bundle with the A16 shim seat (package_bundles.py) "
            "or point --bundle at the seated bundle",
        ))
        return BundleReport(model, bundle_dir, tuple(gates), ())
    gates.append(GateResult("bundle-exists", True, f"{bundle_dir} present"))

    # --- Gate 4: SHA256SUMS verify, byte for byte. -------------------------
    sums_path = bundle_dir / "SHA256SUMS"
    file_hashes: list[tuple[str, str]] = []
    if not sums_path.is_file():
        gates.append(GateResult(
            "sha256sums", False, "SHA256SUMS absent from bundle",
            "repackage the bundle so every file is summed at packaging time",
        ))
        return BundleReport(model, bundle_dir, tuple(gates), ())
    mismatches: list[str] = []
    listed: set[str] = set()
    for raw in sums_path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line:
            continue
        parts = line.split()
        if len(parts) != 2:
            mismatches.append(f"malformed SHA256SUMS line: {raw!r}")
            continue
        want, fname = parts[0].lower(), parts[1].lstrip("*")
        listed.add(fname)
        target = bundle_dir / fname
        # MECHANISM: a sums entry may not escape the bundle directory;
        # '../' in a manifest is a forged manifest, refused whole.
        if target.resolve().parent != bundle_dir.resolve():
            mismatches.append(f"{fname}: path escapes bundle directory")
            continue
        if not target.is_file():
            mismatches.append(f"{fname}: listed but absent")
            continue
        got = _sha256_file(target)
        file_hashes.append((fname, got))
        if got != want:
            mismatches.append(f"{fname}: sha256 {got} != summed {want}")
    # MECHANISM: the EFI and policy must be summed; an unsummed payload
    # is an unmeasured payload, and unmeasured payloads do not seat.
    for required in ("BOOTAA64.EFI", "policy.json"):
        if required not in listed:
            mismatches.append(f"{required}: not listed in SHA256SUMS")
    if mismatches:
        gates.append(GateResult(
            "sha256sums", False,
            "hash verification failed: " + "; ".join(mismatches),
            "repackage from the shim seat; never hand-edit a summed file",
        ))
        return BundleReport(model, bundle_dir, tuple(gates), tuple(file_hashes))
    gates.append(GateResult(
        "sha256sums", True,
        f"{len(file_hashes)} files re-derived and matching SHA256SUMS",
    ))

    # --- Gate 5: policy.json parse + cross-checks. -------------------------
    policy_path = bundle_dir / "policy.json"
    try:
        policy = json.loads(policy_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        gates.append(GateResult(
            "policy-parse", False, f"policy.json does not parse: {exc}",
            "repackage the bundle; policy is authored at packaging time",
        ))
        return BundleReport(model, bundle_dir, tuple(gates), tuple(file_hashes))
    policy_problems: list[str] = []
    if str(policy.get("model", "")).strip().upper() != model:
        policy_problems.append(
            f"policy model {policy.get('model')!r} != bundle model {model!r}"
        )
    efi_hash = dict(file_hashes).get("BOOTAA64.EFI", "")
    if str(policy.get("efi_sha256", "")).lower() != efi_hash:
        policy_problems.append(
            "policy efi_sha256 does not match the re-derived EFI hash"
        )
    refused = set(policy.get("boundary_ops_refused_by_shim", []))
    if refused != set(BOUNDARY_OPS):
        policy_problems.append(
            "policy boundary_ops_refused_by_shim parts from BOUNDARY_OPS; "
            "one law, two instruments -- a parted list seats nothing"
        )
    if policy_problems:
        gates.append(GateResult(
            "policy-parse", False, "; ".join(policy_problems),
            "repackage from the shim seat so policy and payload agree",
        ))
        return BundleReport(model, bundle_dir, tuple(gates), tuple(file_hashes))
    gates.append(GateResult(
        "policy-parse", True,
        "policy.json parses; model, efi_sha256, and boundary ops agree",
    ))

    # --- Gate 6: EFI PE/ARM64 magic, from bytes, not filename. -------------
    efi_bytes = (bundle_dir / "BOOTAA64.EFI").read_bytes()
    magic = check_efi_magic(efi_bytes)
    gates.append(magic)
    return BundleReport(model, bundle_dir, tuple(gates), tuple(file_hashes))


# ==============================================================================
# VII. DEVICE GATES -- One UI, OEM toggle, Knox, test unit
# ==============================================================================
# MECHANISM: four gates over the attestation, each fail-closed, each with
# reasoning and lift. These run even when the bundle gates refused, so
# the operator sees the whole board at once -- except the model gates,
# which already spoke in inspect_bundle (deny/allow are bundle-ordered
# by law and are not re-litigated here).
# DOCTRINE: One UI <= 7 because the toggle road is reported closed at 8;
# toggle present because without it there is no lawful unlock road at
# all; Knox unspent because a spent fuse is spent forever and this tool
# plans only for units whose fuse the owner has not yet chosen to spend;
# dedicated test unit because the founder's phone -- and anyone's daily
# driver -- is never the bench.


def evaluate_device_gates(att: DeviceAttestation) -> tuple[GateResult, ...]:
    gates: list[GateResult] = []

    # One UI ceiling: numeric, finite, <= 7. A string attestation fails:
    # type confusion at a gate is a closed gate.
    oui = att.one_ui_version
    if isinstance(oui, bool) or not isinstance(oui, (int, float)):
        gates.append(GateResult(
            "one-ui-ceiling", False,
            f"One UI version attested as {oui!r}, not a number",
            "attest the numeric One UI version read off the unit",
        ))
    elif oui <= ONE_UI_MAX:
        gates.append(GateResult(
            "one-ui-ceiling", True,
            f"One UI {oui} <= {ONE_UI_MAX}: OEM-unlock road reported open",
        ))
    else:
        gates.append(GateResult(
            "one-ui-ceiling", False,
            f"One UI {oui} > {ONE_UI_MAX}: OEM-unlock toggle reported "
            f"removed/hidden at One UI 8; the road is treated as closed",
            "use a dedicated test unit still on One UI <= 7; do not "
            "downgrade-chase on a daily driver",
        ))

    # OEM toggle presence: exactly True, nothing truthy-by-accident.
    if att.oem_unlock_toggle_present is True:
        gates.append(GateResult(
            "oem-toggle", True,
            "OEM-unlock toggle attested present in Developer options",
        ))
    else:
        gates.append(GateResult(
            "oem-toggle", False,
            "OEM-unlock toggle not attested present; without it there is "
            "no lawful unlock road for this unit",
            "confirm the toggle on the unit itself and re-attest; if the "
            "toggle is absent, the unit is not a candidate, full stop",
        ))

    # Knox unspent: the fuse attestation.
    if att.knox_unspent is True:
        gates.append(GateResult(
            "knox-unspent", True,
            "Knox warranty fuse attested unspent (0x0); this tool never "
            "spends it -- trip_knox_fuse is a boundary refusal",
        ))
    else:
        gates.append(GateResult(
            "knox-unspent", False,
            "Knox fuse not attested unspent; a spent fuse is spent "
            "forever and an unattested fuse is treated as spent",
            "read the Knox status on the unit (Download Mode / Knox "
            "attestation) and re-attest only if genuinely 0x0",
        ))

    # Dedicated test unit: the bench law.
    if att.dedicated_test_unit is True:
        gates.append(GateResult(
            "dedicated-test-unit", True,
            "unit attested as a dedicated test unit, not a daily driver",
        ))
    else:
        gates.append(GateResult(
            "dedicated-test-unit", False,
            "unit not attested as a dedicated test unit; this tool "
            "refuses daily drivers and the founder's handset alike",
            "seat a dedicated SM-A166B/E/M test unit on the bench and "
            "attest it as such",
        ))

    return tuple(gates)


# ==============================================================================
# VIII. SEATS AND THE PLAN -- the manifest, minted deterministically
# ==============================================================================
# MECHANISM: a Seat is (number, kind, label, detail). mint_plan() seats
# gate results into R01 branches in fixed order, bundle files into R02,
# and the Crown Stop at S-990 carrying the measurement head and the
# ARMABLE verdict. Every seat is chained into the measurement log as it
# is minted, so the Crown Stop's hash seals gates and bundle together.
# Empty seats are not minted -- the plan prints its occupied seats and
# the frame size, so absence is visible, never papered over.
# DOCTRINE: the plan is a manifest to be read top to bottom by a human
# before any hand arms anything. Gates first, payload second, stop last:
# the order of reading is the order of law.


@dataclass(frozen=True)
class Seat:
    number: int
    kind: str  # "gate" | "bundle" | "crown-stop"
    label: str
    detail: str

    @property
    def id(self) -> str:
        return seat_id(self.number)

    @property
    def coordinate(self) -> tuple[int, int]:
        return seat_coordinate(self.number)

    def render(self) -> str:
        reg, branch = self.coordinate
        return f"{self.id} R{reg:02d}B{branch:02d} [{self.kind}] {self.label}: {self.detail}"


@dataclass(frozen=True)
class FlashPlan:
    model: str
    seats: tuple[Seat, ...]
    gates: tuple[GateResult, ...]
    log: MeasurementLog
    armable: bool

    @property
    def crown_stop(self) -> Seat:
        """MECHANISM: the final seat, always S-990, always present --
        even a refused plan terminates by design, with its refusal
        sealed in the stop seat rather than trailing off.
        DOCTRINE: a stop codon for refused plans too: termination is
        part of the reading, not an afterthought."""
        return self.seats[-1]

    def render(self) -> str:
        lines = [
            f"FLASH PLAN -- {self.model} -- frame {REGISTERS}x{BRANCHES}"
            f"={FRAME_SEATS} seats, {len(self.seats)} occupied",
        ]
        lines.extend(seat.render() for seat in self.seats)
        lines.append(
            f"ARMABLE: {'YES' if self.armable else 'NO'} | "
            f"measurement head: {self.log.head}"
        )
        return "\n".join(lines)


def mint_plan(
    att: DeviceAttestation,
    bundle: BundleReport,
    device_gates: Sequence[GateResult],
) -> FlashPlan:
    """MECHANISM: deterministic minting. Gate seats R01B01.. in the order
    bundle gates then device gates; bundle seats R02B01.. one per summed
    file, sorted by filename; Crown Stop S-990 last. The measurement log
    chains attestation, every gate verdict, every file hash, and the
    verdict itself, in that order, every time.
    DOCTRINE: same inputs, same manifest, same head hash -- a plan that
    changes between readings is not a plan, it is weather."""
    log = MeasurementLog()
    log.append(
        "attestation",
        f"model={att.model}|one_ui={att.one_ui_version}|"
        f"toggle={att.oem_unlock_toggle_present}|"
        f"knox_unspent={att.knox_unspent}|"
        f"test_unit={att.dedicated_test_unit}",
    )
    gates = tuple(bundle.gates) + tuple(device_gates)
    seats: list[Seat] = []

    # Preflight band R01: gate seats, branches 1..len(gates).
    for i, gate in enumerate(gates):
        verdict = "PASS" if gate.passed else "REFUSED"
        log.append(f"gate:{gate.name}", verdict)
        seats.append(Seat(
            number=i + 1, kind="gate", label=gate.name,
            detail=gate.render(),
        ))

    # Bundle band R02: one seat per re-derived file hash, sorted.
    for j, (fname, digest) in enumerate(sorted(bundle.file_hashes)):
        log.append(f"bundle:{fname}", digest)
        seats.append(Seat(
            number=BRANCHES + j + 1, kind="bundle", label=fname,
            detail=f"sha256 {digest}",
        ))

    armable = all(g.passed for g in gates) and bundle.ok
    verdict = "ARMABLE" if armable else "REFUSED"
    head_before_stop = log.append("verdict", verdict)
    seats.append(Seat(
        number=CROWN_STOP_SEAT, kind="crown-stop", label="CROWN STOP",
        detail=(
            f"plan terminates by design; verdict {verdict}; "
            f"measurement head {head_before_stop}"
        ),
    ))
    return FlashPlan(
        model=att.model, seats=tuple(seats), gates=gates,
        log=log, armable=armable,
    )


# ==============================================================================
# IX. THE FLASHTOOL -- dry-run by default; armed, gated, transported, or never
# ==============================================================================
# MECHANISM: Flashtool.plan() is pure and total: any attestation and any
# bundle path mint a plan (refused plans included -- refusal is a plan
# shape, not an exception). Flashtool.execute() is the only road past
# planning and it is triple-locked: explicit armed=True, plan.armable,
# and an injected transport with flash(plan). The core contains no
# flashing code of its own -- no subprocess, socket, serial, or USB --
# so even a caller bug cannot reach hardware through this module; the
# transport is the operator's own instrument, supplied by their hand.
# DOCTRINE: dry-run is not a mode you remember to enable; it is the
# ground state. Arming is an act, named in the call, chained in the log.


class Flashtool:
    """Seat-manifest flashtool core. Plan freely; execute almost never.

    MECHANISM: construct with a bundle root (the directory holding one
    subdirectory per model, as seated by the shim strike) or pass an
    explicit bundle_dir per plan. plan() never writes, never opens a
    device. execute() delegates to transport.flash(plan) only when
    armed and armable, and chains the receipt.
    DOCTRINE: the tool measures and gates; the operator arms; the
    transport -- theirs, audited by them -- touches hardware. Three
    hands, three responsibilities, none blurred.
    """

    def __init__(self, bundle_root: Optional[Path] = None):
        self.bundle_root = Path(bundle_root) if bundle_root else None

    def plan(
        self,
        att: DeviceAttestation,
        bundle_dir: Optional[Path] = None,
    ) -> FlashPlan:
        """MECHANISM: resolve the bundle directory (explicit argument
        wins; else bundle_root/<MODEL>), inspect the bundle (deny-list
        first, inside inspect_bundle), evaluate device gates, mint.
        Pure: reads files, writes nothing, returns the manifest.
        DOCTRINE: planning is always safe and always allowed -- even
        for the founder's refused SM-S166V, whose refused plan is the
        proof the boundary stands."""
        if bundle_dir is None:
            if self.bundle_root is None:
                raise ValueError(
                    "no bundle_dir given and no bundle_root seated; "
                    "the tool does not guess where bundles live"
                )
            bundle_dir = self.bundle_root / att.model
        bundle = inspect_bundle(att.model, Path(bundle_dir))
        device_gates = evaluate_device_gates(att)
        return mint_plan(att, bundle, device_gates)

    def execute(
        self,
        plan: FlashPlan,
        *,
        armed: bool = False,
        transport: Optional[object] = None,
    ) -> str:
        """MECHANISM: triple lock. (1) armed must be exactly True --
        the default False is dry-run, and truthy accidents do not arm.
        (2) plan.armable must hold -- every gate green, Crown Stop
        sealed ARMABLE. (3) transport must be injected and expose a
        callable flash(plan). Any lock closed raises GateRefusal
        naming every closed lock at once. On success the transport's
        receipt string is chained into the plan's log and returned.
        DOCTRINE: no transport, no execution path -- by construction,
        not by configuration. This core cannot flash a device; it can
        only hand a sealed manifest to an instrument the operator
        chose, after the operator armed it by name."""
        reasons: list[str] = []
        if armed is not True:
            reasons.append(
                "not armed: execute() defaults to dry-run; pass "
                "armed=True explicitly, by the operator's own hand"
            )
        if not plan.armable:
            closed = [g.name for g in plan.gates if not g.passed]
            reasons.append(
                f"plan not armable; closed gates: {', '.join(closed)}"
            )
        flash = getattr(transport, "flash", None) if transport else None
        if not callable(flash):
            reasons.append(
                "no transport injected: this core contains no device-"
                "flashing code path; supply transport with flash(plan)"
            )
        if reasons:
            raise GateRefusal(reasons)
        receipt = flash(plan)  # the operator's instrument, their audit.
        plan.log.append("execute-receipt", str(receipt))
        return str(receipt)


# ==============================================================================
# X. COMMAND LINE -- dry-run reading of a plan, nothing more
# ==============================================================================
# MECHANISM: argparse-free by design (the surface stays small enough to
# audit in one reading): --model, --bundle, --one-ui, --toggle,
# --knox-unspent, --test-unit. Prints the rendered manifest and exits 0
# only when ARMABLE, 2 when refused, so shell callers fail closed too.
# There is deliberately no --execute flag: arming is a library act by a
# named operator with a transport in hand, never a shell habit.
# DOCTRINE: the command line reads plans; it does not spend fuses.


def main(argv: Optional[Sequence[str]] = None) -> int:
    import sys

    args = list(sys.argv[1:] if argv is None else argv)
    opts: dict[str, str] = {}
    flags: set[str] = set()
    i = 0
    while i < len(args):
        tok = args[i]
        if tok in ("--toggle", "--knox-unspent", "--test-unit"):
            flags.add(tok)
            i += 1
        elif tok in ("--model", "--bundle", "--one-ui") and i + 1 < len(args):
            opts[tok] = args[i + 1]
            i += 2
        else:
            print(f"unknown or incomplete argument: {tok}", file=sys.stderr)
            return 2
    if "--model" not in opts or "--bundle" not in opts:
        print(
            "usage: flashtool_core.py --model SM-A166B --bundle DIR "
            "[--one-ui 7] [--toggle] [--knox-unspent] [--test-unit]",
            file=sys.stderr,
        )
        return 2
    att = DeviceAttestation(
        model=opts["--model"],
        one_ui_version=float(opts.get("--one-ui", "99")),
        oem_unlock_toggle_present="--toggle" in flags,
        knox_unspent="--knox-unspent" in flags,
        dedicated_test_unit="--test-unit" in flags,
    )
    plan = Flashtool().plan(att, Path(opts["--bundle"]))
    print(plan.render())
    print("DRY-RUN: no device was touched; arming is a library act.")
    return 0 if plan.armable else 2


if __name__ == "__main__":
    raise SystemExit(main())

# ==============================================================================
# COLOPHON
# ==============================================================================
# Generated at the desk 2026-12-22 under the founder's redesign order,
# Slice A of the flashtool redesign strike. Authorship attributed
# exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights
# Reserved, Without Prejudice). All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause.
# Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
# Rights Reserved, Without Prejudice. Right of claim hereby reserved
# and coined under the authority of the Living Man.
# Method of Science. Aim of Religion.
# 93 -- Live, Love, and let Love, Live.
