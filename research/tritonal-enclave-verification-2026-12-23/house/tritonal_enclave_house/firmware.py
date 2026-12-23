#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
#  FIRMWARE.PY — MANIFEST PACK/UNPACK, GATES, BOUNDARY REFUSALS
#  Tritonal Enclave, house redo (Slice C), 2026-12-23.
#
#  "Method of Science, Aim of Religion."
#  XXIII day of December, Dies Mercurii, Sol in Capricorno,
#  Anno V:xii e.n. (2026 e.v.) — 93
#  Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
#  (Greek, -ARR, All Rights Reserved, Without Prejudice).
#  Scientific Illuminism: Enterprise • Educational •
#  Research & Development.
#  All Rights Reserved without Prejudice.
#  Under the Authority of the Living Man, standing in his Reservation.
#  Binding: EE-ARR-FR 1.2 (Source-Available, NOT Open-Source).
#  Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR,
#  All Rights Reserved, Without Prejudice. Right of claim hereby
#  reserved and coined under the authority of the Living Man.
#
#  MECHANISM: 9 channels (axoneme outer doublets; central pair
#  2 is a stated seat, not a channel) x 84 bits = 756 bits —
#  the codon756 frame entire (126 codons x 6 bits; 14 codons
#  per channel). Plus a 12-bit header = 768 bits = 96 bytes.
#  Channel field order (sealed comment, kept): id4 state4
#  version16 seed13 cell11 stratum2 anchor1 intensity8 flags8
#  crc16 parity1 = 84 exact. Bit order: MSB-first throughout,
#  stated here because the sealed header never stated it.
#
#  DOCTRINE — what the sealed header left unbuildable, seated:
#  pack/unpack were declared, never implemented (link would
#  fail); CRC polynomial, parity rule, and the 12-bit header
#  layout were undefined. House defines: CRC-16/CCITT-FALSE
#  (poly 0x1021, init 0xFFFF, no reflection, xorout 0) over the
#  67 field bits before the CRC, zero-padded to bytes MSB-first;
#  parity = even parity over the 83 bits before it; header =
#  version4(=1) anchor1 channels4(=9) reserved3(=0). These are
#  HOUSE definitions, printed as such — not recovered sealed
#  intent. The C header beside this module carries the same
#  definitions; the C implementation itself remains HELD
#  (chamber Python is the reference; no hardware claim).
#  Boundary refusals live here too: locked SM-S166V refused by
#  construction, $QIRA real value gated on licensed
#  professionals, hardware claims HELD until measured on device.
#
#  FOUR-ELEMENT CONTENT TEST:
#    Inputs:     9 validated channels + anchor; target claims.
#    Processes:  MSB-first pack, CRC/parity seal, verified unpack.
#    Outputs:    96 bytes; exact inverse; GateRefusal at boundary.
#    Tolerances: zero — any flipped bit fails CRC or parity.
# ═══════════════════════════════════════════════════════════════════

from dataclasses import dataclass
from enum import Enum

from .core import GateRefusal, require_range, require_sequence

REGISTER_ENTRIES = 8192
CUBE_CELLS = 1331
CHANNELS = 9                  # axoneme outer doublets
CENTRAL_PAIR = 2              # stated seat, not a channel
CHANNEL_BITS = 84             # 14 codons x 6 bits (codon756)
MANIFEST_BITS = 756           # 9 x 84
HEADER_BITS = 12
MANIFEST_BYTES = 96           # (12 + 756) / 8
HEADER_VERSION = 1
AUG_MAGIC6 = 0x23             # A=10 U=00 G=11 -> 100011, locked


class Gate(Enum):
    """Mars enter (write/update), Pallor reflect (verify/rollback)."""
    MARS_ENTER = 0
    PALLOR_REFLECT = 1


