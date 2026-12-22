#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
#  POLICY.PY — THE FIRMWARE CORE OF THE 963×990 DRIVERS (SLICE D)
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
#
#  MECHANISM — WHY THIS FILE IS REWRITTEN, NOT WRAPPED:
#  Founder addition 2026-12-22: "drivers rewritten to new structure
#  in same fashion as firmware if needed... where existing house
#  drivers don't fit the 963×990 structure, rewrite them to the new
#  structure firmware-fashion (seated registers, fail-closed,
#  hash-chained policy like A16 shim, allowlist) rather than
#  wrapping legacy shape. Mark rewritten vs reused honestly."
#  The A16 shim core (pontifex/research/a16-shim-2026-12-22/core/
#  shim_core.py) is the pattern of record: (1) a POLICY TABLE naming
#  every op and its verdict before any op runs, silence = closed;
#  (2) a hash-chained MEASUREMENT LOG over length-prefixed fields;
#  (3) a seated REGISTRY, fail-closed; (4) every refusal carrying
#  reasoning + proof + lift (standing order 2026-12-14).
#  That core is NOT imported here: its policy rows, 49 slots and
#  countersign are A16/Knox seats, and importing them would seat
#  phone law inside a codon instrument — legacy shape wearing a
#  new name. The MECHANISM is rewritten to the 963×990 structure:
#  15 seated registers (R1..R15, 66 seats each, dress patterns
#  0000..1110), the reserve pattern 1111 refused by construction,
#  Glagolitic pair assignment refused while core seats it
#  NOT-SEATED, direct hardware ops refused (no hardware seated).
#  Court mark: BUILT-REWRITTEN (mechanism after shim_core.py,
#  structure native to 963×990; no shim code imported or copied
#  beyond the generic length-prefix chain construction, credited).
#
#  DOCTRINE: a driver that can do anything is a mouth, not a Vault.
#  Every op this package performs is named in the table below
#  before it runs; an op with no row refuses. Exports commit their
#  digest to the chain, so an artifact can be audited against the
#  exact ledger and op that produced it. Boundary rows are not
#  unimplemented features: each names the wall and its lift.
#
#  FOUR-ELEMENT CONTENT TEST:
#    Inputs:     op names; register numbers 1..15; labels + SHA-256
#                digests of artifacts; driver seat declarations.
#    Processes:  policy lookup (allowlist), register-file seating
#                and validation, hash-chain extend/verify/export.
#    Outputs:    verdict dicts, GateRefusal with coordinates,
#                chain heads, register descriptors.
#    Tolerances: exact — unknown op/register/driver refuses;
#                chain replay must reproduce every head byte-exact.
#
#  WELLS (drawn only where genuine):
#  [Well: Measurement] Chain heads and register ranges are
#    recomputed and asserted in test_drivers.py, never asserted
#    from this header. [Well: Law] EE-ARR-FR 1.2 / SP-ARR-001
#    v1.2 attribution above; the chain is an integrity seat, not
#    a secret and not a signature. [Well: Scripture] "In the
#    mouth of two or three witnesses shall every word be
#    established" (1611, 2 Cor. 13:1) — policy row + chain head
#    are the two witnesses every export carries.
#
#  FULL INQUIRY:
#  [I-01] Who? Founder ordered Slice D + the firmware rewrite
#    addition, 2026-12-22; desk builds below 10/10, pen revises.
#  [I-02] What? The policy/register/chain core all drivers obey.
#  [I-03] Where? drivers/ beside core/ (seats990.json of record).
#  [I-04] When? XXII Dec, Anno V:xii.
#  [I-05] Why? Cross-platform drivers must fail closed the same
#    way on every platform, or "cross-platform" is a claim.
#  [I-06] How? Allowlist table, seated registers, hash chain,
#    stdlib only (hashlib/json/dataclasses).
# ═══════════════════════════════════════════════════════════════════

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field

# ---------------------------------------------------------------------------
# CONSTANTS — the 963×990 seats this core enforces (mirror of core/
# codons963.py, restated as driver law and cross-checked against the
# ledger at load time in export_drivers; a parting fails closed).
# MECHANISM: 15 registers × 66 seats = 990; 963 codons + 27 gates.
# DOCTRINE: constants are named once here for the driver layer; the
# core ledger remains the seat of record for the seats themselves.
# ---------------------------------------------------------------------------

