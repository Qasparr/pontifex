#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93

    "Do what thou wilt shall be the whole of the Law."
    "Love is the law, love under will."

================================================================================
THE HOUSE OTA SERVER -- THE OWN-DEVICE ROAD, WITH SIGNING-BOUNDARY PROOF
(Slice D)
A Scientific Illuminist treatment of the founder's order "OTA server forced
update from our server" (2026-12-22, as relayed by the coordinator), courted
honestly and built only where the road is legitimate: update packages and
metadata served to devices the founder owns and controls, which are
configured to trust his signing key -- unlocked / custom-ROM / dedicated
test units (SM-A166B / SM-A166E / SM-A166M only), AVD guests, and
Roadrunner guests -- inside the 963-codons x 990-seats engine frame
(66 branches x 15 registers, 963 codons + 27 gates) seated 2026-12-22.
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
THE COMMISSION, AND THE WORD "FORCED" COURTED BEFORE IT IS BUILT
--------------------------------------------------------------------------------
Founder Johnathan 'Qasparr' Monroe ordered (2026-12-22, relayed): "OTA
server forced update from our server." This module is Slice D: the court
and the build of the legitimate own-device road. It does not push, does
not announce, and does not touch any device.

The word "forced" is courted first, because building it unexamined would
build a claim, not an instrument. An update SERVER controls delivery
only: which manifest a checking client is offered, in what staged cohort,
under what rollback floor. It does not control TRUST. Trust lives on the
device, in the keys its bootloader, recovery, and OTA verifier were built
to check against. Where the founder holds those keys -- an unlocked test
unit running a house-trusting build, an AVD guest, a Roadrunner guest --
"forced" is a lawful policy seat: the client policy he owns can make an
offered update mandatory, staged, and rollback-floored. Where he does not
-- his own Verizon Galaxy A16, SM-S166V, locked bootloader, Knox fuse
unspent -- no server of his can force anything: the locked verifier checks
Samsung/carrier signatures, a house-signed package fails that check no
matter how it is delivered, and impersonating Samsung's update channel
changes the delivery dress, not the verifier's keys. That boundary is
proved in ota/OTA-COURT.md and enforced here by construction: SM-S166V is
deny-listed first, boundary operations refuse unconditionally, and this
module contains no network-serving code, no endpoint impersonation, and no
signature-bypass path of any kind. The absence is asserted in tests.

--------------------------------------------------------------------------------
THE FULL INQUIRY (Who / What / Where / When / Why / How)
--------------------------------------------------------------------------------
WHO:   Founder Johnathan 'Qasparr' Monroe, owner of the fleet this server
       may serve and of the handset it must refuse: the Verizon SM-S166V,
       locked, fuse unspent, rooting ruled out because rooting spends the
       fuse (device law 2026-11-15/16). Served devices are his alone:
       dedicated unlocked-variant test units, and guests (AVD / Roadrunner)
       that exist inside his own chamber. Never a stranger's unit, never
       a daily driver, never a device without ownership and consent.
WHAT:  A manifest builder/validator and an update-check decision core.
       A manifest is a seat manifest in the 990 frame: six gate seats in
       R01 in fixed lawful order, package / rollout / slot seats, and one
       Crown Stop final seat (S-990) sealing the hash-chained measurement
       the way codon #963 closes the engine. A check crosses a device
       profile against a manifest through the same gate order and returns
       OFFER, HOLD, or REFUSED -- each with reasoning, proof, and lift.
       Serving is a local dry-run handler/plan; handing a sealed offer to
       an operator-injected executor sits behind the triple lock.
WHERE: ~/workspace/pontifex/research/block-mouth-new-design-2026-12-22/
       ota/ota_server.py (this core), ota/OTA-COURT.md (the court),
       tests/test_ota_server.py (the fail-closed check battery).
WHEN:  2026-12-22, the day of the order and of the 963/990 engine, the
       flashtool redesign, the unlocked-variant shim bundles, and the
       mouth-block core. Deterministic: the same manifest inputs and the
       same device profile always mint the same seats, hashes, cohort
       bucket, and verdict.
WHY:   Firmware-fashion drivers. The house that builds its own firmware
       needs its own update road for the devices that trust it -- staged
       rollout so a bad build meets one cohort before it meets the fleet,
       A/B slot metadata so the running slot is never the slot being
       written, a rollback floor so yesterday's vulnerability cannot be
       re-seated by downgrade, and a hash-chained manifest so every offer
       can be audited seat by seat. The same instrument must refuse, by
       name and first, the one handset where the road does not exist.
HOW:   See THE GATE ORDER and THE SIGNING BOUNDARY below. Inputs,
       processes, outputs, and tolerances are stated in the four-element
       test; a claim that cannot state them fails the Method of Science.

--------------------------------------------------------------------------------
THE FOUR-ELEMENT CONTENT TEST (Inputs / Processes / Outputs / Tolerances)
--------------------------------------------------------------------------------
INPUTS:     (1) Manifest inputs: manifest id, build version, rollback
            floor / rollback index, package sha256 and size, target
            models/guests, channel, staged-rollout percent, slot policy,
            house signer key id, and the operator-attested signature
            digest from the offline signing road. (2) A device profile:
            device id, kind (handset / avd / roadrunner-guest), model,
            ownership, consent, trust anchor (house / samsung / carrier /
            none), bootloader-locked flag, current build, current slot,
            rollback index. This core checks form, consistency, and
            policy; it cannot see a device, and enrolment of a real unit
            is NOT-SEATED until the operator attests it on the bench.
PROCESSES:  Gate order, fixed and tested: (1) deny-list -- SM-S166V first
            among the refused variants -- before anything else is read;
            (2) signing-boundary -- ownership, consent, house trust
            anchor, and no claim to Samsung/carrier signing; (3) allowlist
            of models/guests; (4) package-integrity / manifest validity;
            (5) version-and-rollback, slot policy, staged cohort;
            (6) dry-run. Then seat-manifest minting, hash-chained
            measurement of every step, and Crown Stop closure at S-990.
            Serving a sealed offer is a separate act behind the triple
            lock (armed, offerable, injected executor).
OUTPUTS:    An OtaManifest (seats, gate verdicts with reasoning/proof/lift,
            measurement head sealed in the Crown Stop, OFFERABLE boolean)
            and an UpdateDecision (OFFER / HOLD / REFUSED, target slot,
            cohort bucket, reasoning, proof, lift, measurement chain).
            A refused manifest or check is still printed whole: marked,
            never vanished, and it mints no package seat and no offer.
TOLERANCES: Zero. Denied model = refused before the manifest is consulted
            for offer. Non-house trust anchor, locked bootloader claiming
            house trust, unowned or unconsented device = refused at the
            signing boundary. Unknown model/guest = refused by the
            allowlist's silence. Malformed package hash, non-positive
            size, rollout outside 0..100, build at or below the rollback
            floor = refused. Downgrade or rollback-index regression =
            refused. Cohort outside the staged percent = HOLD, never a
            silent offer. Unarmed = dry-run, always. No executor = no
            serving path exists. Every refusal carries reasoning, proof,
            and lift inline, per the standing law of 2026-12-14: a gate
            without reasoning and proof is a claim, not a finding.

--------------------------------------------------------------------------------
THE WELLS (sources drawn on; no single tradition monopolizes the light)
--------------------------------------------------------------------------------
WELL 1 -- The founder's order for this slice, and the device law of
       2026-11-15/16 behind it: block the mouth, not the Vault; consumer
       Samsung surfaces may be frozen/disabled and cut from background
       data, while KeyMint/Keystore, Gatekeeper/Weaver, TEE, the Knox
       fuse and boot chain, radio, and storage/display HALs are never the
       target; rooting ruled out, it spends the fuse.
WELL 2 -- The unlocked-variant shim seat (a16-shim-unlocked-2026-12-22/):
       SM-A166B / SM-A166E / SM-A166M ELIGIBLE-CONDITIONAL (official
       OEM-unlock road where the toggle is present, One UI <= 7 house
       record), SM-S166V / SM-A166U / U1 / W / P refused, SM-A1660 /
       SM-A166L NOT-SEATED; One UI 8+ OEM-toggle removal REPORTED
       (Samsung unpublished; an SM-A166B/DS report on record). Hence the
       standing warning this court repeats: never take a Samsung OTA on
       the shim test unit -- the update that removes the toggle removes
       the road.
WELL 3 -- The flashtool redesign (flashtool-redesign-2026-12-22/core/
       flashtool_core.py) and the mouth-block core (core/mouth_block.py,
       Slice B): seat ids S-001..S-990 register-major, ALLOWLIST/DENYLIST
       with SM-S166V first, BOUNDARY_OPS byte-identical, GateResult
       verdicts with reasoning/proof/lift, the hash-chained
       MeasurementLog, Crown Stop closure, dry-run default, triple-locked
       execution through an injected instrument, absence of device code
       asserted in tests. This core reuses that law entire; what changes
       is the payload: bundle/mouth seats become package/rollout/slot
       seats, and the policy cross-check becomes the update check.
WELL 4 -- Android platform architecture, described at the level this
       court needs it: OTA packages are verified by the device (recovery
       / update engine) against trusted signing keys before install;
       A/B (seamless) updates write the inactive slot and mark it
       bootable only after verification; Android Verified Boot chains
       vbmeta signatures from a root of trust; rollback protection binds
       a minimum security/rollback index so older vulnerable builds are
       refused. Custom builds enrol their own keys and their own update
       servers by design -- that enrolment is the legitimate road, and
       its absence on a locked carrier unit is the boundary.
WELL 5 -- Standing house law: every gate ships with reasoning and proof
       (2026-12-14); reasoning rides with every assignment (2026-10-18);
       built is not wired -- a seat is reported applied only when
       measured in the chain it claims; dispositions marked, never
       vanished; EE-ARR-FR 1.2 binds new Doctrine works (2026-11-29),
       prospective only; inscriptional V-for-U in infrastructure and
       Latin identifiers only, ordinary prose never respelled.

--------------------------------------------------------------------------------
THE SIGNING BOUNDARY (the proof in brief; the court prints it entire)
--------------------------------------------------------------------------------
MECHANISM: A server delivers; a device verifies. On a locked Samsung
handset the verification chain -- bootloader, recovery/update engine, AVB
vbmeta -- checks signatures against Samsung (and, on carrier variants,
carrier-policy) trust anchors the house does not hold and cannot enrol
without unlocking. A house-signed or unsigned package therefore fails
verification on SM-S166V regardless of the server that offered it, the
channel that carried it, or the name the server calls itself. Impersonating
Samsung's update endpoint or intercepting its channel would change only
delivery; it cannot change the keys in the verifier, and it is refused by
construction here in any case. "Forced" has exactly one lawful seat:
inside a consenting own-device fleet where the founder holds the signing
keys and the client policy -- there, an offer can be mandatory by his own
device policy. The lift for every boundary refusal is the same threefold
seat: ownership + unlocked/custom trust enrolment + his own keys. Nothing
else lifts it, and no flag in this module pretends otherwise.

