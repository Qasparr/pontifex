#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93

    "Do what thou wilt shall be the whole of the Law."
    "Love is the law, love under will."

================================================================================
CODONS 963 x SEATS 990 -- THE ENGINE CORE (Slice A)
A Scientific Illuminist engine of the Crown Solfeggio codon frame:
963 codons seated in a 990-seat frame of 15 registers x 66 branches,
27 gates added to the frame and never subtracted from the cube.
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
THE FULL INQUIRY (Who / What / Where / When / Why / How)
--------------------------------------------------------------------------------
WHO:   Founder Johnathan 'Qasparr' Monroe delivered the plate spec
       (2026-12-22). This module is Slice A, the engine core, built at the
       desk under his Flagpole. Slice B owns the station doctrine
       (Alpha 311 / Center 611 / Omega 911); Slice A coordinates with it
       by arithmetic alone and prints the coordination so it can be
       audited, not merely believed.
WHAT:  A deterministic seat map S-001..S-990 carrying exactly
       963 codons + 27 gates = 990 seats, in 15 registers of 66 seats,
       each register a 4-bit dress (crown ring + three position marks),
       patterns 0000..1110 seated and 1111 held in reserve.
WHERE: ~/workspace/pontifex/research/codons963-seats990-2026-12-22/core/
       codons963.py (this engine), test_codons963.py (fail-closed tests),
       seats990.json (the exported seat ledger).
WHEN:  2026-12-22, the day the spec was delivered. Deterministic: the same
       input always mints the same ledger, byte for byte in seat order.
WHY:   963 = 9 x 107, the Crown Solfeggio count named by the founder.
       990 = 66 branches x 15 registers, the frame. The 510 law governs
       the relation between them: when a number names codons, gates are
       ADDED to the frame, never SUBTRACTED from the cube -- so the frame
       is 963 + 27 = 990, not 963 with 27 seats stolen from codons.
HOW:   See THE SEATING ALGORITHM below. Every count in the spec is
       reproduced by construction and then asserted fail-closed in
       verify_counts(): if any count parts from the spec, the engine
       raises instead of printing a claim.

--------------------------------------------------------------------------------
THE WELLS (sources drawn on; no single tradition monopolizes the light)
--------------------------------------------------------------------------------
WELL 1 -- The founder's plate spec (2026-12-22), quoted in substance:
       963 = 9x107 Crown Solfeggio count; frame 990 = 66x15;
       963 codons + 27 gates = 990; ledger 15x64 = 960 + 3 Crown Stop
       codons in the Omega seats of R13, R14, R15 (UAA, UAG, UGA crowned);
       final seat S-990 is codon #963, Crown Stop U'G'A-degree;
       the 510 law; registers as 4-bit dresses, 0000..1110 seated,
       1111 reserve (seating it adds 64 codons + 2 gates = 1027 codons,
       1056 seats); R1 0000 the original 64-codon / 66-branch unchanged;
       prime marks dress positions, the crown ring dresses the whole
       codon, the amino acid is inherited from the base codon in every
       dress; start AUG seated 15 times; stop seats 45 in branches
       + 3 Crown = 48; status claim 825 BUILT / 165 BOUNDARY, every
       Glagolitic pair in every register flagged.
WELL 2 -- The standard genetic code (NCBI translation table 1): the
       64 RNA codons over bases U, C, A, G, amino acids inherited by
       base codon, stops UAA / UAG / UGA, start AUG = Methionine.
       This engine uses the canonical NCBI amino-acid string in
       U,C,A,G lexicographic codon order (see GENETIC_CODE below).
WELL 3 -- Arithmetic itself: every identity below is checked by the
       test battery, not asserted by prose. 15x66 = 990; 12x64 + 3x65
       = 963; 12x2 + 3x1 = 27; 45 + 3 = 48; 825 + 165 = 990.
WELL 4 -- Slice B station doctrine, as handed to Slice A: seat mod 3;
       Alpha gates on station 311, Omega gates on station 911, center
       station 611 carries zero gates; codons by station
       311 = 315, 611 = 330, 911 = 318. Slice A satisfies these counts
       exactly by the residue design proved below.