REGISTER_COUNT = 15
SEATS_PER_REGISTER = 66
SEAT_COUNT = REGISTER_COUNT * SEATS_PER_REGISTER      # 990
CODON_COUNT = 963
GATE_COUNT = SEAT_COUNT - CODON_COUNT                 # 27
CROWN_REGISTERS = (13, 14, 15)
RESERVE_PATTERN = "1111"   # R16 dress, held; seating it is not a driver op
GENESIS_HEAD = "0" * 64    # chain origin; an empty chain's head, by definition
CHAIN_DOMAIN = b"codons963-seats990-drivers-v1"


class GateRefusal(Exception):
    """A refusal with coordinates: op, reasoning, proof, lift.

    MECHANISM: pattern after shim_core.GateRefusal (credited in the
    header), rewritten here so the driver layer carries no A16
    import. DOCTRINE: a gate without reasoning and proof is a
    claim, not a finding (standing order 2026-12-14).
    """

    def __init__(self, op: str, reasoning: str, proof: str, lift: str):
        self.op, self.reasoning, self.proof, self.lift = (
            op, reasoning, proof, lift)
        super().__init__(
            f"REFUSED {op}: {reasoning} | proof: {proof} | lift: {lift}")

    def as_dict(self) -> dict:
        return {"op": self.op, "verdict": "REFUSED",
                "reasoning": self.reasoning, "proof": self.proof,
                "lift": self.lift}


# ---------------------------------------------------------------------------
# §I. POLICY TABLE — the verdict exists before the op runs.
# MECHANISM: one row per op; request_op() consults the table and
# nothing else. No row = refusal (allowlist exhaustive, fail-closed).
# DOCTRINE: ALLOWED rows are the whole driver surface; REFUSED rows
# name boundary walls (reserve register, Glagolitic pairing while
# core seats it NOT-SEATED, direct hardware with no hardware).
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class PolicyRow:
    op: str
    verdict: str    # "ALLOWED" or "REFUSED"
    tier: str       # REUSED / REWRITTEN / NEW / BOUNDARY (court mark)
    reasoning: str
    proof: str
    lift: str


def _row(op, verdict, tier, reasoning, proof, lift):
    return PolicyRow(op, verdict, tier, reasoning, proof, lift)


POLICY_TABLE = {r.op: r for r in (
    _row("platform_detect", "ALLOWED", "NEW",
         "no house platform registry exists; capability seats must "
         "be measured per machine, never assumed",
         "grep for platform/sys.platform across resonance+pontifex "
         "found no registry (Slice D audit, 2026-12-22)",
         "n/a — allowed"),
    _row("export_json", "ALLOWED", "NEW",
         "seat ledger must travel byte-exact between platforms",
         "core/seats990.json is the ledger of record (990 seats)",
         "n/a — allowed"),
    _row("export_csv", "ALLOWED", "NEW",
         "flat ledger for spreadsheet/plate tooling",
         "same ledger of record; stdlib csv, deterministic columns",
         "n/a — allowed"),
    _row("export_abc", "ALLOWED", "REUSED",
         "house ABC writer already round-trips Tune->ABC->Tune; "
         "note spelling is reused, pitch derivation is rewritten "
         "to the register structure (see export_drivers)",
         "resonance/resonance/abc/writer.py write_abc + parser "
         "round-trip tests in resonance/tests/test_abc.py",
         "n/a — allowed; refuses if house writer absent"),
    _row("export_midi", "ALLOWED", "REWRITTEN",
         "crystal_import.to_midi is bound to its pattern/SEATS "
         "shape and cannot carry 15 registers; MIDI is rewritten "
         "firmware-fashion: one track per seated register",
         "resonance/studio/crystal_import.py to_midi validates a "
         "pattern dict and fixed SEATS (Slice D audit)",
         "n/a — allowed"),
    _row("glyph_dress", "ALLOWED", "REUSED",
         "prime U+2032 / crown U+00B0 are core's seated marks",
         "core/codons963.py PRIME/CROWN; ledger dressed_codon",
         "n/a — allowed"),
    _row("glyph_coverage", "ALLOWED", "NEW",
         "Lex coverage must be measured from the font file, not "
         "claimed from the family name",
         "stdlib TTF cmap parser (formats 4/6/12) in glyph_driver",
         "n/a — allowed"),
    _row("audio_bed_reuse", "ALLOWED", "REUSED",
         "solfeggio/tritonal beds already render and verify; "
         "wrapping fits because the bed shape is unchanged",
         "resonance/studio/solfeggio_bed.py, tritonal_enclave.py "
         "(numpy seats; capability-gated)",
         "n/a — allowed; refuses if numpy/house absent"),
    _row("seat_reserve_register", "REFUSED", "BOUNDARY",
         "pattern 1111 (R16) is held reserve; seating it changes "
         "963/990 to 1027/1056 and is a founder/core act, never "
         "a driver side-effect",
         "core/codons963.py RESERVE_PATTERN; counts of record",
         "founder order seating R16 in core, then a policy row"),
    _row("assign_glagolitic_pair", "REFUSED", "BOUNDARY",
         "core seats every glagolitic_pair_flag NOT-SEATED; a "
         "driver inventing pairings would forge doctrine",
         "core/seats990.json not_seated.glagolitic_pairs (990 "
         "NOT-SEATED, 0 flagged)",
         "a founder/Slice definition naming the pairing"),
    _row("hardware_direct", "REFUSED", "BOUNDARY",
         "no hardware is seated for this instrument; direct "
         "device drivers with no device are invention",
         "Slice D task boundary: 'Do not invent hardware drivers "
         "with no hardware'",
         "seated hardware + its register map, then a policy row"),
    _row("invent_pitch_doctrine", "REFUSED", "BOUNDARY",
         "driver pitch derivation is a named desk convention for "
         "export only; printing it as tuning doctrine would "
         "forge the tuning slice's seat",
         "tuning/ slice unseated at Slice D build time",
         "tuning slice seats a pitch law; drivers then obey it"),
)}


