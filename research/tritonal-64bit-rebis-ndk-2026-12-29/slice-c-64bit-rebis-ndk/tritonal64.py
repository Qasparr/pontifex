#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
TRITONAL 64-BIT WORD — CANONICAL ENCODING (Slice C)
XXIX day of December, Dies Martis, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2

MECHANISM: one 64-bit word, counted field by field, MSB first:
  [63:62] version   2 bits  value 1 only (0,2,3 refuse: unseated versions)
  [61:55] anchor    7 bits  0..66 (66 anchorages of 2026-12-28; 0 = unanchored)
  [54:52] tonvs     3 bits  0=I 1=A 2=U (tritonal anchors) 3=E 4=O (departures)
  [51:48] matrix    4 bits  0..8, row-major cell of the 3x3 Enn panel
  [47:27] scalar   21 bits  seed13<<8 | intensity8 (trifolded seat, 2026-12-23)
  [26:15] vector   12 bits  three signed 4-bit components (vx,vy,vz), -8..7
  [14:12] seat      3 bits  0..6, the seven REBIS seats (7 refuses)
  [11: 9] verb      3 bits  0..5, the six Vocare verbs (6,7 refuse)
  [ 8]    reserved  1 bit   must be 0 (a set bit is an unseated claim)
  [ 7: 0] checksum  8 bits  CRC-8 (poly 0x07, init 0x00) over bits [63:8]
  Counted: 2+7+3+4+21+12+3+3+1+8 = 64. No bit unaccounted, none double-seated.