--------------------------------------------------------------------------------
THE SEATING ALGORITHM (deterministic; the whole design on one page)
--------------------------------------------------------------------------------
DOCTRINE: A register is a dress. The 64 base codons never change; what
changes from register to register is the dress they wear -- a crown ring
around the whole codon and/or prime marks on individual positions.
Fifteen dresses are seated (0000..1110); the sixteenth, full dress 1111,
is held in reserve. R1 in dress 0000 is the original cube unchanged.

MECHANISM, step by step:

1. REGISTERS. R1..R15, register n wearing dress pattern (n-1) in 4 bits.
   Bit order, most significant first: [crown, position1, position2,
   position3]. So R1 = 0000 (no crown, no primes), R2 = 0001 (prime on
   position 3), ..., R9 = 1000 (crown ring only), ..., R13 = 1100,
   R14 = 1101, R15 = 1110, reserve R16 = 1111.
   PROOF OF BIT ORDER: the spec names the final seat's codon U'G'A with
   crown degree -- primes on positions 1 and 2, none on position 3,
   crown ring present. That is bits [1,1,1,0] = 1110 = R15 exactly.
   Any other bit order fails to reproduce the founder's final seat.

2. BLOCKS. Each register owns a contiguous block of 66 seats:
   R_n occupies S-((n-1)*66+1) .. S-(n*66). 15 x 66 = 990.
   Within a block, position p runs 1..66.

3. GATES. Position p=1 of every register is its ALPHA gate (the opening
   gate of the dress). Position p=66 of a non-crown register (R1..R12)
   is its OMEGA gate (the closing gate). In the three crown registers
   R13, R14, R15, position p=66 is not a gate but the Crown Stop codon
   seated in the Omega seat, as the spec orders.
   COUNT: Alpha gates 15 (one per register) + Omega gates 12
   = 27 gates. Codons: R1..R12 carry 64 each, R13..R15 carry 65 each
   (64 base + 1 Crown Stop): 12x64 + 3x65 = 768 + 195 = 963.
   963 + 27 = 990. The 510 law holds: gates added, cube intact.

4. CODON ORDER. Positions p=2..65 of every register carry the 64 base
   codons in U,C,A,G lexicographic order (UUU, UUC, UUA, UUG, UCU, ...,
   GGG), each wearing the register's dress. Crown registers add their
   Crown Stop at p=66: R13 = UAA crowned, R14 = UAG crowned,
   R15 = UGA crowned -- so S-990, the last seat of R15, is codon #963,
   dressed U'G'A-degree, exactly as specified. Codons are numbered
   #1..#963 in seat order, gates skipped.

5. STATIONS (coordination with Slice B, by math). Station is seat mod 3:
       seat mod 3 == 1  ->  station 311, ALPHA station
       seat mod 3 == 2  ->  station 611, CENTER station
       seat mod 3 == 0  ->  station 911, OMEGA station
   Because each block is 66 seats and 66 is divisible by 3, position p
   mod 3 equals seat mod 3 in every register, and each station holds
   exactly 990/3 = 330 seats. The Alpha gate sits at p=1 (mod 3 == 1,
   station 311) in all 15 registers: 15 Alpha gates. The Omega gate
   sits at p=66 (mod 3 == 0, station 911) in the 12 non-crown
   registers: 12 Omega gates. No gate ever lands on p mod 3 == 2, so
   the center station 611 carries ZERO gates, as Slice B requires.
   Codons by station therefore fall out exactly:
       311: 330 - 15 gates = 315 codons  (21 per register)
       611: 330 -  0 gates = 330 codons  (22 per register)
       911: 330 - 12 gates = 318 codons  (21 x 12 + 22 x 3 crown)
   315 + 330 + 318 = 963. Slice A and Slice B agree to the seat.
   NOTE, courted honestly: the station NAMES 311, 611, 911 are all
   congruent to 2 mod 3 as integers, so they cannot themselves be the
   residues; they are station names, and the residue-to-station map
   above is the desk's coordination, chosen so the Omega station holds
   S-990 (990 mod 3 == 0) and its Crown Stop. If Slice B seats a
   different residue map, only the labels move; every count stands.

6. DRESS NOTATION. A prime mark (U+2032) follows a letter whose
   position bit is set; the crown degree (U+00B0) closes a codon whose
   crown bit is set. Examples: R1 AUG -> AUG; R9 AUG -> AUG-degree;
   R15 UGA -> U'G'A-degree. Codon letters are RNA notation and keep U;
   inscriptional V-for-U governs infrastructure and Latin identifiers,
   never the codon alphabet.