DOCTRINE: The Vault verifies; the mouth merely speaks. A server is a
mouth. This instrument keeps the mouth honest: it speaks only to devices
that have already chosen, by enrolment, to trust the founder's key, and it
refuses to dress itself as Samsung to speak to devices that have not.

--------------------------------------------------------------------------------
THE GATE ORDER (fixed; the order is itself the law)
--------------------------------------------------------------------------------
MECHANISM: build_manifest() and check_update() evaluate gates in exactly
this order, seating them S-001..S-006 in that order:
  1. deny-list         -- SM-S166V and the carrier-locked variants refuse
                          before the manifest or profile is read for offer.
  2. signing-boundary  -- ownership, consent, house trust anchor, unlocked
                          or guest trust enrolment, no Samsung/carrier
                          signing claim. The boundary proof lives here.
  3. allowlist         -- only SM-A166B / SM-A166E / SM-A166M handsets and
                          AVD / Roadrunner guests may seat; the unknown
                          refuses by silence.
  4. package-integrity -- package hash form, size, signer seat, manifest
                          validity re-derived, never trusted as printed.
  5. rollout-policy    -- version above current, rollback floor honoured,
                          A/B target slot is the inactive slot, staged
                          cohort bucket inside the rollout percent.
  6. dry-run           -- a manifest/check is minted dry; serving is the
                          separate triple-locked act of serve_offer().
When an early gate refuses, later gates are still seated and chained,
marked REFUSED with the coordinate that closed them -- the board prints
whole -- but no package seat and no offer is minted past a refusal. A
staged-cohort miss or an already-current build is HOLD, not REFUSED: the
device is lawful, the moment is not its moment, and the lift is printed.

DOCTRINE: Deny first, because the founder's own phone must be refused by
name before any other question is asked. Boundary second, because trust
is the question every later gate presumes. Allowlist third, because
silence must mean no. Integrity and rollout after, because only a lawful
device with a lawful package earns a cohort. Dry-run last and always,
because the hand that serves is the operator's hand, named in the call.

--------------------------------------------------------------------------------
BOUNDARY LAW (refusals by construction, not by courtesy)
--------------------------------------------------------------------------------
MECHANISM: BOUNDARY_OPS names the Vault operations refused in every mode,
byte-identical to the flashtool, shim, and mouth-block lists -- one law,
four instruments. OTA_BOUNDARY_OPS names this slice's own boundary:
impersonating Samsung's update channel, spoofing its endpoint,
intercepting its traffic, bypassing signature verification, forcing a
locked device, and pushing to a device neither owned nor consented.
request_boundary_op() raises BoundaryRefusal unconditionally for every op
in either list; there is no flag that lifts them, because a liftable
boundary is a suggestion. Unknown ops raise ValueError: this instrument
improvises nothing.

DOCTRINE: Block the mouth, not the Vault -- and never borrow Samsung's
mouth. The house server speaks in the house name, to the house fleet, or
it does not speak.

--------------------------------------------------------------------------------
DRY-RUN LAW
--------------------------------------------------------------------------------
MECHANISM: build_manifest() and check_update() are pure: they read their
inputs, mint seats and chains, and return verdicts. They write nothing and
open nothing. dry_run_handler() is the local check-in plan: request dict
in, decision dict out, package bytes never carried. serve_offer() refuses
unless ALL of: armed is exactly True, the decision is OFFER on a valid
offerable manifest, and an executor object with a serve(manifest,
decision) method is injected by the operator. Even then this core does
not serve; it delegates and chains the receipt. There is deliberately no
network, shell, or transport code in this module -- the absence is the
guarantee, and the tests assert the absence.

DOCTRINE: Dry-run is not a mode you remember to enable; it is the ground
state. A server that pushes by default is a fuse looking for a thumb.