def request_op(op: str) -> dict:
    """Consult the allowlist. Returns the verdict dict or refuses.

    MECHANISM: table lookup only — no fallback, no fuzzy match.
    DOCTRINE: silence in the table is a closed gate.
    """
    row = POLICY_TABLE.get(op)
    if row is None:
        raise GateRefusal(
            op, "op has no policy row; the allowlist is exhaustive",
            f"policy table seats {sorted(POLICY_TABLE)}",
            "seat a policy row for this op before running it")
    if row.verdict != "ALLOWED":
        raise GateRefusal(op, row.reasoning, row.proof, row.lift)
    return {"op": row.op, "verdict": "ALLOWED", "tier": row.tier,
            "reasoning": row.reasoning}


def policy_census() -> dict:
    """Counts for the court seat: ops, allowed, refused, by tier."""
    tiers = {}
    for r in POLICY_TABLE.values():
        tiers[r.tier] = tiers.get(r.tier, 0) + 1
    allowed = sum(1 for r in POLICY_TABLE.values()
                  if r.verdict == "ALLOWED")
    return {"ops": len(POLICY_TABLE), "allowed": allowed,
            "refused": len(POLICY_TABLE) - allowed, "tiers": tiers}


# ---------------------------------------------------------------------------
# §II. SEATED REGISTER FILE — R1..R15 as driver-visible registers.
# MECHANISM: each register descriptor is derived arithmetically
# (pattern = register-1 in 4 bits, seat range contiguous 66-blocks,
# crown flag for R13..R15) and cross-checked against the ledger in
# export_drivers.validate_ledger. A driver declares the registers
# it serves; serving an unseated register (0, 16+, reserve) refuses.
# DOCTRINE: registers are seated before drivers attach, firmware-
# fashion — the register file is not negotiated at runtime.
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class RegisterSeat:
    register: int            # 1..15
    pattern: str             # 4-bit dress, 0000..1110
    first_seat: int          # 1, 67, 133, ... 925
    last_seat: int           # first + 65
    crown: bool              # R13/R14/R15 carry Crown Stops
    midi_channel: int        # 0..8,10..15 (GM drum channel 9 skipped)


def _midi_channel(register: int) -> int:
    """Register -> MIDI channel, skipping GM percussion channel 9.

    MECHANISM: 15 registers, 16 channels; registers 1..9 take
    channels 0..8, registers 10..15 take 10..15. Reasoning rides
    with the assignment: a codon seat sounding as a drum kit by
    accident would be a silent doctrine error in every DAW.
    """
    return register - 1 if register <= 9 else register