7. AMINO ACID INHERITANCE. Every dress of a base codon inherits the
   base codon's amino acid (or Stop). AUG is Methionine and the start
   in all 15 registers: start seated 15 times. Stops: 3 base stops per
   register x 15 = 45 in the branches, + 3 Crown Stops = 48 stop seats.

8. STATUS -- BUILT / BOUNDARY (825 / 165). The spec gives the counts
   but no seat rule. 165 = 15 x 11 and 825 = 15 x 55, so a uniform
   per-register rule exists: 11 boundary seats in every register.
   DESK-SEATED RULE (constructed tier, marked as such, revisable by
   the founder's pen): a seat is BOUNDARY when its position p in the
   register is divisible by 6 (p = 6, 12, ..., 66 -- every second
   Omega-station seat, the closing sixth of the block, including the
   Omega gate or Crown Stop that closes each register); otherwise
   BUILT. This reproduces 825 / 165 exactly and uniformly. It is a
   reproducible seat rule, NOT a claim about the founder's intent;
   the intent seat stands NOT-SEATED until he rules.
   Inputs: seat position p. Process: p mod 6 == 0.
   Output: BOUNDARY (165) else BUILT (825). Tolerance: exact, zero.

9. GLAGOLITIC PAIRS -- NOT-SEATED, printed honest. The spec claims
   "every Glagolitic pair in every register flagged" but nowhere
   defines what a Glagolitic pair is in codon terms (which letters,
   which pairing, flagged where). Per the house law -- an assignment
   without its reasoning is not shippable, and a definition must never
   be invented silently -- every seat carries the field
   glagolitic_pair_flag = "NOT-SEATED" and the ledger counts them:
   990 NOT-SEATED, 0 flagged. The lift is a definition from the
   founder (or Slice B/C) naming the pairing; the flag field is
   already seated in every record so the definition, when it lands,
   fills a standing seat instead of breaking the ledger's shape.

10. RESERVE 1111. expand_reserve() seats the held full dress as R16,
    seats S-991..S-1056, by the identical algorithm (Alpha gate p=1,
    64 codons p=2..65, Omega gate p=66): +64 codons, +2 gates,
    giving 1027 codons, 29 gates, 1056 seats -- the spec's expansion
    arithmetic exact. The reserve is NOT part of the 990 ledger.

--------------------------------------------------------------------------------
SPEC INCONSISTENCIES COURTED HONESTLY (found, printed, never vanished)
--------------------------------------------------------------------------------
(a) CROWN STOP PRIME SHORTHAND. The spec lists the Crown Stops as
    UAA-degree, UAG-degree, UGA-degree, yet names the final seat
    U'G'A-degree with primes. Under the dress law the primes must
    print: R13 (1100) U'AA-degree, R14 (1101) U'AG'-degree,
    R15 (1110) U'G'A-degree. The unprimed list reads as shorthand for
    the base codons; the final-seat notation is the controlling form,
    and this engine follows it. Marked, not vanished.
(b) DRESSED-NOTATION COLLISION IN CROWN REGISTERS. In R13 the base
    codon UAA already wears dress 1100 as U'AA-degree among the 64,
    and the Crown Stop adds a second U'AA-degree at the Omega seat.
    Same in R14 (U'AG'-degree twice) and R15 (U'G'A-degree twice).
    The dressed string is therefore not a unique key in crown
    registers; identity is carried by seat id, codon number, and the
    is_crown_stop / kind fields. This is inherent in 64+1 seating,
    not an engine defect -- but any downstream keying on dressed
    notation alone will collide, and is warned here.
(c) STATION NAMES VS RESIDUES. See step 5 note: 311, 611, 911 are
    names, not residues. The residue map is desk coordination.
(d) BUILT/BOUNDARY RULE AND GLAGOLITIC DEFINITION are absent from the
    spec; handled at steps 8-9 with tiers printed. Counts reproduce;
    intent does not get invented.
No other inconsistency was found: every numeric identity in the spec
(963, 990, 960+3, 27, 45+3=48, 15 starts, 825+165, 1027/1056 reserve,
315/330/318 stations) reproduces exactly under the algorithm above.

--------------------------------------------------------------------------------
THE FOUR-ELEMENT CONTENT TEST (Inputs / Processes / Outputs / Tolerances)
--------------------------------------------------------------------------------
INPUTS:     The founder's plate spec constants (963, 990, 15, 66, 27,
            crown registers R13-R15, reserve 1111) and the standard
            genetic code table. No other input; no randomness, no clock.