@dataclass(frozen=True)
class Channel:
    """Channel fields before packing; every seat validated.

    cell11 seats 0..1330 (the cube), not the full 11-bit
    0..2047: values 1331..2047 name no cell and refuse.
    stratum/anchor/seed consistency with the 11^3 map is the
    caller's seat unless check_cube_consistency is used.
    """
    id: int
    state: int
    version: int
    seed13: int
    cell11: int
    stratum2: int
    anchor1: int
    intensity8: int
    flags8: int

    def __post_init__(self):
        require_range("Channel.id", self.id, 0, CHANNELS - 1)
        require_range("Channel.state", self.state, 0, 15)
        require_range("Channel.version", self.version, 0, 65535)
        require_range("Channel.seed13", self.seed13, 0, 8191)
        require_range("Channel.cell11", self.cell11, 0, 1330)
        require_range("Channel.stratum2", self.stratum2, 0, 3)
        require_range("Channel.anchor1", self.anchor1, 0, 1)
        require_range("Channel.intensity8", self.intensity8, 0, 255)
        require_range("Channel.flags8", self.flags8, 0, 255)

    def field_bits(self):
        """The 67 pre-CRC field bits as an int, MSB-first order."""
        value = self.id
        for field, width in ((self.state, 4), (self.version, 16),
                             (self.seed13, 13), (self.cell11, 11),
                             (self.stratum2, 2), (self.anchor1, 1),
                             (self.intensity8, 8), (self.flags8, 8)):
            value = (value << width) | field
        return value  # 4+4+16+13+11+2+1+8+8 = 67 bits


def crc16_ccitt_false(data):
    """CRC-16/CCITT-FALSE over bytes. Check: b'123456789'->0x29B1."""
    crc = 0xFFFF
    for byte in data:
        crc ^= byte << 8
        for _ in range(8):
            crc = ((crc << 1) ^ 0x1021) & 0xFFFF \
                if crc & 0x8000 else (crc << 1) & 0xFFFF
    return crc


def _channel_word84(channel):
    fields = channel.field_bits()                    # 67 bits
    crc = crc16_ccitt_false(fields.to_bytes(9, "big"))  # pad MSB
    body83 = (fields << 16) | crc                    # 83 bits
    parity = bin(body83).count("1") & 1              # even parity
    return (body83 << 1) | parity                    # 84 bits


def pack_manifest(channels, anchor):
    """9 channels + anchor -> 96-byte manifest, MSB-first."""
    anchor = require_range("pack_manifest.anchor", anchor, 0, 1)
    channels = require_sequence("pack_manifest.channels",
                                channels, CHANNELS)
    for i, ch in enumerate(channels):
        if not isinstance(ch, Channel):
            raise GateRefusal(f"pack_manifest.channels[{i}]",
                              "channel must be a Channel",
                              f"got {type(ch).__name__}",
                              "supply Channel(...) seats")
    ids = [ch.id for ch in channels]
    if sorted(ids) != list(range(CHANNELS)):
        raise GateRefusal(
            "pack_manifest.channels",
            "channel ids must seat 0..8 exactly once; a doubled "
            "or missing doublet is a broken axoneme",
            f"got ids {ids}",
            "supply one channel per id 0..8, in any order")
    header = (HEADER_VERSION << 8) | (anchor << 7) \
        | (CHANNELS << 3)                            # reserved3 = 0
    word = header
    for ch in sorted(channels, key=lambda c: c.id):
        word = (word << CHANNEL_BITS) | _channel_word84(ch)
    return word.to_bytes(MANIFEST_BYTES, "big")