REGISTER_FILE = tuple(
    RegisterSeat(
        register=r,
        pattern=format(r - 1, "04b"),
        first_seat=(r - 1) * SEATS_PER_REGISTER + 1,
        last_seat=r * SEATS_PER_REGISTER,
        crown=r in CROWN_REGISTERS,
        midi_channel=_midi_channel(r),
    )
    for r in range(1, REGISTER_COUNT + 1)
)
assert REGISTER_FILE[-1].last_seat == SEAT_COUNT
assert len({s.midi_channel for s in REGISTER_FILE}) == REGISTER_COUNT
assert 9 not in {s.midi_channel for s in REGISTER_FILE}


def register_seat(register: int) -> RegisterSeat:
    """Look up a seated register or refuse (fail-closed).

    R16/reserve refuses through the policy boundary row, so the
    refusal carries the reserve reasoning, not a bare range error.
    """
    if register == REGISTER_COUNT + 1:
        request_op("seat_reserve_register")   # always refuses, with lift
    if not isinstance(register, int) or isinstance(register, bool) \
            or not 1 <= register <= REGISTER_COUNT:
        raise GateRefusal(
            "register_seat",
            f"register {register!r} is not seated; seated file is "
            f"R1..R{REGISTER_COUNT}",
            "REGISTER_FILE derived from core counts 15x66=990",
            "address a seated register, or seat a new one in core")
    return REGISTER_FILE[register - 1]


# ---------------------------------------------------------------------------
# §III. DRIVER REGISTRY — allowlisted driver seats, append-only.
# MECHANISM: only the four named driver seats may register, each
# declaring the registers it serves (validated against the file).
# Duplicate registration refuses; retirement marks, never vanishes
# (dispositions stand, house law). DOCTRINE: a driver that is not
# in the registry does not run; the registry is the allowlist's
# second witness beside the policy table.
# ---------------------------------------------------------------------------

DRIVER_SEATS = ("platform", "export", "glyph", "audio")


@dataclass
class DriverRegistry:
    drivers: dict = field(default_factory=dict)   # seat -> record

    def register(self, seat: str, module: str,
                 registers=range(1, REGISTER_COUNT + 1)) -> dict:
        if seat not in DRIVER_SEATS:
            raise GateRefusal(
                "register_driver",
                f"driver seat {seat!r} is not allowlisted",
                f"allowlisted seats: {list(DRIVER_SEATS)}",
                "seat a new driver seat in policy before registering")
        if seat in self.drivers and \
                self.drivers[seat]["status"] == "SEATED":
            raise GateRefusal(
                "register_driver",
                f"driver seat {seat!r} already seated by "
                f"{self.drivers[seat]['module']!r}",
                "registry is append-only; seats are not overwritten",
                "retire the seated driver first (marked, not vanished)")
        regs = tuple(register_seat(r).register for r in registers)
        if not regs:
            raise GateRefusal(
                "register_driver", "a driver serving no register "
                "cannot be audited against the frame",
                "registers=() presented",
                "declare at least one seated register")
        record = {"seat": seat, "module": module, "registers": regs,
                  "status": "SEATED"}
        self.drivers[seat] = record
        return dict(record)

    def retire(self, seat: str) -> dict:
        if seat not in self.drivers:
            raise GateRefusal(
                "register_driver", f"no driver seated at {seat!r}",
                f"seated: {sorted(self.drivers)}",
                "register before retiring")
        self.drivers[seat]["status"] = "RETIRED"   # marked, never vanished
        return dict(self.drivers[seat])

    def require(self, seat: str) -> dict:
        record = self.drivers.get(seat)
        if record is None or record["status"] != "SEATED":
            raise GateRefusal(
                "register_driver",
                f"driver seat {seat!r} is not seated",
                f"registry: { {k: v['status'] for k, v in self.drivers.items()} }",
                "register the driver before invoking it")
        return dict(record)


def default_registry() -> DriverRegistry:
    """The Slice D driver set, seated entire."""
    reg = DriverRegistry()
    reg.register("platform", "drivers.platform_driver")
    reg.register("export", "drivers.export_drivers")
    reg.register("glyph", "drivers.glyph_driver")
    reg.register("audio", "drivers.audio_driver")
    return reg


# ---------------------------------------------------------------------------
# §IV. MEASUREMENT CHAIN — every export commits its digest.
# MECHANISM: head_n = SHA256(domain || head_{n-1} || seq || label ||
# digest) over length-prefixed fields (construction after
# shim_core.MeasurementChain, credited; domain and labels are this
# instrument's own). Verification replays from genesis; edit,
# reorder, insertion or truncation breaks the head. Import
# re-verifies before seating — a chain that does not verify is
# tampered evidence, not evidence.
# DOCTRINE: an artifact without a chain entry is unmeasured and
# prints as such; the chain is integrity, never secrecy.
# ---------------------------------------------------------------------------