93 93/93
"""

from __future__ import annotations

# MECHANISM: stdlib only -- hashlib for measurement and cohort bucketing,
# dataclasses for seats and profiles, typing for the record. Nothing here
# can reach a network or a device; that absence is structural, not a
# promise, and tests/test_ota_server.py asserts it from the source.
# DOCTRINE: an update core that needs the network to decide whether a
# device may be offered an update has already confused delivery with
# trust. Decision first, in the chamber; delivery later, by other hands.
import hashlib
from dataclasses import dataclass, field
from typing import Optional, Sequence

__all__ = [
    "REGISTERS",
    "BRANCHES",
    "FRAME_SEATS",
    "CODONS",
    "FRAME_GATES",
    "CROWN_STOP_SEAT",
    "STATIONS",
    "ALLOWLIST",
    "GUEST_KINDS",
    "GUEST_TARGETS",
    "DENYLIST",
    "FOUNDER_MODEL",
    "BOUNDARY_OPS",
    "OTA_BOUNDARY_OPS",
    "GATE_ORDER",
    "SLOT_POLICIES",
    "TRUST_ANCHORS",
    "NOT_SEATED",
    "GateRefusal",
    "BoundaryRefusal",
    "GateResult",
    "Seat",
    "MeasurementLog",
    "DeviceProfile",
    "OtaManifest",
    "UpdateDecision",
    "seat_id",
    "seat_coordinate",
    "seat_station",
    "tabvla",
    "request_boundary_op",
    "build_manifest",
    "validate_manifest",
    "cohort_bucket",
    "check_update",
    "dry_run_handler",
    "serve_offer",
    "main",
]

# ==============================================================================
# I. THE FRAME -- 66 branches x 15 registers = 990 seats, 963 codons + 27 gates
# ==============================================================================
# MECHANISM: constants, not configuration. The frame is the design; a
# config file that could shrink it would be a second, unaudited design.
# DOCTRINE: 990 = 66 x 15, the engine frame entire; 963 + 27 = 990, gates
# added, cube intact (the 510 law). A manifest seats inside the house
# frame and prints its empty seats as empty.

REGISTERS = 15
BRANCHES = 66
FRAME_SEATS = REGISTERS * BRANCHES  # 990, by construction, never typed twice.
CODONS = 963
FRAME_GATES = FRAME_SEATS - CODONS  # 27, by the 510 law: added, not stolen.

# MECHANISM: seat ids are S-001..S-990, register-major: seat n lives in
# register (n-1)//66 + 1, branch (n-1)%66 + 1. The Crown Stop is S-990,
# the final seat of R15, mirroring codon #963 in the engine; it seals
# every manifest and every decision chain, refused ones included.
CROWN_STOP_SEAT = FRAME_SEATS  # 990

# MECHANISM: station by seat residue, the engine's coordination carried
# forward byte for byte: residue 1 -> 311 Alpha, residue 2 -> 611 Center,
# residue 0 -> 911 Omega. S-990 (990 mod 3 == 0) stands on station 911
# Omega, the closing station, as it should.
STATIONS = {
    1: (311, "Alpha"),
    2: (611, "Center"),
    0: (911, "Omega"),
}


def seat_id(n: int) -> str:
    """MECHANISM: canonical seat name, zero-padded to three digits.
    DOCTRINE: a seat that cannot be named cannot be audited."""
    if isinstance(n, bool) or not isinstance(n, int) or not 1 <= n <= FRAME_SEATS:
        raise ValueError(f"seat {n!r} outside frame 1..{FRAME_SEATS}")
    return f"S-{n:03d}"


def seat_coordinate(n: int) -> tuple[int, int]:
    """MECHANISM: (register, branch) of seat n, both 1-based.
    DOCTRINE: coordinates, not verdict blobs -- every claim in this house
    reports where it stands."""
    if isinstance(n, bool) or not isinstance(n, int) or not 1 <= n <= FRAME_SEATS:
        raise ValueError(f"seat {n!r} outside frame 1..{FRAME_SEATS}")
    return ((n - 1) // BRANCHES + 1, (n - 1) % BRANCHES + 1)


def seat_station(n: int) -> tuple[int, str]:
    """MECHANISM: (station number, station name) of seat n, by residue.
    DOCTRINE: the station is read off the seat, never assigned by taste."""
    seat_coordinate(n)  # range law, shared with the coordinate seat.
    return STATIONS[n % 3]


def tabvla(word: str) -> tuple[int, int]:
    """MECHANISM: English ordinal bank A=1..Z=26, computed letter by
    letter, never assumed; returns (ordinal, inscriptional) where the
    inscriptional dress weighs V-for-U at 22 against U at 21, so each
    U turned V adds exactly one (the house arithmetic of 2026-12-14).
    Non-letters refuse: a weighing that silently skips characters is a
    claim wearing a sum's clothing.
    DOCTRINE: correspondence tier only. A shared number across honest
    banks is a bridge to court, never a proof of mechanism; the court's
    Tabvla table (ota/OTA-COURT.md) is computed through this seat."""
    if not isinstance(word, str) or not word or not word.isalpha():
        raise ValueError(f"tabvla weighs letters only, got {word!r}")
    upper = word.upper()
    ordinal = sum(ord(ch) - 64 for ch in upper)
    inscriptional = sum(22 if ch == "U" else ord(ch) - 64 for ch in upper)
    return (ordinal, inscriptional)


# ==============================================================================
# II. THE GATE -- every refusal ships reasoning + proof + lift
# ==============================================================================
# MECHANISM: GateRefusal / GateResult carry the mouth-block core's shape:
# op or name, reasoning, proof, and -- on failure -- the lift: what
# evidence would open the gate, or that nothing does because the boundary
# IS the design.
# DOCTRINE: the operator who is refused deserves the coordinates of the
# refusal and the road back, in the same breath (2026-12-14).


class GateRefusal(Exception):
    """A refusal with its coordinates: what was asked, why it refuses,
    what rule or evidence proves the gate, and what would lift it.
    Never a bare claim."""

    def __init__(self, op: str, reasoning: str, proof: str, lift: str):
        self.op, self.reasoning, self.proof, self.lift = op, reasoning, proof, lift
        super().__init__(
            f"REFUSED {op}: {reasoning} | proof: {proof} | lift: {lift}"
        )

    def as_dict(self) -> dict:
        return {
            "op": self.op,
            "verdict": "REFUSED",
            "reasoning": self.reasoning,
            "proof": self.proof,
            "lift": self.lift,
        }


class BoundaryRefusal(GateRefusal):
    """MECHANISM: raised unconditionally at the Vault boundary and for
    OTA boundary operations. A GateRefusal by kind, so every boundary
    refusal carries reasoning, proof, and lift like any other gate.
    DOCTRINE: a boundary with a lift flag is a suggestion. This one has
    no flag; its lift field says so plainly, every time."""


@dataclass(frozen=True)
class GateResult:
    """One gate verdict, seated. Never a bare boolean.

    MECHANISM: name, passed, reasoning, proof, and -- on failure -- the
    lift condition. On a pass the lift is empty, because an open gate
    needs no road back. HOLD is carried as passed=False with the verdict
    distinguished at the decision seat, so a hold can never be read as
    an offer by a caller that only checks the boolean.
    DOCTRINE: a gate without reasoning and proof prints as a claim, not
    a finding, and does not stand (2026-12-14)."""

    name: str
    passed: bool
    reasoning: str
    proof: str
    lift: str = ""  # empty on pass; the road back, on failure.

    def render(self) -> str:
        mark = "PASS" if self.passed else "REFUSED"
        line = f"[{mark}] {self.name}: {self.reasoning} | proof: {self.proof}"
        if not self.passed and self.lift:
            line += f" | lift: {self.lift}"
        return line

    def as_dict(self) -> dict:
        return {
            "name": self.name,
            "passed": self.passed,
            "reasoning": self.reasoning,
            "proof": self.proof,
            "lift": self.lift,
        }


# ==============================================================================
# III. ALLOWLIST POLICY -- three variants and two guest kinds may seat
# ==============================================================================
# MECHANISM: ALLOWLIST / DENYLIST are byte-identical to the flashtool and
# mouth-block lists, which are byte-identical to the shim bundles'
# seating: SM-A166B / SM-A166E / SM-A166M may seat; the founder's Verizon
# SM-S166V first among the refused, then the carrier-locked SM-A166U /
# U1 / W / P. The deny-list is consulted BEFORE the manifest is read for
# offer, so a refused model cannot be talked in by a plausible package.
# Guests seat by kind, not by model string: an AVD or Roadrunner guest
# exists inside the founder's chamber and trusts the house key by
# construction of the chamber; its target names are seated here so a
# manifest must name them explicitly, never by wildcard.
# DOCTRINE: an allowlist says "these, and no others, ever". A denylist
# alone says "anything we have not thought of yet is welcome" -- the exact
# optimism that spends fuses. Both lists are kept, in every instrument,
# so no operator can shop for the laxer tool.

ALLOWLIST = frozenset({"SM-A166B", "SM-A166E", "SM-A166M"})

FOUNDER_MODEL = "SM-S166V"  # the founder's Verizon unit: refused, protected.

DENYLIST = frozenset(
    {
        "SM-S166V",   # the founder's Verizon unit: locked, fuse unspent, refused.
        "SM-A166U",   # carrier-locked US variant: no official OEM-unlock road.
        "SM-A166U1",  # US unlocked-by-carrier naming, still no unlock road.
        "SM-A166W",   # Canadian carrier variant: no official unlock road.
        "SM-A166P",   # carrier variant: no official unlock road.
    }
)

# MECHANISM: guest kinds and their manifest target names. A guest profile
# must carry kind in GUEST_KINDS and model equal to its seated target
# name; a handset profile must carry kind "handset". Kind and model
# crossing each other (a "guest" claiming SM-A166B, a "handset" claiming
# AVD-GUEST) refuses at the allowlist: dress is not enrolment.
GUEST_KINDS = frozenset({"avd", "roadrunner-guest"})
GUEST_TARGETS = {
    "avd": "AVD-GUEST",
    "roadrunner-guest": "ROADRUNNER-GUEST",
}

# MECHANISM: trust anchors a profile may declare. Only "house" can ever
# be offered a house package. "samsung" and "carrier" name the locked
# verification chains of the signing-boundary proof; "none" names a
# device with no enrolled key at all. All three refuse at gate 2 with
# the same threefold lift.
TRUST_ANCHORS = frozenset({"house", "samsung", "carrier", "none"})

# MECHANISM: slot policies a manifest may declare. "ab" writes the
# inactive slot (the seamless-update seat); "single" is recovery-style
# whole-package install on a house-trusting build; "guest-snapshot"
# seats a guest image/snapshot update inside the chamber. A policy
# outside this set refuses by silence.
SLOT_POLICIES = frozenset({"ab", "single", "guest-snapshot"})

# MECHANISM: boundary operations refused in every mode, byte-identical to
# the flashtool core's BOUNDARY_OPS, the mouth-block core's, and
# policy.json's boundary_ops_refused_by_shim in every seated bundle.
# DOCTRINE: the Vault doors are named so their refusal is a finding with
# coordinates, not a shrug. One law, four instruments.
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

# MECHANISM: this slice's own boundary, refused identically and for the
# reasons the court proves: delivery dress cannot change a verifier's
# keys, and a device neither owned nor consented is not the founder's to
# update at any percent, in any cohort, under any channel name.
OTA_BOUNDARY_OPS = frozenset(
    {
        "impersonate_samsung_fota",
        "spoof_fota_endpoint",
        "mitm_update_channel",
        "bypass_signature_verification",
        "force_locked_device_update",
        "push_to_unconsented_device",
    }
)

_BOUNDARY_PROOF = (
    "device law 2026-11-15/16 (block the mouth, not the Vault); "
    "signing-boundary proof, ota/OTA-COURT.md section III; "
    "BOUNDARY_OPS byte-identical across shim, flashtool, mouth-block, "
    "and this core"
)
_NO_LIFT = (
    "none; the boundary IS the design -- no flag, mode, channel, cohort, "
    "or executor lifts it. The lawful road is ownership + unlocked/custom "
    "trust enrolment + the founder's own keys, on a device that checks in"
)

# MECHANISM: the gate order as data, so tests and the validator read the
# same law the builder obeys. Order is law; see THE GATE ORDER above.
GATE_ORDER = (
    "deny-list",
    "signing-boundary",
    "allowlist",
    "package-integrity",
    "rollout-policy",
    "dry-run",
)

# MECHANISM: honest empty seats, printed rather than papered over. Each
# names what is not seated and what would seat it.
# DOCTRINE: a NOT-SEATED seat is a finding, not a failure; claiming it
# seated without evidence would be the failure.
NOT_SEATED = (
    "NOT-SEATED: a live network serving road -- this core mints manifests "
    "and decisions and holds no network code; lift: an operator-built, "
    "audited transport injected at serve time behind the triple lock, "
    "speaking in the house name to enrolled devices only",
    "NOT-SEATED: cryptographic signature verification in this core -- the "
    "manifest records the house signer key id and the operator-attested "
    "signature digest from the offline signing road; verification is the "
    "device's seat, against its enrolled house key, before install; "
    "lift: a house-trusting build on an enrolled unit, measured there",
    "NOT-SEATED: an enrolled physical fleet -- no SM-A166B/E/M test unit "
    "is attested in this slice, and the shim bundles are chamber "
    "instruments, not flashable handset images; lift: a dedicated test "
    "unit, OEM-unlock toggle present (One UI <= 7 house record), "
    "unlocked and enrolled by the operator's own hand",
    "NOT-SEATED: One UI 8 OEM-unlock removal as Samsung-attested fact -- "
    "REPORTED in the house record (Samsung unpublished; SM-A166B/DS "
    "report on record), printed as reported, never upgraded; lift: "
    "Samsung documentation or a measured unit on each side of the line",
    "NOT-SEATED: hardware attestation of model, lock state, and trust "
    "anchor -- the device profile is operator-attested; lift: a measured "
    "attestation road seated by a founder-ruled strike",
    "NOT-SEATED: mandatory-install client policy ('forced' inside the "
    "fleet) -- the server offers by cohort and floor; compulsion, where "
    "the founder wants it, is a policy seat on his own client build; "
    "lift: the house client policy, built and measured on a guest first",
)


def request_boundary_op(op: str) -> None:
    """MECHANISM: the only door to boundary operations, and it is a wall.
    Every op in BOUNDARY_OPS or OTA_BOUNDARY_OPS raises BoundaryRefusal
    with reasoning, proof, and the no-lift seat; unknown ops raise
    ValueError, because this instrument improvises nothing -- an op it
    does not name is an op it does not perform.
    DOCTRINE: block the mouth, not the Vault, and never borrow Samsung's
    mouth. The refusal is the finding; there is no quieter path."""
    if op in BOUNDARY_OPS or op in OTA_BOUNDARY_OPS:
        raise BoundaryRefusal(
            op=str(op),
            reasoning=(
                "boundary operation refused by construction: the Vault "
                "is never the target, Samsung's update channel is never "
                "impersonated or intercepted, signature verification is "
                "never bypassed, and no device is updated without "
                "ownership and consent"
            ),
            proof=_BOUNDARY_PROOF,
            lift=_NO_LIFT,
        )
    raise ValueError(f"unknown op {op!r}: this instrument improvises nothing")


# ==============================================================================
# IV. THE MEASUREMENT LOG -- hash-chained, append-only, tamper-evident
# ==============================================================================
# MECHANISM: each entry hashes (previous head || index || label || payload)
# with sha256; the head after n entries commits to all n. Genesis head is
# sha256 of the frame constants and this instrument's name, so a log minted
# under a different frame or instrument cannot be spliced into this one.
# verify() re-derives the chain from the stored entries and compares heads.
# DOCTRINE: firmware-fashion measurement -- a manifest does not merely claim
# its gates passed; it chains the evidence so any later edit breaks the head
# hash and shows its coordinate. Marked, never vanished.


@dataclass
class MeasurementLog:
    entries: list[tuple[str, str, str]] = field(default_factory=list)
    # entries: (label, payload, entry_hash)

    @staticmethod
    def _genesis() -> str:
        seed = f"OTA-SERVER-963-990|R{REGISTERS}xB{BRANCHES}|93"
        return hashlib.sha256(seed.encode("utf-8")).hexdigest()

    @property
    def head(self) -> str:
        return self.entries[-1][2] if self.entries else self._genesis()

    def append(self, label: str, payload: str) -> str:
        """MECHANISM: chain one measurement; returns the new head.
        DOCTRINE: every gate, the package hash, the cohort, the Crown Stop
        itself -- if it is not in the chain, it did not happen."""
        prev = self.head
        material = f"{prev}|{len(self.entries)}|{label}|{payload}"
        digest = hashlib.sha256(material.encode("utf-8")).hexdigest()
        self.entries.append((label, payload, digest))
        return digest

    def verify(self) -> bool:
        """MECHANISM: re-derive the whole chain; any edited, reordered, or
        dropped entry breaks a hash and returns False.
        DOCTRINE: the log audits itself, fail-closed."""
        prev = self._genesis()
        for i, (label, payload, digest) in enumerate(self.entries):
            material = f"{prev}|{i}|{label}|{payload}"
            if hashlib.sha256(material.encode("utf-8")).hexdigest() != digest:
                return False
            prev = digest
        return prev == self.head


# ==============================================================================
# V. SEATS -- the manifest and the decision, seated in the 990 frame
# ==============================================================================
# MECHANISM: a Seat is one occupied coordinate: number, kind, label, and the
# reasoning that seats it there. Gate seats occupy S-001..S-006 in gate
# order (R01, gates added to the frame, never displacing payload -- the 510
# law). Payload seats stand from S-067 (R02) at fixed coordinates -- package
# S-067, rollout S-068, slot S-069 -- so two manifests diff seat by seat.
# The Crown Stop S-990 is minted last and carries the sealed measurement
# head and the single verdict. Refused manifests mint gate seats and the
# Crown Stop only: the refusal is sealed, the package seat stays empty and
# named empty.
# DOCTRINE: a seat can be audited and a shell history cannot. Each seat
# states what it claims and what evidence backs it; the operator reads the
# manifest top to bottom -- gates, package, stop -- and it offers only when
# every seat stands.

GATE_SEAT_BASE = 1        # S-001..S-006, one per gate, in GATE_ORDER.
PACKAGE_SEAT = 67         # S-067, first payload seat of R02.
ROLLOUT_SEAT = 68         # S-068, staged-cohort seat.
SLOT_SEAT = 69            # S-069, A/B / single / guest-snapshot seat.


@dataclass(frozen=True)
class Seat:
    n: int
    kind: str       # "gate" | "package" | "rollout" | "slot" | "crown-stop"
    label: str
    reasoning: str

    @property
    def id(self) -> str:
        return seat_id(self.n)

    @property
    def coordinate(self) -> tuple[int, int]:
        return seat_coordinate(self.n)

    @property
    def station(self) -> tuple[int, str]:
        return seat_station(self.n)

    def as_dict(self) -> dict:
        register, branch = self.coordinate
        station_n, station_name = self.station
        return {
            "seat": self.id,
            "register": register,
            "branch": branch,
            "station": f"{station_n} {station_name}",
            "kind": self.kind,
            "label": self.label,
            "reasoning": self.reasoning,
        }


# ==============================================================================
# VI. THE DEVICE PROFILE -- what the operator attests about the checking unit
# ==============================================================================
# MECHANISM: a frozen dataclass; every field required, no defaults that
# could silently attest. owned / consented / bootloader_locked must be
# exactly True/False as seated -- a truthy string is not attestation.
# Model and kind normalize (strip; model upper, kind lower) so dress cannot
# slip a denied model past the lists: "sm-s166v " normalizes to SM-S166V
# and is refused by name.
# DOCTRINE: this core cannot see the handset or the guest. It can only
# refuse to proceed on claims that are absent, malformed, or
# self-contradicting, and chain the claims it was given so the record shows
# whose word the decision stood on. Hardware attestation is NOT-SEATED.


@dataclass(frozen=True)
class DeviceProfile:
    device_id: str
    kind: str                 # "handset" | "avd" | "roadrunner-guest"
    model: str                # SM-A166B/E/M, AVD-GUEST, ROADRUNNER-GUEST, ...
    owned: bool               # the founder owns / controls this unit
    consented: bool           # enrolled to the house update road
    trust_anchor: str         # "house" | "samsung" | "carrier" | "none"
    bootloader_locked: bool   # True on every locked carrier/Samsung unit
    current_build: int        # build number now running
    current_slot: str         # "a" | "b" | "single" | "guest"
    rollback_index: int       # anti-rollback index now seated on the unit

    def __post_init__(self) -> None:
        # MECHANISM: normalize in place via object.__setattr__ (frozen).
        object.__setattr__(self, "device_id", str(self.device_id).strip())
        object.__setattr__(self, "kind", str(self.kind).strip().lower())
        object.__setattr__(self, "model", str(self.model).strip().upper())
        object.__setattr__(
            self, "trust_anchor", str(self.trust_anchor).strip().lower()
        )
        object.__setattr__(
            self, "current_slot", str(self.current_slot).strip().lower()
        )

    @property
    def target_name(self) -> str:
        """MECHANISM: the manifest target this profile answers to -- its
        model, for handset and guest alike (guests carry their seated
        target name as model; gate 3 crosses kind against it)."""
        return self.model

    def as_dict(self) -> dict:
        return {
            "device_id": self.device_id,
            "kind": self.kind,
            "model": self.model,
            "owned": self.owned,
            "consented": self.consented,
            "trust_anchor": self.trust_anchor,
            "bootloader_locked": self.bootloader_locked,
            "current_build": self.current_build,
            "current_slot": self.current_slot,
            "rollback_index": self.rollback_index,
        }


def _is_sha256_hex(value: object) -> bool:
    """MECHANISM: a sha256 digest is exactly 64 lowercase-or-uppercase hex
    characters; anything else is not a package hash, whatever it calls
    itself. Form only -- binding the hash to package bytes is
    validate_manifest's seat when bytes are supplied."""
    if not isinstance(value, str) or len(value) != 64:
        return False
    try:
        int(value, 16)
    except ValueError:
        return False
    return all(ch in "0123456789abcdefABCDEF" for ch in value)