def unpack_manifest(data):
    """96 bytes -> (channels tuple by id, anchor). Fail-closed.

    Any header, CRC, or parity mismatch refuses with the
    coordinate; nothing is returned half-verified (Pallor gate).
    """
    if not isinstance(data, (bytes, bytearray)) \
            or len(data) != MANIFEST_BYTES:
        raise GateRefusal("unpack_manifest.data",
                          f"manifest is exactly {MANIFEST_BYTES} "
                          f"bytes",
                          f"got {type(data).__name__} "
                          f"len={len(data) if hasattr(data, '__len__') else '?'}",
                          f"supply {MANIFEST_BYTES} bytes from "
                          f"pack_manifest")
    word = int.from_bytes(bytes(data), "big")
    header = word >> MANIFEST_BITS
    version, anchor = header >> 8, (header >> 7) & 1
    count, reserved = (header >> 3) & 15, header & 7
    if version != HEADER_VERSION or count != CHANNELS or reserved:
        raise GateRefusal(
            "unpack_manifest.header",
            "header must seat version=1, channels=9, reserved=0",
            f"got version={version} channels={count} "
            f"reserved={reserved}",
            "supply a manifest packed by pack_manifest")
    channels = []
    for i in range(CHANNELS):
        shift = MANIFEST_BITS - CHANNEL_BITS * (i + 1)
        word84 = (word >> shift) & ((1 << CHANNEL_BITS) - 1)
        parity, body83 = word84 & 1, word84 >> 1
        if (bin(body83).count("1") & 1) != parity:
            raise GateRefusal(
                f"unpack_manifest.channels[{i}].parity",
                "even parity over 83 bits does not recompute",
                f"channel seat {i}",
                "restore the sealed manifest; corruption is "
                "marked, never repaired in silence")
        fields, crc = body83 >> 16, body83 & 0xFFFF
        if crc16_ccitt_false(fields.to_bytes(9, "big")) != crc:
            raise GateRefusal(
                f"unpack_manifest.channels[{i}].crc16",
                "CRC-16/CCITT-FALSE does not recompute",
                f"channel seat {i}",
                "restore the sealed manifest")
        seats = []
        rest = fields
        for width in (8, 8, 1, 2, 11, 13, 16, 4, 4):  # reverse
            seats.append(rest & ((1 << width) - 1))
            rest >>= width
        flags8, intensity8, anchor1, stratum2, cell11, seed13, \
            version16, state, cid = seats
        channels.append(Channel(cid, state, version16, seed13,
                                cell11, stratum2, anchor1,
                                intensity8, flags8))
    if [c.id for c in channels] != list(range(CHANNELS)):
        raise GateRefusal("unpack_manifest.channels",
                          "channel ids must read 0..8 in order",
                          f"got {[c.id for c in channels]}",
                          "supply a manifest from pack_manifest")
    return tuple(channels), anchor


def cube_address(seed13):
    """(anchor, stratum, x, y, z) for a register seed (11^3 map)."""
    from .tritonal_enclave_11cubed import index_to_cube
    return index_to_cube(require_range("cube_address.seed13",
                                       seed13, 0, 8191))


# ---------------------------------------------------------------------------
# BOUNDARY REFUSALS — the mouth/vault line, in code.
# ---------------------------------------------------------------------------

LOCKED_REFUSED = ("SM-S166V",)        # founder's Verizon unit
UNLOCKED_TEST_VARIANTS = ("SM-A166B", "SM-A166E", "SM-A166M")


def assert_flash_target_allowed(model):
    """Refuse locked/unknown flash targets by construction.

    Reasoning: rooting/flashing the locked unit spends the Knox
    fuse; chamber work never implies handset applicability.
    Proof: house device record 2026-12-22. Lift: a dedicated
    unlocked test unit (B/E/M) named by the founder.
    """
    if model in LOCKED_REFUSED:
        raise GateRefusal(
            "assert_flash_target_allowed",
            "locked Verizon unit refused by construction; Knox "
            "fuse is not spent",
            f"model={model}",
            "name a dedicated unlocked test unit "
            "(SM-A166B/E/M), or hold sealed")
    if model not in UNLOCKED_TEST_VARIANTS:
        raise GateRefusal(
            "assert_flash_target_allowed",
            "unknown target refused fail-closed",
            f"model={model!r}",
            "name SM-A166B, SM-A166E, or SM-A166M")
    return model


def assert_qira_value_allowed(mode, licensed_professional=False):
    """$QIRA: testnet seats; real value gated, never assumed.

    Reasoning: house token doctrine — testnet-first, licensed
    professionals before real value. Lift: licensed review
    seated by name, founder's pen.
    """
    if mode == "testnet":
        return mode
    if mode == "real_value" and licensed_professional is True:
        return mode
    raise GateRefusal(
        "assert_qira_value_allowed",
        "$QIRA real value is gated on licensed professionals; "
        "testnet is the seated road",
        f"mode={mode!r} licensed={licensed_professional!r}",
        "run testnet, or seat licensed review by name")


def assert_hardware_claim_measured(claim, measured_on_device=False):
    """Hardware-bound claims are HELD until measured on device."""
    if measured_on_device is True:
        return claim
    raise GateRefusal(
        "assert_hardware_claim_measured",
        "hardware-bound claim HELD until measured on device; "
        "chamber proof is not handset proof",
        f"claim={claim!r}",
        "measure on a named unlocked test unit and seat the "
        "measurement, or print the claim as HELD")


# ── Colophon ───────────────────────────────────────────────────────
# House redo, Slice C, 2026-12-23. Sealed source read as text
# only, never executed, never modified.
# Method of Science. Aim of Religion.
# 93 — Live, Love, and let Love, Live.