DOCTRINE: every refusal is fail-closed and carries reasoning, proof, and
lift at its coordinate (house law 2026-12-14). A word that cannot prove
its checksum, version, and field ranges does not decode partially — it
refuses whole. Dispositions are marked, never vanished: GateRefusal
carries the offending value. The scalar seat is inherited byte-exact
from the trifolded design (seed13+intensity8); the anchor seat is sized
to the 66 anchorages, not to a round number; tonvs carries I·A·U with
E/O as named departures (Tritonal Vocalism), never silent extensions.
Device boundary plain: this is chamber code. SM-S166V (Verizon, locked)
is excluded by construction in device_gate(); Knox unspent; no flash,
root, unlock, or signing impersonation anywhere in this slice.
93 — Live, Love, and let Love, Live.
"""
from dataclasses import dataclass

VERSION = 1
ANCHOR_MAX = 66          # MECHANISM: 66 anchorages; 0 = unanchored seat
TONVS = ("I", "A", "U", "E", "O")   # DOCTRINE: I·A·U anchors, E/O departures
SEATS = ("AUDITVS", "VISVS", "ODORATVS", "GVSTVS", "VOCALIS",
         "VESTIGATOR", "JANVS")     # DOCTRINE: 5 senses + proof + twin gate
VERBS = ("ADVOKE", "INVOKE", "REVOKE", "DEVOKE", "EVOKE", "CONVOKE")
# Founder definitions, dictated 2026-12-28 23:42 EST, seated verbatim:
FOUNDER_VERBATIM = """ADVOKE(witness)             = call a voice to stand beside
INVOKE(authority, proof)    = call authority upon the matter
REVOKE(grant)               = call back permission
DEVOKE(principal)           = remove voice from its seat
EVOKE(stimulus) -> response = call forth measurable effect
CONVOKE(assembly)           = call together to witness and seal."""

FIELD_BITS = {"version": 2, "anchor": 7, "tonvs": 3, "matrix": 4,
              "scalar": 21, "vector": 12, "seat": 3, "verb": 3,
              "reserved": 1, "checksum": 8}
assert sum(FIELD_BITS.values()) == 64  # MECHANISM: the count is the proof


class GateRefusal(Exception):
    """MECHANISM: fail-closed refusal with reasoning/proof/lift inline.
    DOCTRINE: a gate without these three prints as a CLAIM, not a finding."""
    def __init__(self, gate, reasoning, proof, lift):
        self.gate, self.reasoning, self.proof, self.lift = gate, reasoning, proof, lift
        super().__init__(f"{gate}: {reasoning} | proof: {proof} | lift: {lift}")


def _int(v, name, lo, hi):
    # MECHANISM: plain int only; bool is an int subclass and must refuse,
    # else True silently seats as anchor 1 — a claim wearing a proof's coat.
    if type(v) is not int or not (lo <= v <= hi):
        raise GateRefusal(f"field:{name}",
            f"{name}={v!r} outside seated range {lo}..{hi}",
            "field widths counted in FIELD_BITS; ranges seated in DESIGN-C.md §I",
            f"present {name} as a plain int in {lo}..{hi}")
    return v


def crc8(data_bits56):
    """MECHANISM: CRC-8/SMBus (poly 0x07) over the 7 payload bytes, MSB first.
    DOCTRINE: checksum is a witness, not an authority — it proves the word
    was not altered in transit; it never proves the word was righteous."""
    crc = 0
    for shift in range(48, -1, -8):            # bytes of bits[63:8], top first
        crc ^= (data_bits56 >> shift) & 0xFF
        for _ in range(8):
            crc = ((crc << 1) ^ 0x07) & 0xFF if crc & 0x80 else (crc << 1) & 0xFF
    return crc


@dataclass(frozen=True)
class Word:
    """MECHANISM: the decoded face of one tritonal word; frozen, so a
    decoded word cannot be quietly re-seated after VESTIGATOR has seen it."""
    anchor: int; tonvs: int; matrix: int; seed13: int; intensity8: int
    vx: int; vy: int; vz: int; seat: int; verb: int

    @property
    def scalar21(self):  # MECHANISM: inherited packing, seed13 high.
        return (self.seed13 << 8) | self.intensity8

    @property
    def tonvs_name(self): return TONVS[self.tonvs]
    @property
    def seat_name(self): return SEATS[self.seat]
    @property
    def verb_name(self): return VERBS[self.verb]
    @property
    def matrix_rc(self): return divmod(self.matrix, 3)  # (row, col) of 3x3


def encode(w: Word) -> int:
    """MECHANISM: validate every field, pack MSB-first, append CRC-8.
    DOCTRINE: encode refuses exactly where decode refuses — one law, both
    faces of JANVS; a word the desk cannot read back is never issued."""
    _int(w.anchor, "anchor", 0, ANCHOR_MAX)
    _int(w.tonvs, "tonvs", 0, len(TONVS) - 1)
    _int(w.matrix, "matrix", 0, 8)
    _int(w.seed13, "seed13", 0, (1 << 13) - 1)
    _int(w.intensity8, "intensity8", 0, 255)
    for n, c in (("vx", w.vx), ("vy", w.vy), ("vz", w.vz)):
        _int(c, n, -8, 7)
    _int(w.seat, "seat", 0, len(SEATS) - 1)
    _int(w.verb, "verb", 0, len(VERBS) - 1)
    payload = ((VERSION << 62) | (w.anchor << 55) | (w.tonvs << 52)
               | (w.matrix << 48) | (w.scalar21 << 27)
               | ((w.vx & 0xF) << 23) | ((w.vy & 0xF) << 19) | ((w.vz & 0xF) << 15)
               | (w.seat << 12) | (w.verb << 9))   # reserved bit 8 = 0
    return payload | crc8(payload >> 8)


def _s4(x):  # MECHANISM: sign-extend a 4-bit two's-complement component.
    return x - 16 if x & 0x8 else x


def decode(word: int) -> Word:
    """MECHANISM: checksum first, then version, reserved, then field ranges;
    any failure refuses the whole word. DOCTRINE: order matters — a forged
    word with honest fields but a broken checksum is still a forgery, and
    a word from an unseated version is not read in this version's tongue."""
    _int(word, "word64", 0, (1 << 64) - 1)
    if crc8(word >> 8) != (word & 0xFF):
        raise GateRefusal("checksum", "CRC-8 mismatch; word altered or forged",
            f"computed {crc8(word >> 8):#04x} != carried {word & 0xFF:#04x}",
            "re-encode from validated fields; never patch a checksum by hand")
    if (word >> 62) != VERSION:
        raise GateRefusal("version", f"version {word >> 62} is not seated",
            "only version 1 is seated in this slice (DESIGN-C.md §I)",
            "seat the version by founder pen, then extend the decoder")
    if (word >> 8) & 1:
        raise GateRefusal("reserved", "reserved bit 8 is set",
            "reserved seats are unseated claims until the founder seats them",
            "clear the bit, or seat its meaning by founder pen")
    w = Word(anchor=(word >> 55) & 0x7F, tonvs=(word >> 52) & 0x7,
             matrix=(word >> 48) & 0xF, seed13=(word >> 35) & 0x1FFF,
             intensity8=(word >> 27) & 0xFF,
             vx=_s4((word >> 23) & 0xF), vy=_s4((word >> 19) & 0xF),
             vz=_s4((word >> 15) & 0xF), seat=(word >> 12) & 0x7,
             verb=(word >> 9) & 0x7)
    encode(w)  # MECHANISM: re-encode re-runs every range gate on decoded fields
    return w


def device_gate(model, knox_spent=False, rooted=False):
    """MECHANISM: deny-first device boundary, mirrored in the NDK core.
    DOCTRINE: the founder handset SM-S166V (Verizon, locked) is EXCLUDED
    by construction — named first, before any other test, in clean or
    compromised dress alike. Knox unspent is the standing law; a spent
    fuse or a rooted/unlocked seat refuses. Only dedicated unlocked test
    variants SM-A166B/E/M are ALLOW-TEST-UNIT; everything else, host
    included, is CHAMBER-ONLY. No flash/root/signing road exists here."""
    m = (model or "").strip().upper()
    if m == "SM-S166V":
        return "EXCLUDE-SM-S166V"
    if knox_spent:
        return "REFUSE-KNOX-SPENT"
    if rooted:
        return "REFUSE-ROOTED"
    if m in ("SM-A166B", "SM-A166E", "SM-A166M"):
        return "ALLOW-TEST-UNIT"
    return "CHAMBER-ONLY"
# 93 — Live, Love, and let Love, Live.