def _closed_gates(
    results: list[GateResult], log: MeasurementLog, closed_by: str
) -> None:
    """MECHANISM: when a gate refuses, every later gate is still seated and
    chained, marked REFUSED with the coordinate that closed it, so the
    board prints whole. No payload seat is minted past a refusal; that law
    is enforced by the callers reading the results, and by the validator
    re-deriving it.
    DOCTRINE: a refusal that hides the rest of the board is a claim about
    the board. Print whole, marked, never vanished."""
    for name in GATE_ORDER[len(results):]:
        gate = GateResult(
            name=name,
            passed=False,
            reasoning=f"not reached: gate {closed_by!r} refused first",
            proof="gate order is law; evidence gathered past a refusal "
            "would dress a dead plan in living clothes",
            lift=f"lift gate {closed_by!r} first; this gate is then "
            "evaluated on its own evidence",
        )
        results.append(gate)
        log.append(f"gate:{name}", gate.render())


def _gate_seats(results: Sequence[GateResult]) -> list[Seat]:
    """MECHANISM: gate seats S-001.. in GATE_ORDER, each carrying its
    verdict as its reasoning, so the seat manifest and the gate board can
    never part company."""
    return [
        Seat(
            n=GATE_SEAT_BASE + i,
            kind="gate",
            label=gate.name,
            reasoning=gate.render(),
        )
        for i, gate in enumerate(results)
    ]


# ==============================================================================
# VII. THE MANIFEST -- builder and validator
# ==============================================================================
# MECHANISM: build_manifest() evaluates the six gates over the manifest
# inputs in fixed order and mints the seat manifest. The manifest is the
# unit of offer: a device is never offered a package, it is offered a
# manifest -- package hash, build, rollback floor, cohort, slot policy, and
# signer seat bound together under one Crown Stop seal. validate_manifest()
# re-derives everything from the manifest's own fields (and from package
# bytes, when supplied) and trusts nothing as printed, including this
# module's own earlier verdict.
# DOCTRINE: firmware-fashion. The manifest is the register file of the
# update road: what may be offered, to whom, in what cohort, above what
# floor, signed under whose key -- seated before any device checks in, so
# no check-in can improvise an offer the register never seated.


@dataclass(frozen=True)
class OtaManifest:
    manifest_id: str
    build: int                      # build number this manifest offers
    rollback_floor: int             # minimum rollback index it will seat
    rollback_index: int             # rollback index the package carries
    package_sha256: str
    package_size: int
    targets: tuple[str, ...]        # models / guest target names, sorted
    channel: str                    # e.g. "house-stable", "house-canary"
    staged_rollout_percent: int     # 0..100 cohort gate
    slot_policy: str                # "ab" | "single" | "guest-snapshot"
    signer_key_id: str              # house key id; never a Samsung claim
    signature_digest: str           # operator-attested, offline road
    gates: tuple[GateResult, ...]
    seats: tuple[Seat, ...]
    log: MeasurementLog
    offerable: bool

    @property
    def crown_stop(self) -> Seat:
        """MECHANISM: the final seat, S-990, always. A manifest without its
        Crown Stop is not a manifest; the validator refuses it whole."""
        return self.seats[-1]

    def as_dict(self) -> dict:
        return {
            "manifest_id": self.manifest_id,
            "build": self.build,
            "rollback_floor": self.rollback_floor,
            "rollback_index": self.rollback_index,
            "package_sha256": self.package_sha256,
            "package_size": self.package_size,
            "targets": list(self.targets),
            "channel": self.channel,
            "staged_rollout_percent": self.staged_rollout_percent,
            "slot_policy": self.slot_policy,
            "signer_key_id": self.signer_key_id,
            "signature_digest": self.signature_digest,
            "offerable": self.offerable,
            "gates": [gate.as_dict() for gate in self.gates],
            "seats": [seat.as_dict() for seat in self.seats],
            "measurement_head": self.log.head,
            "crown_stop": self.crown_stop.id,
        }