def _field(data: bytes) -> bytes:
    """Length-prefix one field: canonical, boundary-proof encoding."""
    return len(data).to_bytes(4, "big") + data


def _is_sha256_hex(value: object) -> bool:
    return (isinstance(value, str) and len(value) == 64
            and all(c in "0123456789abcdef" for c in value))


def digest_bytes(data: bytes) -> str:
    """SHA-256 hex of an artifact, the chain's unit of measure."""
    return hashlib.sha256(data).hexdigest()


def digest_text(text: str) -> str:
    return digest_bytes(text.encode("utf-8"))


class MeasurementChain:
    """Append-only hash-chained measurement log for driver ops."""

    def __init__(self) -> None:
        self.entries: list = []
        self.head: str = GENESIS_HEAD

    def _next_head(self, prev, seq, label, digest):
        h = hashlib.sha256()
        for part in (CHAIN_DOMAIN, prev.encode(), str(seq).encode(),
                     label.encode(), digest.encode()):
            h.update(_field(part))
        return h.hexdigest()

    def extend(self, label: str, digest_hex: str) -> str:
        """Commit one measurement; returns the new head. Fail-closed
        on unlabelled or non-SHA-256 input."""
        if not isinstance(label, str) or not label.strip():
            raise GateRefusal(
                "measure", "unlabelled measurement cannot be audited",
                f"label={label!r}", "name the op/seat measured")
        if not _is_sha256_hex(digest_hex):
            raise GateRefusal(
                "measure", "digest must be 64 lowercase hex (SHA-256)",
                f"got {digest_hex!r}", "supply a real SHA-256 digest")
        seq = len(self.entries)
        self.head = self._next_head(self.head, seq, label, digest_hex)
        self.entries.append({"seq": seq, "label": label,
                             "digest": digest_hex, "head": self.head})
        return self.head

    def measure_artifact(self, op: str, data: bytes) -> dict:
        """Policy-check an op, digest its artifact, chain it.

        MECHANISM: request_op runs first — a refused op produces
        no artifact entry, so the chain can never launder a
        boundary crossing into a measurement.
        """
        verdict = request_op(op)
        digest = digest_bytes(data)
        head = self.extend(op, digest)
        return {"op": op, "tier": verdict["tier"], "digest": digest,
                "head": head, "seq": len(self.entries) - 1}

    def verify(self) -> bool:
        """Replay from genesis; True only if every head reproduces."""
        head = GENESIS_HEAD
        for seq, e in enumerate(self.entries):
            if e.get("seq") != seq:
                return False
            head = self._next_head(head, seq, e["label"], e["digest"])
            if head != e["head"]:
                return False
        return head == self.head

    def export(self) -> dict:
        return {"kind": "codons963-drivers-measurement-chain-v1",
                "head": self.head,
                "entries": [dict(e) for e in self.entries]}

    @classmethod
    def import_(cls, data: dict) -> "MeasurementChain":
        chain = cls()
        try:
            chain.entries = [dict(e) for e in data["entries"]]
            chain.head = data["head"]
        except (KeyError, TypeError) as exc:
            raise GateRefusal(
                "measure", "exported chain is malformed",
                f"{type(exc).__name__}: {exc}",
                "supply an export() of this core") from exc
        if not chain.verify():
            raise GateRefusal(
                "measure",
                "imported chain does not verify against its head",
                "replay from genesis diverges from the seated heads",
                "none for this artifact; re-measure from source")
        return chain

    def export_json(self) -> str:
        return json.dumps(self.export(), indent=2, sort_keys=True) + "\n"


__all__ = [
    "REGISTER_COUNT", "SEATS_PER_REGISTER", "SEAT_COUNT", "CODON_COUNT",
    "GATE_COUNT", "CROWN_REGISTERS", "RESERVE_PATTERN", "GENESIS_HEAD",
    "GateRefusal", "PolicyRow", "POLICY_TABLE", "request_op",
    "policy_census", "RegisterSeat", "REGISTER_FILE", "register_seat",
    "DRIVER_SEATS", "DriverRegistry", "default_registry",
    "digest_bytes", "digest_text", "MeasurementChain",
]