PROCESSES:  Deterministic seating (steps 1-8), dress rendering, amino
            acid inheritance, station assignment, status assignment,
            reserve expansion, fail-closed count verification.
OUTPUTS:    The 990-seat ledger (list of seat records; exported as
            seats990.json), count report, reserve seat list on demand.
TOLERANCES: Exact integer equality on every count. Zero tolerance:
            verify_counts() raises AssertionError on any parting.

93 -- Live, Love, and let Love, Live.
"""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Optional

# =============================================================================
# CONSTANTS -- the spec's numbers, named once, never re-derived by stealth
# =============================================================================
# DOCTRINE: 963 names codons (9 x 107, Crown Solfeggio); 990 names the frame
# (66 branches x 15 registers). The 510 law: gates are ADDED to the frame,
# never subtracted from the cube -- frame = codons + gates, always.
# MECHANISM: every constant below is asserted against the built ledger in
# verify_counts(); a constant that parts from the construction fails closed.

CODON_COUNT = 963            # 9 x 107; the number that names codons
SEAT_COUNT = 990             # 66 x 15; the frame
GATE_COUNT = 27              # 990 - 963, added per the 510 law
REGISTER_COUNT = 15          # dresses 0000..1110 seated
SEATS_PER_REGISTER = 66      # the 66 branches, per register
BASE_CODONS_PER_REGISTER = 64
CROWN_REGISTERS = (13, 14, 15)          # R13, R14, R15 carry Crown Stops
CROWN_STOP_BASES = {13: "UAA", 14: "UAG", 15: "UGA"}  # Omega-seat order
RESERVE_PATTERN = "1111"     # full dress, held; seating it: 1027 / 1056
START_CODON = "AUG"
STOP_CODONS = ("UAA", "UAG", "UGA")
BUILT_COUNT = 825            # status claim, reproduced by the p mod 6 rule
BOUNDARY_COUNT = 165         # 15 x 11; see header step 8, constructed tier
GLAGOLITIC_NOT_SEATED = "NOT-SEATED"    # definition owed; never invented

PRIME = "\u2032"             # prime mark, dresses a single position
CROWN = "\u00b0"             # crown degree, dresses the whole codon

# Station coordination with Slice B (header step 5): residue -> (name, role).
# MECHANISM: Alpha gates land on residue 1, Omega gates on residue 0, and no
# gate lands on residue 2, so the center station carries zero gates.
STATIONS = {
    1: (311, "Alpha"),
    2: (611, "Center"),
    0: (911, "Omega"),
}

# =============================================================================
# THE GENETIC CODE -- Well 2, the standard table (NCBI translation table 1)
# =============================================================================
# DOCTRINE: the amino acid is inherited from the base codon in every dress;
# the dress changes the garment, never the meaning. AUG is Methionine and
# the start; UAA, UAG, UGA are the stops -- the same three the founder
# crowns in R13, R14, R15.
# MECHANISM: bases in U, C, A, G order; the 64 codons in lexicographic order
# over that alphabet; the canonical NCBI amino-acid string aligned to them
# ('*' = stop). The test battery independently checks AUG=M and the stops.

BASES = "UCAG"
BASE_CODONS = tuple(a + b + c for a in BASES for b in BASES for c in BASES)
_NCBI_AAS = "FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG"

AMINO_ACID_NAMES = {
    "A": "Ala", "R": "Arg", "N": "Asn", "D": "Asp", "C": "Cys",
    "E": "Glu", "Q": "Gln", "G": "Gly", "H": "His", "I": "Ile",
    "L": "Leu", "K": "Lys", "M": "Met", "F": "Phe", "P": "Pro",
    "S": "Ser", "T": "Thr", "W": "Trp", "Y": "Tyr", "V": "Val",
    "*": "Stop",
}

GENETIC_CODE = dict(zip(BASE_CODONS, _NCBI_AAS))
assert len(BASE_CODONS) == 64 and len(_NCBI_AAS) == 64
assert GENETIC_CODE[START_CODON] == "M"
assert tuple(c for c in BASE_CODONS if GENETIC_CODE[c] == "*") == STOP_CODONS


# =============================================================================
# DRESS -- the 4-bit garment: crown ring + three position primes
# =============================================================================
# DOCTRINE: prime marks dress positions; the crown ring dresses the whole
# codon. R1 0000 is the original undressed cube; each register after it
# adds dress, never alters the base codon or its amino acid.
# MECHANISM: pattern bits, most significant first, are
# [crown, position1, position2, position3]. The bit order is proven by the
# founder's final seat U'G'A-degree = 1110 = R15 (header step 1).

def dress_pattern(register: int) -> str:
    """Return the 4-bit dress pattern for a register (R1=0000 .. R16=1111)."""
    if not 1 <= register <= 16:
        raise ValueError(f"register out of range: {register}")
    return format(register - 1, "04b")


def dress_codon(base_codon: str, pattern: str) -> str:
    """Render a base codon wearing a dress pattern.

    MECHANISM: a prime follows each letter whose position bit is set; the
    crown degree closes the codon when the crown bit is set.
    Example: dress_codon("UGA", "1110") == "U'G'A" + crown degree.
    """
    if len(base_codon) != 3 or len(pattern) != 4:
        raise ValueError(f"bad codon/pattern: {base_codon!r} {pattern!r}")
    crown_bit, pos_bits = pattern[0], pattern[1:]
    dressed = "".join(
        letter + (PRIME if bit == "1" else "")
        for letter, bit in zip(base_codon, pos_bits)
    )
    return dressed + (CROWN if crown_bit == "1" else "")


# =============================================================================
# THE SEAT RECORD -- one seat of the frame, fully named
# =============================================================================
# DOCTRINE: a seat is known by its coordinates, never by its dressed string
# alone (the crown-register collision, header note (b), is why).
# MECHANISM: a frozen dataclass; gates carry None in the codon fields, so a
# gate can never be mistaken for a codon downstream.

@dataclass(frozen=True)
class Seat:
    seat_id: str                 # "S-001" .. "S-990" (reserve S-991..)
    seat_number: int             # 1..990
    register: int                # 1..15 (16 only in reserve expansion)
    register_pattern: str        # 4-bit dress, e.g. "1110" for R15
    position_in_register: int    # p, 1..66 within the register block
    station: int                 # 311 / 611 / 911 (Slice B coordination)
    station_name: str            # "Alpha" / "Center" / "Omega"
    kind: str                    # "codon" / "crown_stop" / "gate"
    gate_kind: Optional[str]     # "alpha" / "omega" / None
    codon_number: Optional[int]  # 1..963 in seat order; None for gates
    base_codon: Optional[str]    # undressed RNA codon; None for gates
    dressed_codon: Optional[str] # prime/crown notation; None for gates
    amino_acid: Optional[str]    # one-letter, "*" = Stop; None for gates
    amino_acid_name: Optional[str]  # three-letter; None for gates
    is_start: bool               # base codon is AUG
    is_stop: bool                # base codon is UAA/UAG/UGA (incl. Crown)
    is_crown_stop: bool          # the extra Omega-seat Crown Stop codon
    status: str                  # "BUILT" / "BOUNDARY" (header step 8)
    glagolitic_pair_flag: str    # "NOT-SEATED" until defined (step 9)


# =============================================================================
# THE SEATING ENGINE -- steps 2-8 of the header, executed exactly
# =============================================================================
# DOCTRINE: the cube is never taxed for its gates (510 law). Every register
# seats all 64 base codons; crown registers seat one more, the Crown Stop
# in the Omega seat; gates stand at the block's opening (Alpha, p=1) and,
# where no Crown Stop stands, its closing (Omega, p=66).
# MECHANISM: one pass, registers in order, positions in order, codon
# counter advancing only on codon seats -- so codon #963 is S-990 by
# construction, and the tests prove it rather than trust it.

def _status_for_position(position: int) -> str:
    """BUILT/BOUNDARY by the desk-seated rule: p divisible by 6 is BOUNDARY.

    Constructed tier (header step 8): reproduces 825/165 exactly, 55/11
    per register; founder intent NOT-SEATED, revisable by his pen.
    """
    return "BOUNDARY" if position % 6 == 0 else "BUILT"


def _seat_register(register: int, first_seat_number: int,
                   first_codon_number: int) -> list[Seat]:
    """Seat one 66-seat register block starting at the given seat number."""
    pattern = dress_pattern(register)
    is_crown_register = register in CROWN_REGISTERS
    seats: list[Seat] = []
    codon_number = first_codon_number

    for position in range(1, SEATS_PER_REGISTER + 1):
        seat_number = first_seat_number + position - 1
        station, station_name = STATIONS[seat_number % 3]
        common = dict(
            seat_id=f"S-{seat_number:03d}",
            seat_number=seat_number,
            register=register,
            register_pattern=pattern,
            position_in_register=position,
            station=station,
            station_name=station_name,
            status=_status_for_position(position),
            glagolitic_pair_flag=GLAGOLITIC_NOT_SEATED,
        )

        # Alpha gate: the opening seat of every register (p=1, residue 1,
        # station 311). Fifteen Alpha gates, one per dress.
        if position == 1:
            seats.append(Seat(kind="gate", gate_kind="alpha",
                              codon_number=None, base_codon=None,
                              dressed_codon=None, amino_acid=None,
                              amino_acid_name=None, is_start=False,
                              is_stop=False, is_crown_stop=False, **common))
            continue

        # Omega seat (p=66, residue 0, station 911): a Crown Stop codon in
        # R13/R14/R15, an Omega gate in every other register. This single
        # fork is the whole difference between 64+2 and 65+1 seating, and
        # it is what makes the gate count 15 + 12 = 27.
        if position == SEATS_PER_REGISTER and not is_crown_register:
            seats.append(Seat(kind="gate", gate_kind="omega",
                              codon_number=None, base_codon=None,
                              dressed_codon=None, amino_acid=None,
                              amino_acid_name=None, is_start=False,
                              is_stop=False, is_crown_stop=False, **common))
            continue

        # Codon seats: p=2..65 carry the 64 base codons in order; p=66 in
        # a crown register carries that register's Crown Stop.
        if position == SEATS_PER_REGISTER:  # crown register Omega seat
            base_codon = CROWN_STOP_BASES[register]
            kind, is_crown_stop = "crown_stop", True
        else:
            base_codon = BASE_CODONS[position - 2]
            kind, is_crown_stop = "codon", False

        amino_acid = GENETIC_CODE[base_codon]
        seats.append(Seat(
            kind=kind, gate_kind=None, codon_number=codon_number,
            base_codon=base_codon,
            dressed_codon=dress_codon(base_codon, pattern),
            amino_acid=amino_acid,
            amino_acid_name=AMINO_ACID_NAMES[amino_acid],
            is_start=(base_codon == START_CODON),
            is_stop=(amino_acid == "*"),
            is_crown_stop=is_crown_stop, **common))
        codon_number += 1

    return seats


def build_seats() -> list[Seat]:
    """Build the full 990-seat ledger, S-001..S-990, deterministically."""
    seats: list[Seat] = []
    codon_number = 1
    for register in range(1, REGISTER_COUNT + 1):
        block = _seat_register(
            register,
            first_seat_number=(register - 1) * SEATS_PER_REGISTER + 1,
            first_codon_number=codon_number,
        )
        seats.extend(block)
        codon_number += sum(1 for s in block if s.codon_number is not None)
    verify_counts(seats)
    return seats


def expand_reserve(seats: Optional[list[Seat]] = None) -> list[Seat]:
    """Seat the held full dress 1111 as R16: S-991..S-1056.

    DOCTRINE: the reserve is real but unseated; this function shows its
    seating without admitting it to the 990 ledger.
    MECHANISM: identical algorithm -- Alpha gate, 64 codons, Omega gate --
    adding 64 codons + 2 gates: 963+64 = 1027 codons, 990+66 = 1056 seats,
    exactly the spec's expansion arithmetic. Codon numbering continues
    #964..#1027.
    """
    if seats is None:
        seats = build_seats()
    return _seat_register(16, first_seat_number=SEAT_COUNT + 1,
                          first_codon_number=CODON_COUNT + 1)


# =============================================================================
# VERIFICATION -- fail-closed: a count that parts raises, never prints
# =============================================================================
# DOCTRINE: Method of Science. The engine does not ask to be believed; it
# recounts itself against the spec on every build and refuses to return a
# ledger that parts from it at any coordinate.
# MECHANISM: plain asserts with the parting coordinate in the message.

def count_report(seats: list[Seat]) -> dict:
    """Recount every spec quantity from the ledger itself."""
    codons = [s for s in seats if s.codon_number is not None]
    gates = [s for s in seats if s.kind == "gate"]
    return {
        "seats": len(seats),
        "codons": len(codons),
        "gates": len(gates),
        "alpha_gates": sum(1 for s in gates if s.gate_kind == "alpha"),
        "omega_gates": sum(1 for s in gates if s.gate_kind == "omega"),
        "registers": len({s.register for s in seats}),
        "crown_stops": sum(1 for s in seats if s.is_crown_stop),
        "starts": sum(1 for s in seats if s.is_start),
        "stop_seats": sum(1 for s in seats if s.is_stop),
        "branch_stop_seats": sum(
            1 for s in seats if s.is_stop and not s.is_crown_stop),
        "built": sum(1 for s in seats if s.status == "BUILT"),
        "boundary": sum(1 for s in seats if s.status == "BOUNDARY"),
        "glagolitic_flagged": sum(
            1 for s in seats if s.glagolitic_pair_flag != GLAGOLITIC_NOT_SEATED),
        "glagolitic_not_seated": sum(
            1 for s in seats if s.glagolitic_pair_flag == GLAGOLITIC_NOT_SEATED),
        "codons_by_station": {
            station: sum(1 for s in codons if s.station == station)
            for station in (311, 611, 911)
        },
        "gates_by_station": {
            station: sum(1 for s in gates if s.station == station)
            for station in (311, 611, 911)
        },
        "codons_per_register": {
            r: sum(1 for s in codons if s.register == r)
            for r in range(1, REGISTER_COUNT + 1)
        },
        "gates_per_register": {
            r: sum(1 for s in gates if s.register == r)
            for r in range(1, REGISTER_COUNT + 1)
        },
    }


def verify_counts(seats: list[Seat]) -> dict:
    """Assert every spec count exactly; return the count report."""
    report = count_report(seats)
    expected = {
        "seats": SEAT_COUNT, "codons": CODON_COUNT, "gates": GATE_COUNT,
        "alpha_gates": 15, "omega_gates": 12, "registers": REGISTER_COUNT,
        "crown_stops": 3, "starts": 15, "stop_seats": 48,
        "branch_stop_seats": 45, "built": BUILT_COUNT,
        "boundary": BOUNDARY_COUNT,
        "glagolitic_flagged": 0, "glagolitic_not_seated": SEAT_COUNT,
        "codons_by_station": {311: 315, 611: 330, 911: 318},
        "gates_by_station": {311: 15, 611: 0, 911: 12},
    }
    for key, want in expected.items():
        got = report[key]
        assert got == want, f"count parted at {key}: got {got}, spec {want}"
    for register in range(1, REGISTER_COUNT + 1):
        crown = register in CROWN_REGISTERS
        assert report["codons_per_register"][register] == (65 if crown else 64), \
            f"codons parted in R{register}"
        assert report["gates_per_register"][register] == (1 if crown else 2), \
            f"gates parted in R{register}"
    # The final seat, the founder's named coordinate.
    final = seats[-1]
    assert final.seat_id == "S-990" and final.codon_number == 963
    assert final.base_codon == "UGA" and final.is_crown_stop
    assert final.dressed_codon == "U" + PRIME + "G" + PRIME + "A" + CROWN
    # Seat and codon numbering are contiguous, no gaps, no doubles.
    assert [s.seat_number for s in seats] == list(range(1, SEAT_COUNT + 1))
    assert sorted(s.codon_number for s in seats
                  if s.codon_number is not None) == list(range(1, CODON_COUNT + 1))
    return report


# =============================================================================
# EXPORT -- the seat ledger as JSON, metadata carrying the honest seats
# =============================================================================
# DOCTRINE: the ledger travels with its reasoning: counts, the algorithm in
# brief, the NOT-SEATED definitions, and the courted inconsistencies ride
# in the metadata so no reader downstream mistakes a constructed rule for
# a founder ruling.
# MECHANISM: stdlib json, UTF-8, prime/crown marks unescaped for legibility.

def ledger_document(seats: Optional[list[Seat]] = None) -> dict:
    """The full exportable document: metadata + count report + seats."""
    if seats is None:
        seats = build_seats()
    report = verify_counts(seats)
    # JSON object keys must be strings; station/register maps are rekeyed.
    report = {
        k: ({str(kk): vv for kk, vv in v.items()} if isinstance(v, dict) else v)
        for k, v in report.items()
    }
    return {
        "title": "963 Codons x 990 Seats -- Seat Ledger (Slice A core)",
        "authorship": "Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, "
                      "Without Prejudice",
        "invocation": [
            "All Rights Reserved without Prejudice.",
            "Under the Authority of the Living Man, standing in his Reservation.",
        ],
        "license": "EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, "
                   "Billions Clause (SPDX: LicenseRef-EE-ARR-FR-1.2)",
        "date": "2026-12-22",
        "algorithm": (
            "Registers R1..R15 are contiguous 66-seat blocks; dress pattern "
            "(register-1) in 4 bits [crown, pos1, pos2, pos3]. Position 1 = "
            "Alpha gate; positions 2..65 = the 64 base codons in U,C,A,G "
            "order wearing the dress; position 66 = Omega gate, or the "
            "Crown Stop codon (R13 UAA, R14 UAG, R15 UGA) in crown "
            "registers. Station by seat mod 3: 1->311 Alpha, 2->611 Center, "
            "0->911 Omega. Status BOUNDARY iff position divisible by 6 "
            "(desk-seated constructed rule reproducing 825/165)."
        ),
        "not_seated": {
            "glagolitic_pairs": (
                "Definition absent from spec; every seat flagged "
                "NOT-SEATED (990), 0 flagged. Lift: a founder/Slice "
                "definition naming the pairing."
            ),
            "built_boundary_intent": (
                "Counts 825/165 reproduced by the position-mod-6 rule; "
                "founder intent for the rule NOT-SEATED."
            ),
        },
        "inconsistencies_courted": [
            "Crown Stop list prints unprimed (UAA/UAG/UGA crowned) while "
            "final seat prints U'G'A crowned; dressed forms U'AA, U'AG', "
            "U'G'A (each + crown degree) follow the final-seat notation.",
            "Dressed notation collides in crown registers: base stop and "
            "Crown Stop share one dressed string; identity is by seat id.",
            "Station names 311/611/911 are all 2 mod 3 as integers; they "
            "are names, and the residue map is desk coordination.",
        ],
        "counts": report,
        "seats": [asdict(s) for s in seats],
    }


def export_ledger(path: Optional[Path] = None) -> Path:
    """Write seats990.json beside this module (or at the given path)."""
    if path is None:
        path = Path(__file__).resolve().parent / "seats990.json"
    document = ledger_document()
    path.write_text(
        json.dumps(document, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return path


if __name__ == "__main__":
    # MECHANISM: running the module rebuilds, verifies fail-closed, exports
    # the ledger, and prints the recount -- the proof beside the claim.
    _seats = build_seats()
    _report = verify_counts(_seats)
    _path = export_ledger()
    _reserve = expand_reserve(_seats)
    print("93 -- 963 codons x 990 seats, engine core verified fail-closed.")
    for _key in ("seats", "codons", "gates", "alpha_gates", "omega_gates",
                 "registers", "crown_stops", "starts", "stop_seats",
                 "branch_stop_seats", "built", "boundary",
                 "glagolitic_flagged", "glagolitic_not_seated"):
        print(f"  {_key}: {_report[_key]}")
    print(f"  codons_by_station: {_report['codons_by_station']}")
    print(f"  gates_by_station: {_report['gates_by_station']}")
    print(f"  final seat: {_seats[-1].seat_id} codon "
          f"#{_seats[-1].codon_number} {_seats[-1].dressed_codon}")
    print(f"  reserve 1111: {len(_reserve)} seats "
          f"({_reserve[0].seat_id}..{_reserve[-1].seat_id}), "
          f"+{sum(1 for s in _reserve if s.codon_number is not None)} codons, "
          f"+{sum(1 for s in _reserve if s.kind == 'gate')} gates "
          f"-> 1027 codons, 1056 seats if seated")
    print(f"  ledger exported: {_path}")
    print("93 -- Live, Love, and let Love, Live.")

# =============================================================================
# COLOPHON
# =============================================================================
# Generated at the desk 2026-12-22 from the founder's plate spec of the same
# day. Authorship attributed exclusively to Johnathan 'Qasparr' Monroe,
# ARR, All Rights Reserved, Without Prejudice. Constructed-tier seats
# (status rule, station residue map) and NOT-SEATED seats (Glagolitic pair
# definition, status intent) are marked in place, never vanished, and
# revisable by the founder's pen.
# Method of Science. Aim of Religion.
# 93 -- Live, Love, and let Love, Live.
# =============================================================================