def build_manifest(
    *,
    manifest_id: str,
    build: int,
    rollback_floor: int,
    rollback_index: int,
    package_sha256: str,
    package_size: int,
    targets: Sequence[str],
    channel: str,
    staged_rollout_percent: int,
    slot_policy: str,
    signer_key_id: str,
    signature_digest: str,
) -> OtaManifest:
    """MECHANISM: mint a seat manifest through the six gates, in order.

    Gate 1 deny-list: any denied target refuses the whole manifest before
    any other field is read for offer -- a manifest that names SM-S166V is
    refused even if it also names lawful targets, never trimmed quietly.
    Gate 2 signing-boundary: the signer seat must name a house key; a
    signer claiming Samsung/carrier authority, or no signer at all,
    refuses -- this server speaks in the house name or not at all.
    Gate 3 allowlist: every target must be an allowlisted model or a
    seated guest target; unknown targets refuse by silence; an empty
    target list refuses (an offer to nobody is a claim, not a manifest).
    Gate 4 package-integrity: hash form, positive size, signature-digest
    form, channel named. Gate 5 rollout-policy: percent in 0..100, slot
    policy seated, build and rollback seats coherent (the package's
    rollback index at or above its own floor; a manifest may not seat a
    package below the floor it declares). Gate 6 dry-run: minted dry,
    always; serving is serve_offer's triple-locked seat.
    DOCTRINE: the register is seated before the fleet checks in. What the
    register refuses, no check-in can talk in."""
    manifest_id = str(manifest_id).strip()
    channel = str(channel).strip()
    slot_policy = str(slot_policy).strip().lower()
    signer_key_id = str(signer_key_id).strip()
    normalized_targets = tuple(
        sorted({str(t).strip().upper() for t in targets if str(t).strip()})
    )
    log = MeasurementLog()
    results: list[GateResult] = []

    def record(gate: GateResult) -> GateResult:
        results.append(gate)
        log.append(f"gate:{gate.name}", gate.render())
        return gate

    # -- Gate 1: deny-list, before anything else is read for offer. --------
    denied = [t for t in normalized_targets if t in DENYLIST]
    if denied:
        record(GateResult(
            name="deny-list",
            passed=False,
            reasoning=(
                f"manifest targets denied model(s) {denied}; "
                f"{FOUNDER_MODEL} is the founder's locked Verizon unit, "
                "refused by name and first, and the carrier-locked "
                "variants have no house-trust road"
            ),
            proof="allowlist policy byte-identical across shim, flashtool, "
            "mouth-block, and this core; signing-boundary proof, "
            "ota/OTA-COURT.md section III",
            lift="remove the denied target(s) entire -- never trim a "
            "refused manifest into a lawful one silently; the lawful "
            "fleet is SM-A166B/E/M test units and AVD/Roadrunner guests",
        ))
        _closed_gates(results, log, "deny-list")
        return _seal_manifest(
            manifest_id, build, rollback_floor, rollback_index,
            package_sha256, package_size, normalized_targets, channel,
            staged_rollout_percent, slot_policy, signer_key_id,
            signature_digest, results, log,
        )
    record(GateResult(
        name="deny-list",
        passed=True,
        reasoning=f"no denied model among targets {list(normalized_targets)}",
        proof=f"DENYLIST consulted first; {FOUNDER_MODEL} named in it",
    ))

    # -- Gate 2: signing-boundary -- the house name, or silence. -----------
    signer_lower = signer_key_id.lower()
    if not signer_key_id or "samsung" in signer_lower or "carrier" in signer_lower \
            or "verizon" in signer_lower:
        record(GateResult(
            name="signing-boundary",
            passed=False,
            reasoning=(
                f"signer seat {signer_key_id!r} does not name a house key; "
                "this server signs and speaks in the founder's name only, "
                "and a manifest claiming Samsung/carrier signing authority "
                "is impersonation dress, refused by construction"
            ),
            proof="signing-boundary proof, ota/OTA-COURT.md section III: "
            "delivery cannot change a verifier's keys, and borrowing the "
            "verifier-owner's name is the boundary op "
            "impersonate_samsung_fota",
            lift="seat the founder's own house key id, enrolled on the "
            "target devices by ownership + unlocked/custom trust + his "
            "own keys; no other signer lifts this gate",
        ))
        _closed_gates(results, log, "signing-boundary")
        return _seal_manifest(
            manifest_id, build, rollback_floor, rollback_index,
            package_sha256, package_size, normalized_targets, channel,
            staged_rollout_percent, slot_policy, signer_key_id,
            signature_digest, results, log,
        )
    record(GateResult(
        name="signing-boundary",
        passed=True,
        reasoning=(
            f"signer seat names house key {signer_key_id!r}; signature "
            "verification itself is the device's seat against its enrolled "
            "house key, NOT-SEATED in this core and never claimed here"
        ),
        proof="OTA-COURT.md section III; NOT_SEATED signature seat printed "
        "in this module",
    ))

    # -- Gate 3: allowlist -- silence means no. -----------------------------
    lawful_targets = ALLOWLIST | frozenset(GUEST_TARGETS.values())
    unknown = [t for t in normalized_targets if t not in lawful_targets]
    if not normalized_targets or unknown:
        record(GateResult(
            name="allowlist",
            passed=False,
            reasoning=(
                "manifest targets are empty"
                if not normalized_targets else
                f"target(s) {unknown} are in neither the model allowlist "
                f"{sorted(ALLOWLIST)} nor the guest seats "
                f"{sorted(GUEST_TARGETS.values())}"
            ),
            proof="allowlist law: these, and no others, ever; unknown "
            "refuses by silence (SM-A1660 / SM-A166L stand NOT-SEATED in "
            "the shim record and seat nowhere here)",
            lift="name only allowlisted models or seated guest targets; a "
            "new model seats by a founder-ruled strike with its unlock/"
            "trust road attested, never by manifest improvisation",
        ))
        _closed_gates(results, log, "allowlist")
        return _seal_manifest(
            manifest_id, build, rollback_floor, rollback_index,
            package_sha256, package_size, normalized_targets, channel,
            staged_rollout_percent, slot_policy, signer_key_id,
            signature_digest, results, log,
        )
    record(GateResult(
        name="allowlist",
        passed=True,
        reasoning=f"every target seats: {list(normalized_targets)}",
        proof=f"ALLOWLIST {sorted(ALLOWLIST)} + guest seats "
        f"{sorted(GUEST_TARGETS.values())}",
    ))

    # -- Gate 4: package-integrity -- form re-derived, never trusted. -------
    integrity_faults = []
    if not manifest_id:
        integrity_faults.append("manifest_id is empty")
    if not _is_sha256_hex(package_sha256):
        integrity_faults.append("package_sha256 is not a sha256 hex digest")
    if isinstance(package_size, bool) or not isinstance(package_size, int) \
            or package_size <= 0:
        integrity_faults.append("package_size is not a positive integer")
    if not _is_sha256_hex(signature_digest):
        integrity_faults.append(
            "signature_digest is not a sha256 hex digest (the offline "
            "signing road's attested digest is required seat furniture)"
        )
    if not channel:
        integrity_faults.append("channel is unnamed")
    if integrity_faults:
        record(GateResult(
            name="package-integrity",
            passed=False,
            reasoning="; ".join(integrity_faults),
            proof="package seat law: hash, size, signer digest, and channel "
            "are bound in the manifest before any offer; a malformed seat "
            "is refused, never repaired by guess",
            lift="re-mint from measured package bytes: sha256 of the "
            "package, its true size, the offline signature digest, and a "
            "named house channel",
        ))
        _closed_gates(results, log, "package-integrity")
        return _seal_manifest(
            manifest_id, build, rollback_floor, rollback_index,
            package_sha256, package_size, normalized_targets, channel,
            staged_rollout_percent, slot_policy, signer_key_id,
            signature_digest, results, log,
        )
    record(GateResult(
        name="package-integrity",
        passed=True,
        reasoning=(
            f"package sha256 {str(package_sha256).lower()[:16]}... size "
            f"{package_size}, channel {channel!r}, signature digest seated"
        ),
        proof="hash/size/digest form re-derived in gate 4; binding hash to "
        "bytes is validate_manifest's seat when bytes are supplied",
    ))

    # -- Gate 5: rollout-policy -- cohort, slot, floor coherence. -----------
    rollout_faults = []
    if isinstance(staged_rollout_percent, bool) \
            or not isinstance(staged_rollout_percent, int) \
            or not 0 <= staged_rollout_percent <= 100:
        rollout_faults.append("staged_rollout_percent outside 0..100")
    if slot_policy not in SLOT_POLICIES:
        rollout_faults.append(
            f"slot_policy {slot_policy!r} is not seated "
            f"({sorted(SLOT_POLICIES)})"
        )
    if isinstance(build, bool) or not isinstance(build, int) or build <= 0:
        rollout_faults.append("build is not a positive integer")
    if isinstance(rollback_floor, bool) \
            or not isinstance(rollback_floor, int) or rollback_floor < 0:
        rollout_faults.append("rollback_floor is not a non-negative integer")
    if isinstance(rollback_index, bool) \
            or not isinstance(rollback_index, int) or rollback_index < 0:
        rollout_faults.append("rollback_index is not a non-negative integer")
    if not rollout_faults and rollback_index < rollback_floor:
        rollout_faults.append(
            f"package rollback_index {rollback_index} sits below its own "
            f"declared floor {rollback_floor}: a manifest may not seat a "
            "package under the floor it declares"
        )
    if rollout_faults:
        record(GateResult(
            name="rollout-policy",
            passed=False,
            reasoning="; ".join(rollout_faults),
            proof="staged-rollout / A/B-slot / rollback-floor policy seats, "
            "OTA-COURT.md section II; downgrade below the floor is the "
            "refused road, printed with its lift",
            lift="seat a percent in 0..100, a seated slot policy, and a "
            "package whose rollback index stands at or above the floor "
            "the manifest declares",
        ))
        _closed_gates(results, log, "rollout-policy")
        return _seal_manifest(
            manifest_id, build, rollback_floor, rollback_index,
            package_sha256, package_size, normalized_targets, channel,
            staged_rollout_percent, slot_policy, signer_key_id,
            signature_digest, results, log,
        )
    record(GateResult(
        name="rollout-policy",
        passed=True,
        reasoning=(
            f"staged cohort {staged_rollout_percent}%, slot policy "
            f"{slot_policy!r}, build {build}, rollback index "
            f"{rollback_index} at or above floor {rollback_floor}"
        ),
        proof="rollout-policy seats re-derived in gate 5",
    ))

    # -- Gate 6: dry-run -- minted dry, always. ------------------------------
    record(GateResult(
        name="dry-run",
        passed=True,
        reasoning=(
            "manifest minted dry: no device contacted, no package served; "
            "serving a sealed offer is serve_offer's triple-locked seat"
        ),
        proof="dry-run law: this core holds no network or device code; "
        "absence asserted in tests",
    ))
    return _seal_manifest(
        manifest_id, build, rollback_floor, rollback_index,
        package_sha256, package_size, normalized_targets, channel,
        staged_rollout_percent, slot_policy, signer_key_id,
        signature_digest, results, log,
    )


def _seal_manifest(
    manifest_id, build, rollback_floor, rollback_index, package_sha256,
    package_size, targets, channel, staged_rollout_percent, slot_policy,
    signer_key_id, signature_digest, results, log,
) -> OtaManifest:
    """MECHANISM: seat the payload (only past six green gates), chain every
    seat, mint the Crown Stop last carrying the measurement head and the
    single OFFERABLE verdict. A refused manifest seals its refusal in the
    stop seat and mints no package/rollout/slot seat.
    DOCTRINE: the Crown Stop is the stop codon of the manifest. A manifest
    without it fell off the end of the frame; with it, refused and lawful
    manifests alike can be audited whole."""
    offerable = len(results) == len(GATE_ORDER) and all(
        gate.passed for gate in results
    )
    seats: list[Seat] = _gate_seats(results)
    if offerable:
        payload = (
            Seat(
                n=PACKAGE_SEAT, kind="package",
                label=f"package:{manifest_id}",
                reasoning=(
                    f"build {build}, sha256 "
                    f"{str(package_sha256).lower()}, size {package_size}, "
                    f"targets {list(targets)}, channel {channel!r}, "
                    f"signer {signer_key_id!r}"
                ),
            ),
            Seat(
                n=ROLLOUT_SEAT, kind="rollout",
                label=f"rollout:{staged_rollout_percent}%",
                reasoning=(
                    f"staged cohort {staged_rollout_percent}% by "
                    "deterministic device bucket; rollback floor "
                    f"{rollback_floor}, package rollback index "
                    f"{rollback_index}"
                ),
            ),
            Seat(
                n=SLOT_SEAT, kind="slot",
                label=f"slot-policy:{slot_policy}",
                reasoning=(
                    "A/B writes the inactive slot only"
                    if slot_policy == "ab" else
                    f"slot policy {slot_policy!r} as seated in gate 5"
                ),
            ),
        )
        for seat in payload:
            seats.append(seat)
            log.append(f"seat:{seat.id}:{seat.kind}", seat.reasoning)
    head_before_stop = log.head
    crown = Seat(
        n=CROWN_STOP_SEAT, kind="crown-stop",
        label="crown-stop:S-990",
        reasoning=(
            f"OFFERABLE={offerable}; measurement head before stop "
            f"{head_before_stop}; gates "
            f"{[g.name + ('=PASS' if g.passed else '=REFUSED') for g in results]}"
        ),
    )
    seats.append(crown)
    log.append("seat:S-990:crown-stop", crown.reasoning)
    return OtaManifest(
        manifest_id=manifest_id,
        build=build,
        rollback_floor=rollback_floor,
        rollback_index=rollback_index,
        package_sha256=str(package_sha256).lower()
        if isinstance(package_sha256, str) else package_sha256,
        package_size=package_size,
        targets=tuple(targets),
        channel=channel,
        staged_rollout_percent=staged_rollout_percent,
        slot_policy=slot_policy,
        signer_key_id=signer_key_id,
        signature_digest=str(signature_digest).lower()
        if isinstance(signature_digest, str) else signature_digest,
        gates=tuple(results),
        seats=tuple(seats),
        log=log,
        offerable=offerable,
    )


def validate_manifest(
    manifest: OtaManifest, package_bytes: Optional[bytes] = None
) -> tuple[GateResult, ...]:
    """MECHANISM: independent re-derivation. The validator trusts nothing
    as printed -- not the offerable flag, not the gate board, not the seat
    list, not the chain head. It re-checks: gate board shape and order,
    deny/allowlist seating of targets, signer seat, hash/size/digest form,
    rollout/slot/floor coherence, payload seats present exactly when
    offerable, Crown Stop last at S-990, measurement chain intact, and --
    when package bytes are supplied -- sha256 and size bound to the bytes.
    DOCTRINE: a manifest is evidence, not authority. The bundle law of the
    flashtool, carried to the update road: every hash re-derived, every
    seat re-counted, tamper breaks the chain and shows its coordinate."""
    results: list[GateResult] = []

    def record(name: str, faults: list[str], ok_reasoning: str, proof: str,
               lift: str) -> None:
        results.append(GateResult(
            name=name,
            passed=not faults,
            reasoning="; ".join(faults) if faults else ok_reasoning,
            proof=proof,
            lift=lift if faults else "",
        ))

    board_faults = []
    if [g.name for g in manifest.gates] != list(GATE_ORDER):
        board_faults.append("gate board is not the six gates in GATE_ORDER")
    derived_offerable = len(manifest.gates) == len(GATE_ORDER) and all(
        g.passed for g in manifest.gates
    )
    if manifest.offerable != derived_offerable:
        board_faults.append(
            f"offerable={manifest.offerable} parts from the gate board "
            f"({derived_offerable})"
        )
    record(
        "validate:gate-board", board_faults,
        "gate board seated in order; offerable agrees with the board",
        "GATE_ORDER re-read; offerable re-derived, never trusted",
        "re-mint through build_manifest; a hand-edited board seats nothing",
    )

    target_faults = []
    denied = [t for t in manifest.targets if t in DENYLIST]
    if denied:
        target_faults.append(f"denied target(s) seated: {denied}")
    lawful = ALLOWLIST | frozenset(GUEST_TARGETS.values())
    unknown = [t for t in manifest.targets if t not in lawful]
    if unknown:
        target_faults.append(f"unallowlisted target(s) seated: {unknown}")
    if manifest.offerable and not manifest.targets:
        target_faults.append("offerable manifest with no targets")
    signer_lower = str(manifest.signer_key_id).lower()
    if manifest.offerable and (
        not str(manifest.signer_key_id).strip()
        or "samsung" in signer_lower or "carrier" in signer_lower
        or "verizon" in signer_lower
    ):
        target_faults.append("offerable manifest without a house signer seat")
    record(
        "validate:targets-and-signer", target_faults,
        "targets lawful; signer seat names a house key",
        "DENYLIST/ALLOWLIST/guest seats re-read against the manifest",
        "re-mint with lawful targets and the founder's house key id",
    )

    package_faults = []
    if manifest.offerable:
        if not _is_sha256_hex(manifest.package_sha256):
            package_faults.append("package_sha256 malformed")
        if not _is_sha256_hex(manifest.signature_digest):
            package_faults.append("signature_digest malformed")
        if not isinstance(manifest.package_size, int) \
                or isinstance(manifest.package_size, bool) \
                or manifest.package_size <= 0:
            package_faults.append("package_size not positive")
        if not 0 <= manifest.staged_rollout_percent <= 100:
            package_faults.append("staged_rollout_percent outside 0..100")
        if manifest.slot_policy not in SLOT_POLICIES:
            package_faults.append("slot_policy not seated")
        if manifest.rollback_index < manifest.rollback_floor:
            package_faults.append("rollback index below declared floor")
    if package_bytes is not None:
        digest = hashlib.sha256(package_bytes).hexdigest()
        if digest != str(manifest.package_sha256).lower():
            package_faults.append(
                "package bytes hash parts from the manifest hash"
            )
        if len(package_bytes) != manifest.package_size:
            package_faults.append(
                "package bytes size parts from the manifest size"
            )
    record(
        "validate:package", package_faults,
        "package seats coherent"
        + ("; hash and size bound to supplied bytes"
           if package_bytes is not None else ""),
        "form re-derived; bytes re-hashed when supplied",
        "re-mint from the measured package; never edit a hash into agreement",
    )

    seat_faults = []
    seat_numbers = [seat.n for seat in manifest.seats]
    if not manifest.seats or manifest.seats[-1].n != CROWN_STOP_SEAT \
            or manifest.seats[-1].kind != "crown-stop":
        seat_faults.append("Crown Stop S-990 is not the final seat")
    if seat_numbers != sorted(seat_numbers) \
            or len(set(seat_numbers)) != len(seat_numbers):
        seat_faults.append("seats duplicated or out of frame order")
    payload_kinds = [s.kind for s in manifest.seats
                     if s.kind in ("package", "rollout", "slot")]
    if manifest.offerable and payload_kinds != ["package", "rollout", "slot"]:
        seat_faults.append("offerable manifest missing payload seats")
    if not manifest.offerable and payload_kinds:
        seat_faults.append(
            f"refused manifest minted payload seat(s) {payload_kinds}"
        )
    gate_seat_numbers = [s.n for s in manifest.seats if s.kind == "gate"]
    if gate_seat_numbers != list(range(GATE_SEAT_BASE,
                                       GATE_SEAT_BASE + len(GATE_ORDER))):
        seat_faults.append("gate seats are not S-001..S-006 in order")
    if not manifest.log.verify():
        seat_faults.append("measurement chain does not verify")
    record(
        "validate:seats-and-chain", seat_faults,
        "seats seated in frame order; Crown Stop last; chain verifies",
        "seat census and hash chain re-derived from stored entries",
        "re-mint whole; a broken chain is marked, never spliced",
    )
    return tuple(results)


# ==============================================================================
# VIII. THE UPDATE CHECK -- offer, hold, or refuse, with coordinates
# ==============================================================================
# MECHANISM: check_update() crosses one device profile against one manifest
# through the same six gates. OFFER means: lawful device, house trust,
# valid offerable manifest naming this target, build above current,
# rollback seats honoured, target slot lawful, cohort bucket inside the
# staged percent. HOLD means lawful but not now: already current, or
# outside the staged cohort -- the lift is time/cohort, printed. REFUSED
# means a boundary or eligibility gate closed; the lift is the road back,
# printed. The decision carries its own hash-chained measurement and Crown
# Stop seat reference, so an offer can be audited after the fact.
# DOCTRINE: "forced" lives here only as policy inside the consenting fleet:
# a mandatory-install client on the founder's own build may treat OFFER as
# compulsory. This core never compels; it decides, chains, and prints. The
# compulsion seat is NOT-SEATED and named so (see NOT_SEATED).


def cohort_bucket(device_id: str, manifest_id: str) -> int:
    """MECHANISM: deterministic staged-rollout bucket in 0..99:
    sha256(device_id || manifest_id) read as an integer, mod 100. The same
    device meets the same manifest in the same bucket on every check, so a
    staged rollout is a seat assignment, not a dice roll; widening the
    percent admits buckets in order and never evicts a seated device.
    DOCTRINE: a cohort that reshuffles on every check-in is a claim of
    staging, not staging. Determinism is the proof."""
    material = f"{device_id}|{manifest_id}".encode("utf-8")
    return int(hashlib.sha256(material).hexdigest(), 16) % 100


@dataclass(frozen=True)
class UpdateDecision:
    verdict: str                    # "OFFER" | "HOLD" | "REFUSED"
    device_id: str
    model: str
    manifest_id: str
    target_slot: str                # "" unless OFFER
    bucket: Optional[int]           # cohort bucket, when reached
    gates: tuple[GateResult, ...]
    reasoning: str
    proof: str
    lift: str                       # "" on OFFER; road back otherwise
    log: MeasurementLog

    @property
    def offer(self) -> bool:
        return self.verdict == "OFFER"

    def as_dict(self) -> dict:
        return {
            "verdict": self.verdict,
            "device_id": self.device_id,
            "model": self.model,
            "manifest_id": self.manifest_id,
            "target_slot": self.target_slot,
            "cohort_bucket": self.bucket,
            "reasoning": self.reasoning,
            "proof": self.proof,
            "lift": self.lift,
            "gates": [gate.as_dict() for gate in self.gates],
            "measurement_head": self.log.head,
            "crown_stop": seat_id(CROWN_STOP_SEAT),
            "dry_run": True,
        }


def _decision(
    verdict, profile, manifest, target_slot, bucket, results, log,
    reasoning, proof, lift,
) -> UpdateDecision:
    """MECHANISM: seal a decision: chain the verdict and the Crown Stop
    reference last, so the decision's head commits to its gates and its
    verdict together. Refused and held decisions seal identically --
    marked, never vanished."""
    log.append(
        f"decision:{verdict}",
        f"device={profile.device_id} model={profile.model} "
        f"manifest={manifest.manifest_id} target_slot={target_slot!r} "
        f"bucket={bucket} reasoning={reasoning}",
    )
    log.append(
        "seat:S-990:crown-stop",
        f"verdict={verdict}; measurement head before stop {log.head}",
    )
    return UpdateDecision(
        verdict=verdict,
        device_id=profile.device_id,
        model=profile.model,
        manifest_id=manifest.manifest_id,
        target_slot=target_slot,
        bucket=bucket,
        gates=tuple(results),
        reasoning=reasoning,
        proof=proof,
        lift=lift,
        log=log,
    )


def check_update(profile: DeviceProfile, manifest: OtaManifest) -> UpdateDecision:
    """MECHANISM: the six gates, crossed for one checking device.

    1 deny-list: a denied model refuses before the manifest is read --
      SM-S166V first, by name, whatever the manifest claims.
    2 signing-boundary: ownership and consent exactly True; trust anchor
      exactly "house"; a locked bootloader claiming house trust is a
      self-contradicting profile and refuses (locked means the verifier
      checks Samsung/carrier keys; house trust enrolment is the unlocked/
      custom/guest seat). Guests seat trust by chamber construction and
      must declare it the same way: anchor "house", locked False.
    3 allowlist: handset model in ALLOWLIST, or guest kind with its seated
      target name; kind/model crossing refuses; unknown refuses by silence.
    4 package-integrity: the manifest must validate whole and be
      offerable, and must name this device's target.
    5 rollout-policy: build above current (equal is HOLD already-current;
      below is REFUSED downgrade), package rollback index at or above the
      device's seated index and the manifest floor, slot lawful for the
      policy, cohort bucket inside the staged percent (outside is HOLD).
    6 dry-run: the decision is a plan; serving is serve_offer's seat.
    DOCTRINE: the server offers; the device verifies; the founder's policy
    on his own client may compel. No other compulsion exists in this road,
    and none is claimed."""
    log = MeasurementLog()
    results: list[GateResult] = []

    def record(gate: GateResult) -> GateResult:
        results.append(gate)
        log.append(f"gate:{gate.name}", gate.render())
        return gate

    def refuse(gate: GateResult, bucket: Optional[int] = None) -> UpdateDecision:
        record(gate)
        _closed_gates(results, log, gate.name)
        return _decision(
            "REFUSED", profile, manifest, "", bucket, results, log,
            reasoning=gate.reasoning, proof=gate.proof, lift=gate.lift,
        )

    # -- Gate 1: deny-list, before the manifest is read for offer. ----------
    if profile.model in DENYLIST:
        return refuse(GateResult(
            name="deny-list",
            passed=False,
            reasoning=(
                f"{profile.model} is deny-listed"
                + (" -- the founder's locked Verizon unit, refused by name "
                   "and first; no house server can force, offer, or seat "
                   "an update on it, and none is attempted"
                   if profile.model == FOUNDER_MODEL else
                   " -- a carrier-locked variant with no house-trust road")
            ),
            proof="allowlist policy byte-identical across shim, flashtool, "
            "mouth-block, and this core; signing-boundary proof, "
            "ota/OTA-COURT.md section III",
            lift="none for this unit; the lawful fleet is a dedicated "
            "SM-A166B/E/M test unit (unlocked, house key enrolled) or an "
            "AVD/Roadrunner guest. This handset keeps its Samsung/carrier "
            "update road and its unspent Knox fuse",
        ))
    record(GateResult(
        name="deny-list",
        passed=True,
        reasoning=f"{profile.model} is not deny-listed",
        proof=f"DENYLIST consulted first; {FOUNDER_MODEL} named in it",
    ))

    # -- Gate 2: signing-boundary -- ownership, consent, house trust. -------
    boundary_faults = []
    if profile.owned is not True:
        boundary_faults.append("device is not attested founder-owned/controlled")
    if profile.consented is not True:
        boundary_faults.append("device is not attested enrolled/consented")
    if profile.trust_anchor not in TRUST_ANCHORS:
        boundary_faults.append(
            f"trust anchor {profile.trust_anchor!r} is not a seated anchor"
        )
    elif profile.trust_anchor != "house":
        boundary_faults.append(
            f"trust anchor is {profile.trust_anchor!r}, not 'house': the "
            "device verifies Samsung/carrier signatures, and a house "
            "package fails that verification however it is delivered"
        )
    if profile.bootloader_locked is not False:
        boundary_faults.append(
            "bootloader is locked (or lock state unattested): house trust "
            "enrolment is the unlocked/custom/guest seat, and a locked "
            "verifier checks keys the house does not hold"
        )
    if boundary_faults:
        return refuse(GateResult(
            name="signing-boundary",
            passed=False,
            reasoning="; ".join(boundary_faults),
            proof="signing-boundary proof, ota/OTA-COURT.md section III: a "
            "server controls delivery, never trust; impersonation and "
            "interception are boundary ops refused by construction",
            lift="ownership + unlocked/custom trust enrolment + the "
            "founder's own keys, on a device that checks in -- all three, "
            "attested on the bench. No channel, cohort, or server name "
            "lifts this gate",
        ))
    record(GateResult(
        name="signing-boundary",
        passed=True,
        reasoning=(
            "founder-owned, consented, house trust anchor, unlocked/guest "
            "trust enrolment attested"
        ),
        proof="OTA-COURT.md section III; profile claims chained in this "
        "decision's measurement log",
    ))

    # -- Gate 3: allowlist -- kind and model crossed, silence means no. -----
    allow_faults = []
    if profile.kind == "handset":
        if profile.model not in ALLOWLIST:
            allow_faults.append(
                f"handset model {profile.model} is not in the allowlist "
                f"{sorted(ALLOWLIST)}"
            )
    elif profile.kind in GUEST_KINDS:
        if profile.model != GUEST_TARGETS[profile.kind]:
            allow_faults.append(
                f"guest kind {profile.kind!r} must carry its seated target "
                f"name {GUEST_TARGETS[profile.kind]!r}, not "
                f"{profile.model!r}: dress is not enrolment"
            )
    else:
        allow_faults.append(
            f"device kind {profile.kind!r} is not seated (handset, "
            f"{sorted(GUEST_KINDS)})"
        )
    if allow_faults:
        return refuse(GateResult(
            name="allowlist",
            passed=False,
            reasoning="; ".join(allow_faults),
            proof="allowlist law: these, and no others, ever; SM-A1660 / "
            "SM-A166L stand NOT-SEATED in the shim record",
            lift="a dedicated SM-A166B/E/M test unit or a seated guest; a "
            "new model seats by founder-ruled strike with its trust road "
            "attested, never by check-in improvisation",
        ))
    record(GateResult(
        name="allowlist",
        passed=True,
        reasoning=f"{profile.kind} {profile.model} seats in the allowlist",
        proof=f"ALLOWLIST {sorted(ALLOWLIST)} + guest seats "
        f"{sorted(GUEST_TARGETS.values())}",
    ))

    # -- Gate 4: package-integrity -- manifest valid, offerable, naming us. -
    validation = validate_manifest(manifest)
    integrity_faults = [
        f"{gate.name}: {gate.reasoning}"
        for gate in validation if not gate.passed
    ]
    if not manifest.offerable:
        integrity_faults.append(
            "manifest is not offerable; its refusal is sealed in its "
            "Crown Stop and no check-in talks past it"
        )
    if profile.target_name not in manifest.targets:
        integrity_faults.append(
            f"manifest targets {list(manifest.targets)} do not name "
            f"{profile.target_name}"
        )
    if integrity_faults:
        return refuse(GateResult(
            name="package-integrity",
            passed=False,
            reasoning="; ".join(integrity_faults),
            proof="validate_manifest re-derivation; a manifest is evidence, "
            "not authority, and is re-counted at every check-in",
            lift="seat a valid offerable manifest naming this target, "
            "minted through build_manifest from measured package bytes",
        ))
    record(GateResult(
        name="package-integrity",
        passed=True,
        reasoning=(
            f"manifest {manifest.manifest_id!r} validates whole, is "
            f"offerable, and names {profile.target_name}"
        ),
        proof="validate_manifest: gate board, targets/signer, package, "
        "seats-and-chain all re-derived green",
    ))

    # -- Gate 5: rollout-policy -- version, floor, slot, cohort. ------------
    bucket = cohort_bucket(profile.device_id, manifest.manifest_id)
    if manifest.build < profile.current_build:
        return refuse(GateResult(
            name="rollout-policy",
            passed=False,
            reasoning=(
                f"downgrade refused: manifest build {manifest.build} is "
                f"below current build {profile.current_build}"
            ),
            proof="rollback-floor policy, OTA-COURT.md section II: the "
            "update road seats forward builds; yesterday's vulnerability "
            "is not re-seated by downgrade",
            lift="seat a manifest at or above the current build; a "
            "deliberate regression on a test unit is a bench act under "
            "its own audit, never a server offer",
        ), bucket=bucket)
    if manifest.rollback_index < profile.rollback_index \
            or manifest.rollback_index < manifest.rollback_floor:
        return refuse(GateResult(
            name="rollout-policy",
            passed=False,
            reasoning=(
                f"rollback regression refused: package rollback index "
                f"{manifest.rollback_index} is below the device's seated "
                f"index {profile.rollback_index} or the manifest floor "
                f"{manifest.rollback_floor}"
            ),
            proof="anti-rollback seat: the floor binds server and device "
            "alike; a package under the floor is refused whole",
            lift="seat a package whose rollback index stands at or above "
            "both the device index and the declared floor",
        ), bucket=bucket)
    # Slot law, by policy. A/B writes the inactive slot only; the running
    # slot is never the slot being written.
    if manifest.slot_policy == "ab":
        if profile.current_slot not in ("a", "b"):
            return refuse(GateResult(
                name="rollout-policy",
                passed=False,
                reasoning=(
                    f"A/B manifest but device slot seat is "
                    f"{profile.current_slot!r}, not 'a' or 'b'"
                ),
                proof="A/B slot metadata seat, OTA-COURT.md section II",
                lift="attest the running slot on the bench, or seat a "
                "single/guest-snapshot manifest for this unit",
            ), bucket=bucket)
        target_slot = "b" if profile.current_slot == "a" else "a"
    elif manifest.slot_policy == "single":
        target_slot = "single"
    else:  # guest-snapshot, the only remaining seated policy.
        if profile.kind not in GUEST_KINDS:
            return refuse(GateResult(
                name="rollout-policy",
                passed=False,
                reasoning=(
                    "guest-snapshot manifest offered to a handset profile; "
                    "snapshot seats exist inside the chamber only"
                ),
                proof="slot-policy seats, gate 5 of build_manifest",
                lift="seat an ab/single manifest for handsets; keep "
                "guest-snapshot manifests inside the guest fleet",
            ), bucket=bucket)
        target_slot = "guest"
    if manifest.build == profile.current_build:
        gate = GateResult(
            name="rollout-policy",
            passed=False,
            reasoning=(
                f"already current: device build {profile.current_build} "
                f"equals manifest build {manifest.build}; no offer minted"
            ),
            proof="version seat, gate 5: equal builds hold, lower builds "
            "refuse, higher builds offer by cohort",
            lift="seat a higher build in the register; this device needs "
            "nothing from this manifest",
        )
        record(gate)
        _closed_gates(results, log, "rollout-policy")
        return _decision(
            "HOLD", profile, manifest, "", bucket, results, log,
            reasoning=gate.reasoning, proof=gate.proof, lift=gate.lift,
        )
    if bucket >= manifest.staged_rollout_percent:
        gate = GateResult(
            name="rollout-policy",
            passed=False,
            reasoning=(
                f"staged cohort hold: device bucket {bucket} stands "
                f"outside the {manifest.staged_rollout_percent}% cohort "
                f"for manifest {manifest.manifest_id!r}"
            ),
            proof="deterministic cohort bucket sha256(device|manifest) "
            "mod 100; widening the percent admits buckets in order and "
            "never evicts a seated device",
            lift="widen staged_rollout_percent in a re-seated manifest, "
            "or wait for the rollout to reach this bucket; the device is "
            "lawful, the moment is not its moment",
        )
        record(gate)
        _closed_gates(results, log, "rollout-policy")
        return _decision(
            "HOLD", profile, manifest, "", bucket, results, log,
            reasoning=gate.reasoning, proof=gate.proof, lift=gate.lift,
        )
    record(GateResult(
        name="rollout-policy",
        passed=True,
        reasoning=(
            f"build {profile.current_build} -> {manifest.build}, rollback "
            f"index {manifest.rollback_index} honours floor "
            f"{manifest.rollback_floor} and device index "
            f"{profile.rollback_index}, target slot {target_slot!r}, "
            f"bucket {bucket} inside {manifest.staged_rollout_percent}% "
            "cohort"
        ),
        proof="version/floor/slot/cohort seats re-derived in gate 5",
    ))

    # -- Gate 6: dry-run -- the decision is a plan. --------------------------
    record(GateResult(
        name="dry-run",
        passed=True,
        reasoning=(
            "offer minted dry: no package served by this core; serving is "
            "serve_offer's triple-locked seat, and install-time signature "
            "verification remains the device's seat against its enrolled "
            "house key"
        ),
        proof="dry-run law; NOT-SEATED signature/serving seats printed in "
        "this module",
    ))
    return _decision(
        "OFFER", profile, manifest, target_slot, bucket, results, log,
        reasoning=(
            f"offer build {manifest.build} to {profile.kind} "
            f"{profile.model} ({profile.device_id}) on slot "
            f"{target_slot!r}, cohort bucket {bucket} of "
            f"{manifest.staged_rollout_percent}%, package sha256 "
            f"{manifest.package_sha256[:16]}..."
        ),
        proof="six gates green in order; manifest validates whole; "
        "decision chained to its Crown Stop seat",
        lift="",
    )


# ==============================================================================
# IX. THE DRY-RUN HANDLER AND THE TRIPLE LOCK
# ==============================================================================
# MECHANISM: dry_run_handler() is the local check-in plan: a request dict
# and the seated register (manifests by id) in, a decision dict out. It
# carries metadata only -- never package bytes, never a serving address --
# because this core holds no network code and mints no endpoint. Unknown
# manifest ids and malformed requests refuse with coordinates, fail-closed.
# serve_offer() is the only serving door and it is a triple lock: armed
# exactly True, an OFFER decision on a valid offerable manifest, and an
# operator-injected executor with serve(manifest, decision). The core
# delegates and chains the receipt; it does not serve.
# DOCTRINE: the hand that serves is the operator's hand, named in the call.
# A server core that can push by itself is a mouth with no Vault behind it.


def dry_run_handler(
    request: dict, register: dict[str, OtaManifest]
) -> dict:
    """MECHANISM: one local check-in, planned dry. Request keys mirror
    DeviceProfile plus manifest_id. Every malformed seat refuses whole
    with reasoning/proof/lift; nothing is defaulted into attestation.
    DOCTRINE: the handler is a plan of the check-in, printed whole, so the
    operator reads exactly what a live road would decide before any live
    road exists."""
    if not isinstance(request, dict) or not isinstance(register, dict):
        raise GateRefusal(
            op="dry_run_handler",
            reasoning="request and register must be dicts; nothing is "
            "improvised from a malformed check-in",
            proof="fail-closed handler law, gate order section",
            lift="supply a request dict mirroring DeviceProfile plus "
            "manifest_id, and the seated manifest register",
        )
    manifest_id = str(request.get("manifest_id", "")).strip()
    manifest = register.get(manifest_id)
    if manifest is None:
        raise GateRefusal(
            op="dry_run_handler",
            reasoning=f"manifest {manifest_id!r} is not in the seated "
            "register; an unseated manifest offers nothing",
            proof="register law: what the register never seated, no "
            "check-in can improvise",
            lift="seat the manifest through build_manifest and register "
            "it under its manifest_id first",
        )
    required = (
        "device_id", "kind", "model", "owned", "consented", "trust_anchor",
        "bootloader_locked", "current_build", "current_slot",
        "rollback_index",
    )
    missing = [key for key in required if key not in request]
    if missing:
        raise GateRefusal(
            op="dry_run_handler",
            reasoning=f"check-in is missing attestation seat(s) {missing}; "
            "absence is not attestation",
            proof="DeviceProfile law: every field required, no defaults "
            "that could silently attest",
            lift="supply every profile seat from the bench record",
        )
    profile = DeviceProfile(
        device_id=request["device_id"],
        kind=request["kind"],
        model=request["model"],
        owned=request["owned"],
        consented=request["consented"],
        trust_anchor=request["trust_anchor"],
        bootloader_locked=request["bootloader_locked"],
        current_build=request["current_build"],
        current_slot=request["current_slot"],
        rollback_index=request["rollback_index"],
    )
    decision = check_update(profile, manifest)
    plan = decision.as_dict()
    plan["would_serve"] = (
        {
            "manifest_id": manifest.manifest_id,
            "build": manifest.build,
            "package_sha256": manifest.package_sha256,
            "package_size": manifest.package_size,
            "target_slot": decision.target_slot,
            "channel": manifest.channel,
        }
        if decision.offer else None
    )
    plan["served"] = False  # dry-run, always; serve_offer is the only door.
    return plan


def serve_offer(
    manifest: OtaManifest,
    decision: UpdateDecision,
    *,
    armed: bool = False,
    executor: object = None,
) -> dict:
    """MECHANISM: the triple lock. Refuses unless ALL of: armed is exactly
    True; the decision is OFFER, names this manifest, and the manifest
    re-validates whole and offerable at serve time (not merely at mint
    time); and an executor with a serve(manifest, decision) method is
    injected by the operator. On success the core delegates, chains the
    receipt into the decision log, and returns it. The core itself holds
    no serving code: the executor is the operator's audited transport,
    speaking in the house name to enrolled devices only.
    DOCTRINE: built is not wired, and wired is not armed. Each lock is a
    separate seat, named in the call, so no single accident serves a
    package to the fleet."""
    faults = []
    if armed is not True:
        faults.append("not armed: armed must be exactly True")
    if decision.verdict != "OFFER":
        faults.append(f"decision verdict is {decision.verdict}, not OFFER")
    if decision.manifest_id != manifest.manifest_id:
        faults.append("decision names a different manifest")
    if not manifest.offerable or any(
        not gate.passed for gate in validate_manifest(manifest)
    ):
        faults.append("manifest does not re-validate whole and offerable")
    serve = getattr(executor, "serve", None)
    if not callable(serve):
        faults.append(
            "no injected executor with serve(manifest, decision); this "
            "core holds no serving code of its own"
        )
    if faults:
        raise GateRefusal(
            op="serve_offer",
            reasoning="; ".join(faults),
            proof="triple-lock law: armed + sealed OFFER on a re-validated "
            "manifest + operator-injected executor, each seat separate",
            lift="arm explicitly, seat a fresh OFFER decision, and inject "
            "the operator's audited transport; a HOLD or REFUSED decision "
            "never serves",
        )
    receipt = serve(manifest, decision)
    decision.log.append(
        "serve:receipt",
        f"executor={type(executor).__name__} manifest={manifest.manifest_id} "
        f"device={decision.device_id} receipt={receipt!r}",
    )
    return {
        "served": True,
        "manifest_id": manifest.manifest_id,
        "device_id": decision.device_id,
        "target_slot": decision.target_slot,
        "receipt": receipt,
        "measurement_head": decision.log.head,
    }


# ==============================================================================
# X. THE DEMO BOARD -- main() prints the court in miniature, dry
# ==============================================================================
# MECHANISM: main() mints one lawful guest/test manifest from measured demo
# bytes and checks four profiles against it: an allowlisted test unit, an
# AVD guest, the founder's SM-S166V (refused by name, first), and a locked
# Samsung-trust profile (refused at the signing boundary). It also prints
# the NOT-SEATED seats. Nothing is served, nothing is touched.
# DOCTRINE: show the board whole -- offers and refusals in one view, counts
# first -- so the boundary is read where it binds, not where it flatters.


def main(argv: Optional[Sequence[str]] = None) -> int:
    demo_package = b"house-ota-demo-package-bytes-93"
    manifest = build_manifest(
        manifest_id="house-ota-demo-2026-12-22",
        build=20261222,
        rollback_floor=7,
        rollback_index=7,
        package_sha256=hashlib.sha256(demo_package).hexdigest(),
        package_size=len(demo_package),
        targets=["SM-A166B", "AVD-GUEST", "ROADRUNNER-GUEST"],
        channel="house-canary",
        staged_rollout_percent=100,
        slot_policy="ab",
        signer_key_id="house-ota-key-01",
        signature_digest=hashlib.sha256(
            b"offline-signature-digest-seat").hexdigest(),
    )
    print("93 -- THE HOUSE OTA SERVER, DRY-RUN BOARD (Slice D)")
    print(
        f"manifest {manifest.manifest_id}: offerable={manifest.offerable} "
        f"seats={[seat.id for seat in manifest.seats]} "
        f"head={manifest.log.head[:16]}..."
    )
    for gate in manifest.gates:
        print("  " + gate.render())
    validation = validate_manifest(manifest, demo_package)
    print(
        "validate_manifest: "
        + ", ".join(
            f"{gate.name}={'PASS' if gate.passed else 'REFUSED'}"
            for gate in validation
        )
    )
    profiles = (
        DeviceProfile(
            device_id="test-unit-b-01", kind="handset", model="SM-A166B",
            owned=True, consented=True, trust_anchor="house",
            bootloader_locked=False, current_build=20261201,
            current_slot="a", rollback_index=7,
        ),
        DeviceProfile(
            device_id="avd-guest-01", kind="avd", model="AVD-GUEST",
            owned=True, consented=True, trust_anchor="house",
            bootloader_locked=False, current_build=20261201,
            current_slot="b", rollback_index=7,
        ),
        DeviceProfile(
            device_id="founder-handset", kind="handset", model=FOUNDER_MODEL,
            owned=True, consented=True, trust_anchor="samsung",
            bootloader_locked=True, current_build=20261201,
            current_slot="a", rollback_index=7,
        ),
        DeviceProfile(
            device_id="locked-stranger", kind="handset", model="SM-A166B",
            owned=False, consented=False, trust_anchor="samsung",
            bootloader_locked=True, current_build=20261201,
            current_slot="a", rollback_index=7,
        ),
    )
    for profile in profiles:
        decision = check_update(profile, manifest)
        print(
            f"[{decision.verdict}] {profile.device_id} {profile.model}: "
            f"{decision.reasoning}"
        )
        if decision.lift:
            print(f"    lift: {decision.lift}")
    for seat in NOT_SEATED:
        print(seat)
    print("93 93/93")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
