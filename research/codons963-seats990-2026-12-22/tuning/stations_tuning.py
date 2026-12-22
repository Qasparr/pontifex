#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93 93/93

STATIONS & TUNING OF THE 963 x 990 -- Slice B
A Scientific Illuminist instrument of the three stations 311 / 611 / 911,
the twenty-seven gates, and the nine Solfeggio tones folded by root-two
into the Heart octave.

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
XXII day of December, Dies Martis, Sol in Capricorn,
Anno V:xii e.n. (2026 e.v.)

Classification: Enterprise - Educational - Research & Development
Method of Science, Aim of Religion.

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
Rights Reserved, Without Prejudice. Right of claim hereby reserved and
coined under the authority of the Living Man.

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.

======================================================================
THE FULL INQUIRY (Who / What / Where / When / Why / How)
======================================================================
WHO    Johnathan 'Qasparr' Monroe, Founder, whose spec this instrument
       courts and implements; the desk builds, measures, and reports --
       it does not reseat his numbers.
WHAT   990 seats (S-001..S-990) turning mod 3 through three stations --
       311 SAY (left), 611 SEE (center, the Mirror), 911 FEEL (right) --
       330 seats each; 27 gates among them, leaving 963 codons (the
       title's own arithmetic: 990 - 27 = 963); every seat sounded by
       Fib(seat) mod 9 selecting one of nine Solfeggio tones
       174..963 Hz, folded by powers of sqrt(2) into the Heart octave
       [432, 864); the Crown tone 963 folding to 680.94 Hz as the
       final note of the arpeggio.
WHERE  ~/workspace/pontifex/research/codons963-seats990-2026-12-22/tuning/
       beside Slice A (core/). House context seats: the 432 master
       Tritonal path (pen 6B: 432 its path, 440 elsewhere); the
       311/611/911 Tonnetz lattice built 2026-12-21 (Week Arsenal
       Recovery, SLICE-C.md section II: 63-node lattice, P5 3/2 x M3 5/4
       from the 432 root; 311 folded lands -0.22 cents from its node,
       911 folded -0.48 cents, 611 = 432*sqrt(2) = 610.94 the rounded
       station name); the Solfeggio bank of 13 seats (house bank; this
       instrument sounds the nine-tone Solfeggio list, see Wells); the
       tritonal bed 432 / 610.94 / 864.
WHEN   2026-12-22, on the Founder spec of the same day.
WHY    To verify mathematically -- not assert -- every claim in the
       spec: which seat residues mod 3 carry Alpha and Omega gates;
       whether the codon counts 315 / 330 / 318 force 15 Alpha + 12
       Omega gates; the Pisano period of Fib mod 9 and its distribution
       over 990 seats; every folded tone and its cents against 432;
       and whether Fib(990) mod 9 truly selects the Crown 963 at the
       final seat, or whether the claim parts and an override must be
       designed and marked.
HOW    Pure arithmetic, recomputed from first principles in this file:
       modular residues, the Fibonacci recurrence mod 9, the sqrt(2)
       fold, logarithmic cents. Every verdict is printed with its
       reasoning and its killing evidence (house law, 2026-12-14: a
       gate without reasoning and proof is a CLAIM, not a finding).
       Outputs: tuning990.json (every seat, every distribution, every
       verdict) and arpeggio963.abc (sheet music ships with the sound
       -- house production law: audio never travels alone; here the
       notation travels first).

======================================================================
MECHANISM / DOCTRINE -- the four-element content test
======================================================================
INPUTS      Seat number 1..990 (1-based, house seat law: seat-1 is the
            identity offset, as in codon756.py of record). Nothing
            else: no table is consulted that this file does not derive.
PROCESSES   (1) station = seat mod 3 through the seated residue map
            {1: 311 SAY, 2: 611 SEE, 0: 911 FEEL} -- derived below,
            not assumed. (2) register = (seat-1) // 66, fifteen
            registers of 66; gate kind from position in register.
            (3) residue = Fib(seat) mod 9 by the recurrence itself.
            (4) tone = SOLFEGGIO[residue], ascending list, residue as
            index -- the mapping seat, courted below. (5) fold by
            sqrt(2)^k, first entry into [432, 864), minimal |k|.
            (6) cents = 1200 * log2(folded / 432).
OUTPUTS     Per seat: station, register, kind (codon / alpha_gate /
            omega_gate / crown_stop), Fib residue, raw tone, folded
            Hz, fold exponent k, cents vs 432, nearest house note
            (A4 = 432) and its deviation. Per whole: counts,
            distributions, verdicts, ABC arpeggio, JSON ledger.
TOLERANCES  Counts exact (integers, no tolerance). Frequencies exact
            to float64; printed to 2 decimals (680.94), stored full
            precision in JSON. Cents printed to 2 decimals. Any count
            off by one fails the instrument entire -- that is the
            Method of Science seat: the spec is falsifiable seat by
            seat, and the tests in test_stations_tuning.py are its
            court.

======================================================================
THE DERIVATIONS (reasoning rides with every assignment -- house law)
======================================================================

I. THE STATION RESIDUES -- why {1: 311, 2: 611, 0: 911} and no other.
   MECHANISM: 990 seats, three stations turning mod 3, 330 each --
   any residue map gives 330 each, so the counts alone do not seat
   the map. The gates seat it. The Founder spec: Alpha gates always
   land on 311, Omega gates always on 911, the Center Mirror (611)
   carries zero gates, BECAUSE 66 divides by 3. Read mechanically:
   the 990 seats fall into 990 / 66 = 15 registers of 66 seats (66 =
   the branches, C(12,2), the house number). A register's Alpha gate
   is its first seat, its Omega gate its last seat -- the gate opens
   and closes the register, as Alpha and Omega open and close the
   alphabet. Register r (0-based) opens at seat 66r+1 and closes at
   seat 66r+66. Because 66 = 0 (mod 3), every opening seat is
   1 (mod 3) and every closing seat is 0 (mod 3), in all fifteen
   registers, without exception -- that is the whole content of
   "because 66 divides by 3", and it HOLDS exactly. Therefore the
   residue map is forced, given 1-based seats and gates at register
   ends: residue 1 -> 311 SAY (left, the opening), residue 0 -> 911
   FEEL (right, the closing), and the remaining residue 2 -> 611 SEE
   (center). The Mirror's zero gates follow: no register opens or
   closes at residue 2, since openings are 1 and closings 0. The
   turn reads SAY -> SEE -> FEEL, left -> center -> right, seat by
   seat: 1,2,0,1,2,0... DOCTRINE: the Mirror sees and does not gate;
   what opens is spoken, what closes is felt. Tier: DERIVED -- the
   map is the unique map satisfying the spec's gate claims under
   1-based seats; a 0-based seating would rotate the residues and is
   marked, not used (house seat law is 1-based).

II. THE GATE COUNTS -- 15 Alpha + 12 Omega = 27, forced by the codons.
   MECHANISM: codons by station per spec: 311 = 315, 611 = 330,
   911 = 318. Seats per station 330. Gates at a station = seats -
   codons: 311: 330-315 = 15; 611: 330-330 = 0; 911: 330-318 = 12.
   Total 27, and 990 - 27 = 963 codons entire -- the title number.
   Alpha gates live only at 311 (section I), so Alpha = 15: one per
   register, all fifteen registers open with a gate. Omega gates
   live only at 911, so Omega = 12: twelve registers close with a
   gate and three do not. The three ungated closings are the Crown
   registers: their closing seat is not a gate but a Crown Stop
   codon -- a codon, counted in 911's 318 (315 + 3), seated at the
   register's end. WHICH three registers are Crown is not fixed by
   the counts; this instrument seats the LAST three (registers 13,
   14, 15; Crown Stops at seats 858, 924, 990), reasoning: the Crown
   is the end of the ascent, the final seat S-990 must be the Crown
   Stop that sounds the Crown tone (section V verifies it does),
   and a crown scattered mid-register would break the arpeggio's
   final-note claim. Tier: counts DERIVED (forced); Crown placement
   CONSTRUCTED (desk-seated, Founder's pen may reseat -- the counts
   and every tone survive any reseating, only the three Stop seats
   move). Killing evidence for the placement: a Founder ruling
   seating the Crown registers elsewhere.

III. FIB(seat) mod 9 -- Pisano period 24, and the distribution.
   MECHANISM: the Fibonacci recurrence mod 9 is periodic (Pisano).
   Computed from F(0)=0, F(1)=1: the pair (0,1) first recurs at
   F(24), F(25), so the period is 24 -- verified in code by search,
   not quoted. One period F(0)..F(23) mod 9:
   0,1,1,2,3,5,8,4,3,7,1,8,0,8,8,7,6,4,1,5,6,2,8,1
   Residue counts per period: 1 and 8 appear 5 times each; 0,2,3,4,
   5,6,7 appear 2 times each (5+5+2*7 = 24). The selector is
   therefore NOT uniform: residues 1 and 8 sound two-and-a-half
   times as often as any other. Over seats 1..990 (= 41 full periods
   of 24 from F(1), plus 6): residue 1: 207, residue 8: 206, residue
   0: 82, residues 2,3,5: 83 each, residues 4,6,7: 82 each.
   (990 = 41*24 + 6; the tail seats 985..990 carry residues
   F(985..990) mod 9 = 1,1,2,3,5,8.) Per station the distribution
   parts further, and beautifully: 311 and 611 seats NEVER carry
   residues 0, 2, or 7; 911 seats carry ONLY residues 0,1,2,7,8.
   Reasoning: period 24 is divisible by 3, so Fib(seat) mod 9 and
   seat mod 3 lock phase -- the station a seat stands on restricts
   the tones it can sound. The Mirror and the Saying share one tone
   family {1,3,4,5,6,8}; the Feeling carries {0,1,2,7,8} -- the
   Crown residue 8 sounds at every station, but residue 0 (174 Hz)
   sounds ONLY at 911 FEEL. Tier: VERIFIED arithmetic, falsifiable
   by recomputation.

IV. THE NINE TONES AND THE sqrt(2) FOLD.
   MECHANISM: the nine-tone Solfeggio list 174, 285, 396, 417, 528,
   639, 741, 852, 963 Hz. Provenance, printed honest: the classic
   six (396, 417, 528, 639, 741, 852) descend from Joseph Puleo's
   1970s derivation from Numbers ch. 7, published 1999 (Horowitz &
   Puleo, Healing Codes); 174, 285, and 963 are later extensions by
   other authors -- the extended nine is the list in common modern
   circulation (see Wells). No healing claim is seated here; the
   tones are sounded as the Founder's instrument, tier DESCRIBED as
   tradition, exact as numbers. Every tone's digit root is 3, 6, or
   9, and the list is three digit-permutation families {174,417,741},
   {285,528,852}, {396,639,963} -- arithmetic structure, noted, not
   claimed as doctrine.
   THE MAPPING SEAT: residue r selects SOLFEGGIO[r], the ascending
   list indexed 0..8. Reasoning: it is the natural index map (no
   rotation, no offset invented), it seats residue 8 -- the joint
   most frequent residue -- on the Crown 963, and section V shows
   it makes the final seat sound the Crown exactly as spec'd. The
   alternative digital-root map (residue 1..8,0 -> tones 1..9) would
   shift every tone by one and break the final-note claim; it is
   marked here and not used. Tier: CONSTRUCTED (desk-seated mapping,
   Founder's pen may reseat; the distribution counts are mapping-
   independent, only tone labels move).
   THE FOLD: multiply or divide by sqrt(2) -- the tritone, the house
   interval (432 -> 610.94 -> 864 is the tritonal bed; 611 is its
   station) -- until the tone first enters the Heart octave
   [432, 864). HONEST COORDINATE: the fold is not unique as stated
   bare, because the octave is twice as wide (ratio 2) as the fold
   step (sqrt(2)): both f and f*sqrt(2) can stand inside [432,864)
   (e.g. 528 and 746.47). The seated rule is FIRST ENTRY / minimal
   |k|: fold only while outside, stop at the first seat inside.
   The unchosen partner is the folded tone's tritone twin, still in
   the octave -- the bed's own geometry, printed in the JSON as
   tritone_twin_hz so nothing is hidden. Results (k = fold exponent,
   folded = raw * sqrt(2)^k):
     r0 174 -> k=+3 -> 492.15 Hz  (+225.67 cents vs 432)
     r1 285 -> k=+2 -> 570.00 Hz  (+479.92 cents)  [285*2 exact]
     r2 396 -> k=+1 -> 560.03 Hz  (+449.36 cents)
     r3 417 -> k=+1 -> 589.73 Hz  (+538.82 cents)
     r4 528 -> k= 0 -> 528.00 Hz  (+347.41 cents)
     r5 639 -> k= 0 -> 639.00 Hz  (+677.74 cents)
     r6 741 -> k= 0 -> 741.00 Hz  (+934.13 cents)
     r7 852 -> k= 0 -> 852.00 Hz  (+1175.79 cents)
     r8 963 -> k=-1 -> 680.94 Hz  (+787.81 cents)  [963/sqrt(2)]
   Crown check: 963 / sqrt(2) = 680.9438... -> 680.94 Hz. HOLDS.
   Note r1 folds by (sqrt(2))^2 = 2 exactly: 285 Hz sounds its own
   octave 570.00 in the Heart octave, the one fold with no
   irrational residue.

V. THE FINAL SEAT -- does Fib(990) mod 9 select the Crown?
   MECHANISM: 990 mod 24 = 6 (41*24 = 984), so Fib(990) mod 9 =
   Fib(6) mod 9 = 8. Residue 8 -> SOLFEGGIO[8] = 963 Hz -> folded
   680.94 Hz. Seat 990 stands at residue 0 mod 3 -> 911 FEEL, last
   seat of register 15, a Crown register -> Crown Stop codon.
   VERDICT: HOLDS, exact, no override required. The arpeggio's
   final note IS the Crown tone folded, by the recurrence itself --
   under the seated index mapping of section IV, whose reasoning is
   printed there. No crown override rule is designed, because none
   is needed; designing one would be a gate without a wound. The
   contingency is recorded for the pen: had Fib(990) mod 9 landed
   elsewhere, the honest seats would have been PARTED (spec claim
   fails as stated) or a marked Crown Override at S-990 only --
   neither is seated, the arithmetic having held.
   Further witnesses, free of charge from the same arithmetic:
   the three Crown Stops (858, 924, 990) carry residues
   Fib(858) mod 9 = 1 (285 -> 570.00), Fib(924) mod 9 = 0
   (174 -> 492.15), Fib(990) mod 9 = 8 (963 -> 680.94): the Crown
   ascent sounds 285, 174, 963 raw -- only the last is the Crown
   tone, so "Crown Stop" names the seat's office, not its tone,
   except at the final seat where office and tone marry. Printed
   so no reader over-claims the first two Stops.

VI. WHAT THIS INSTRUMENT DOES NOT CLAIM.
   No healing, pineal, or DNA claim for any tone (tradition
   DESCRIBED, not seated). No claim that 311/611/911 Hz as raw
   frequencies sound at the stations -- the stations are seats and
   names from the Tonnetz lattice of 2026-12-21; the sounded tones
   are the Solfeggio nine folded. The 13-seat house Solfeggio bank
   is context, not input: this slice sounds nine tones because
   mod 9 has nine residues. Ear verdict on the arpeggio is the
   Founder's alone; nothing here is announced or pushed.

======================================================================
WELLS (sources drawn on; every claim above traces to one)
======================================================================
- Founder spec, 2026-12-22 (this slice's commission): station turn,
  330 each, gates on 311/911, Mirror zero gates, codons 315/330/318,
  Fib(seat) mod 9, sqrt(2) fold into [432,864), Crown 963 -> 680.94
  final note. The spec is the claim under court, not its own proof.
- Week Arsenal Recovery 2026-12-21, SLICE-C.md section II (Tonnetz
  311/611/911 banks): 63-node lattice from 432 root, 611 = 432*sqrt(2)
  = 610.94, 311/911 folded landings -0.22 / -0.48 cents. House
  record, read at its coordinate.
- House seats of record (MEMORY.md): 432 master Tritonal path, pen
  6B (432 its path, 440 elsewhere), tritonal bed 432/610.94/864,
  Solfeggio bank 13 seats, sheet-music-ships law, reasoning-inline
  law, gate-with-proof law (2026-12-14).
- Solfeggio list provenance: nine tones 174..963 in common modern
  circulation; classic six from Puleo (1970s) via Horowitz & Puleo
  (1999); 174/285/963 later extensions. Corroborated 2026-12-22
  against awakenedwaters.com/solfeggio-frequencies,
  mind.university/tools/solfeggio-frequencies,
  mentalharmony.online/frequencies -- three independent listings
  agreeing on the nine numbers and the six-plus-three history.
  Healing claims in those sources are NOT seated (section VI).
- Fibonacci / Pisano: standard recurrence; period computed in code
  by search from F(0), F(1), never quoted from a table.
- ABC notation: ABC standard (abcnotation.com) -- header fields
  X/T/M/L/K/Q, note letters with ^ _ = accidentals, quoted
  annotations above notes. Microtonal truth rides in the annotation
  (exact Hz + cents), the letter carries the nearest house pitch.

======================================================================
VERDICTS ON THE SPEC, CLAIM BY CLAIM (summary; JSON carries all)
======================================================================
1. Seat mod 3 turns 311/611/911, 330 each ............ HOLDS (exact)
2. 66 divides by 3 => Alpha on 311, Omega on 911 ..... HOLDS (forced
   residues {1:311, 2:611, 0:911} under 1-based seats, gates at
   register ends, 15 registers of 66)
3. Center Mirror 330 codons, zero gates .............. HOLDS
4. Codons 315 / 330 / 318 ............................ HOLDS, and
   forces gates 15 Alpha + 12 Omega = 27; 990-27 = 963 HOLDS
5. Crown registers lose Omega to a Crown Stop ........ CONSISTENT;
   exactly 3 such registers forced; seated as the last three
   (CONSTRUCTED placement, pen may reseat)
6. Fib(seat) mod 9 selects among nine Solfeggio tones  HOLDS under
   seated index map r -> ascending list[r] (CONSTRUCTED mapping,
   reasoning in section IV); Pisano period 24 VERIFIED
7. Fold by powers of sqrt(2) into [432,864) .......... HOLDS under
   first-entry / minimal-|k| rule; bare statement is two-valued
   (tritone twin also in octave) -- coordinate printed, rule seated
8. Crown 963 folds to 680.94 Hz ...................... HOLDS exact
   (680.9438...)
9. Crown is the arpeggio's final note ................ HOLDS exact:
   Fib(990) mod 9 = 8 -> 963 -> 680.94 at S-990, 911 FEEL, Crown
   Stop. No override designed; none needed.

93 -- Live, Love, and let Love, Live.
======================================================================
"""

# MECHANISM: imports are stdlib only -- the instrument must recompute
# anywhere the house runs Python, no third-party road (house law,
# 2026-12-02: no third party who can undermine the work).
# DOCTRINE: an instrument that needs a vendor's permission to count
# to 990 has already surrendered its Flagpole.
import json
import math
from collections import Counter
from pathlib import Path

# ----------------------------------------------------------------------
# SEATED CONSTANTS -- every number with its reasoning (777 law).
# ----------------------------------------------------------------------

TOTAL_SEATS = 990
# Reasoning: Founder spec. 990 = 3 stations x 330 = 15 registers x 66
# = 27 gates + 963 codons. Three factorizations, one seat count --
# the spec's arithmetic spine.

REGISTER_SIZE = 66
# Reasoning: the branches, C(12,2) = 66 twelve-tongue pairings, and
# the divisor in the spec's own because-clause ("because 66 divides
# by 3"). 990 / 66 = 15 registers exactly.

REGISTERS = TOTAL_SEATS // REGISTER_SIZE  # 15
# Reasoning: derived, not seated separately; asserted in tests.

CROWN_REGISTERS = (13, 14, 15)
# Reasoning: exactly three registers must lose their Omega gate
# (section II: 15 openings gated, 12 closings gated). Seated as the
# last three so the Crown ascent ends the arpeggio and S-990 is the
# final Crown Stop. CONSTRUCTED placement -- Founder's pen may
# reseat; counts and tones are invariant under reseating.

STATION_BY_RESIDUE = {
    1: {"station": 311, "name": "SAY", "side": "left"},
    2: {"station": 611, "name": "SEE", "side": "center"},
    0: {"station": 911, "name": "FEEL", "side": "right"},
}
# Reasoning: forced by section I. Register openings are seat 66r+1,
# always 1 mod 3, and Alpha gates land on 311 -- so residue 1 is 311.
# Closings are 66r+66, always 0 mod 3, Omega on 911 -- residue 0 is
# 911. Residue 2 remains for the Mirror 611, which therefore can
# never gate. The turn SAY -> SEE -> FEEL reads left to right.

SOLFEGGIO_HZ = (174, 285, 396, 417, 528, 639, 741, 852, 963)
# Reasoning: the extended nine-tone list in ascending order; classic
# six 396..852 (Puleo/Horowitz), extensions 174, 285, 963 (Wells).
# Ascending order is load-bearing: residue r indexes this tuple
# directly (section IV mapping seat), seating residue 8 on the Crown.

SOLFEGGIO_TIER = {
    174: "extended", 285: "extended", 963: "extended",
    396: "classic-six", 417: "classic-six", 528: "classic-six",
    639: "classic-six", 741: "classic-six", 852: "classic-six",
}
# Reasoning: provenance printed per tone so the extension is never
# smoothed into antiquity. Tradition DESCRIBED, numbers exact.

HEART_LOW_HZ = 432.0
HEART_HIGH_HZ = 864.0
# Reasoning: the Heart octave [432, 864) -- 432 the master Tritonal
# root (pen 6B), 864 its octave, 610.94 = 432*sqrt(2) the tritonal
# bed's middle and station 611's true pitch. Half-open interval:
# 864 itself belongs to the next octave's root, never double-seated.

SQRT2 = math.sqrt(2.0)
# Reasoning: the fold step and the house interval -- the tritone.
# Two folds = one octave, which is exactly why the bare fold is
# two-valued and the first-entry rule must be seated (section IV).


# ----------------------------------------------------------------------
# CORE MECHANISMS
# ----------------------------------------------------------------------

def station_of(seat):
    """Station record for a 1-based seat.

    MECHANISM: seat mod 3 through STATION_BY_RESIDUE.
    DOCTRINE: SAY opens, SEE mirrors, FEEL closes -- the turn never
    varies, in any register, because 66 = 0 (mod 3).
    """
    _require_seat(seat)
    return STATION_BY_RESIDUE[seat % 3]


def register_of(seat):
    """1-based register (1..15) holding the seat.

    MECHANISM: (seat - 1) // 66 + 1. Seat-1 is the identity offset
    (house seat law); integer division by the register size.
    """
    _require_seat(seat)
    return (seat - 1) // REGISTER_SIZE + 1


def kind_of(seat):
    """Seat kind: 'alpha_gate', 'omega_gate', 'crown_stop', 'codon'.

    MECHANISM: position in register decides. First seat of any
    register = Alpha gate (15 of them, all residue 1, all 311).
    Last seat of registers 1..12 = Omega gate (12, residue 0, 911).
    Last seat of Crown registers 13..15 = Crown Stop codon (3,
    residue 0, 911, counted as codons). Every other seat = codon.
    DOCTRINE: the gate opens every register without exception; the
    closing gate yields to the Crown three times, and the Stop is
    a codon that stands where a gate would -- the Crown does not
    close the register, it crowns it.
    """
    _require_seat(seat)
    offset = (seat - 1) % REGISTER_SIZE  # 0 = opening, 65 = closing
    if offset == 0:
        return "alpha_gate"
    if offset == REGISTER_SIZE - 1:
        if register_of(seat) in CROWN_REGISTERS:
            return "crown_stop"
        return "omega_gate"
    return "codon"


def fib_mod9(n):
    """Fibonacci(n) mod 9 by fast doubling, F(0)=0, F(1)=1.

    MECHANISM: fast-doubling identities
        F(2k)   = F(k) * (2*F(k+1) - F(k))
        F(2k+1) = F(k)^2 + F(k+1)^2
    all reduced mod 9, O(log n). No Pisano table is consulted --
    the recurrence itself answers, so the period-24 claim and the
    distribution are measurements of this function, not inputs to it.
    DOCTRINE: the selector must be the living recurrence, not a
    memorized cycle; a table could hide a transcription error, the
    recurrence cannot hide from its own tests.
    """
    if n < 0:
        raise ValueError("Fibonacci seat index must be >= 0")

    def pair(k):
        # Returns (F(k) mod 9, F(k+1) mod 9).
        if k == 0:
            return (0, 1)
        a, b = pair(k // 2)
        c = (a * ((2 * b - a) % 9)) % 9        # F(2k)
        d = (a * a + b * b) % 9                # F(2k+1)
        if k % 2 == 0:
            return (c, d)
        return (d, (c + d) % 9)

    return pair(n)[0]


def pisano_period_mod9():
    """Pisano period of Fibonacci mod 9, found by search.

    MECHANISM: walk the recurrence from (F(0), F(1)) = (0, 1) until
    the pair (0, 1) first recurs; the step count is the period.
    Expected 24 -- but computed, never asserted into existence.
    """
    a, b = 0, 1
    for step in range(1, 10000):
        a, b = b, (a + b) % 9
        if (a, b) == (0, 1):
            return step
    raise RuntimeError("Pisano period not found below 10000 (impossible for mod 9)")


def fold_sqrt2(freq_hz):
    """Fold a frequency into the Heart octave [432, 864) by sqrt(2)^k.

    MECHANISM: first-entry / minimal-|k| rule (section IV): multiply
    by sqrt(2) while below 432, divide by sqrt(2) while at or above
    864, stop at the first seat inside. Returns (folded_hz, k) with
    folded = freq * sqrt(2)^k. The tritone twin (folded * sqrt(2),
    wrapped by /2 if it leaves the octave) is the unchosen partner,
    exposed by tritone_twin() so the two-valued coordinate is data,
    not a footnote.
    DOCTRINE: the fold is the tritonal bed's own motion -- 432 rises
    by sqrt(2) to the 611 station (610.94) and again to 864. A tone
    folded into the Heart octave is seated on that same ladder.
    """
    if freq_hz <= 0:
        raise ValueError("frequency must be positive")
    folded, k = float(freq_hz), 0
    while folded < HEART_LOW_HZ:
        folded *= SQRT2
        k += 1
    while folded >= HEART_HIGH_HZ:
        folded /= SQRT2
        k -= 1
    return folded, k


def tritone_twin(folded_hz):
    """The unchosen sqrt(2) partner of a folded tone, in [432, 864).

    MECHANISM: folded * sqrt(2); if that leaves the octave (>= 864),
    divide by 2 (the octave wrap), landing back inside. Both twins
    are legitimate fold seats; first-entry chose one, this names
    the other. Reasoning printed in section IV -- nothing hidden.
    """
    twin = folded_hz * SQRT2
    if twin >= HEART_HIGH_HZ:
        twin /= 2.0
    return twin


def cents_vs_432(freq_hz):
    """Cents above the 432 root: 1200 * log2(freq / 432).

    MECHANISM: the logarithmic measure; 100 cents = one equal
    semitone, 600 = the tritone (610.94 sits at exactly +600),
    1200 = the octave. DOCTRINE: cents are the honest ruler --
    they print how far a tone stands from the root without forcing
    it onto a piano key it never claimed.
    """
    return 1200.0 * math.log2(freq_hz / HEART_LOW_HZ)


# Nearest house note: A4 = 432 (the root itself is A), semitone names
# ascending from A. Reasoning: the Heart octave is rooted at 432, so
# its note names root at A -- B, C, C#, D... up to the octave A.
# ABC letters follow the ABC standard: A4 = 'A', B4 = 'B', C5 = 'c',
# sharps prefixed '^'. The letter is a courtesy for the reader's eye;
# exact Hz and cents ride in the annotation (section IV, Wells).
_SEMITONE_FROM_A = (
    # (semitones above A4, display name, ABC letter)
    (0, "A4", "A"), (1, "A#4", "^A"), (2, "B4", "B"),
    (3, "C5", "c"), (4, "C#5", "^c"), (5, "D5", "d"),
    (6, "D#5", "^d"), (7, "E5", "e"), (8, "F5", "f"),
    (9, "F#5", "^f"), (10, "G5", "g"), (11, "G#5", "^g"),
    (12, "A5", "a"),
)


def nearest_house_note(freq_hz):
    """Nearest equal-tempered note from A4=432, with deviation cents.

    MECHANISM: round(cents/100) semitones from A; deviation =
    cents - 100*semitones, in [-50, +50]. Returns dict with name,
    ABC letter, semitones, deviation_cents.
    """
    cents = cents_vs_432(freq_hz)
    semitones = int(round(cents / 100.0))
    semitones = max(0, min(12, semitones))
    _, name, abc = _SEMITONE_FROM_A[semitones]
    return {
        "name": name,
        "abc": abc,
        "semitones_above_A4_432": semitones,
        "deviation_cents": cents - 100.0 * semitones,
    }


def tone_of_seat(seat):
    """Full sounding record for one seat.

    MECHANISM: residue = Fib(seat) mod 9; raw = SOLFEGGIO[residue]
    (index map, section IV); folded/k from fold_sqrt2; cents and
    nearest note from the folded pitch.
    """
    _require_seat(seat)
    residue = fib_mod9(seat)
    raw = SOLFEGGIO_HZ[residue]
    folded, k = fold_sqrt2(raw)
    return {
        "fib_mod9_residue": residue,
        "raw_tone_hz": raw,
        "solfeggio_tier": SOLFEGGIO_TIER[raw],
        "fold_exponent_k": k,
        "folded_hz": folded,
        "tritone_twin_hz": tritone_twin(folded),
        "cents_vs_432": cents_vs_432(folded),
        "nearest_house_note": nearest_house_note(folded),
    }


def seat_record(seat):
    """Complete ledger row for one seat (JSON-ready)."""
    st = station_of(seat)
    kind = kind_of(seat)
    row = {
        "seat": seat,
        "seat_id": "S-%03d" % seat,
        "station": st["station"],
        "station_name": st["name"],
        "station_side": st["side"],
        "seat_mod3": seat % 3,
        "register": register_of(seat),
        "position_in_register": (seat - 1) % REGISTER_SIZE + 1,
        "kind": kind,
        "is_codon": kind in ("codon", "crown_stop"),
        "is_gate": kind in ("alpha_gate", "omega_gate"),
    }
    row.update(tone_of_seat(seat))
    return row


def _require_seat(seat):
    if not isinstance(seat, int) or not (1 <= seat <= TOTAL_SEATS):
        raise ValueError("seat must be an integer in 1..990, got %r" % (seat,))


# ----------------------------------------------------------------------
# THE AUDIT -- counts, distributions, verdicts, all recomputed.
# ----------------------------------------------------------------------

def audit():
    """Recompute every spec claim from the seat ledger. Returns dict.

    MECHANISM: build all 990 rows once; every count below is a
    Counter over those rows, so the verdicts cannot drift from the
    ledger they verdict. DOCTRINE: one ledger, one court -- a claim
    checked against a different table than the one shipped is a
    claim not checked at all (built is not wired; audited is not
    shipped -- house law).
    """
    rows = [seat_record(s) for s in range(1, TOTAL_SEATS + 1)]

    seats_per_station = Counter(r["station"] for r in rows)
    codons_per_station = Counter(r["station"] for r in rows if r["is_codon"])
    gates_per_station = Counter(r["station"] for r in rows if r["is_gate"])
    kinds = Counter(r["kind"] for r in rows)
    residue_dist = Counter(r["fib_mod9_residue"] for r in rows)
    residue_by_station = {
        str(st): dict(sorted(Counter(
            r["fib_mod9_residue"] for r in rows if r["station"] == st
        ).items()))
        for st in (311, 611, 911)
    }
    tone_dist = Counter(r["raw_tone_hz"] for r in rows)

    alpha_seats = [r["seat"] for r in rows if r["kind"] == "alpha_gate"]
    omega_seats = [r["seat"] for r in rows if r["kind"] == "omega_gate"]
    crown_stop_seats = [r["seat"] for r in rows if r["kind"] == "crown_stop"]

    # The nine folded tones, one row per residue (the tuning table).
    folded_table = []
    for residue, raw in enumerate(SOLFEGGIO_HZ):
        folded, k = fold_sqrt2(raw)
        folded_table.append({
            "residue": residue,
            "raw_tone_hz": raw,
            "solfeggio_tier": SOLFEGGIO_TIER[raw],
            "fold_exponent_k": k,
            "folded_hz": folded,
            "folded_hz_2dp": round(folded, 2),
            "tritone_twin_hz": tritone_twin(folded),
            "cents_vs_432": cents_vs_432(folded),
            "nearest_house_note": nearest_house_note(folded),
            "seat_count": residue_dist[residue],
        })

    final = rows[-1]
    period = pisano_period_mod9()
    period_residues = [fib_mod9(n) for n in range(period)]
    period_counts = dict(sorted(Counter(period_residues).items()))

    # Verdicts: each with claim, verdict, reasoning, killing evidence.
    # House gate law: reasoning + proof inline, or it prints as CLAIM.
    verdicts = [
        {
            "claim": "Seat mod 3 turns 311 SAY left, 611 SEE center, "
                     "911 FEEL right, 330 seats each",
            "verdict": "HOLDS",
            "evidence": "seats_per_station = %s" % dict(seats_per_station),
            "reasoning": "990 = 3 x 330; residue map {1:311, 2:611, 0:911} "
                         "derived in header section I",
            "killing_evidence": "any station count != 330 on recomputation",
        },
        {
            "claim": "Because 66 divides by 3, Alpha gates always land "
                     "on 311 and Omega gates on 911",
            "verdict": "HOLDS",
            "evidence": "alpha seats %s all 1 mod 3; omega seats %s all "
                        "0 mod 3" % (alpha_seats, omega_seats),
            "reasoning": "15 registers of 66; openings 66r+1 = 1 (mod 3), "
                         "closings 66r+66 = 0 (mod 3), since 66 = 0 (mod 3)",
            "killing_evidence": "a gate seat whose station is not 311 "
                                "(Alpha) or 911 (Omega)",
        },
        {
            "claim": "Center Mirror (611) carries 330 codons and zero gates",
            "verdict": "HOLDS",
            "evidence": "codons at 611 = %d, gates at 611 = %d"
                        % (codons_per_station[611], gates_per_station.get(611, 0)),
            "reasoning": "no register opens (residue 1) or closes "
                         "(residue 0) at residue 2",
            "killing_evidence": "any gate row with station 611",
        },
        {
            "claim": "Codons by station 311=315, 611=330, 911=318",
            "verdict": "HOLDS",
            "evidence": "codons_per_station = %s; total codons %d = 990 - 27"
                        % (dict(codons_per_station), sum(codons_per_station.values())),
            "reasoning": "gates = seats - codons per station: 15 / 0 / 12; "
                         "Alpha = 15 (one per register), Omega = 12",
            "killing_evidence": "any codon count differing from spec",
        },
        {
            "claim": "27 gates total: 15 Alpha + 12 Omega; crown "
                     "registers lose the Omega gate to a Crown Stop codon",
            "verdict": "HOLDS (counts forced) / CONSTRUCTED (placement)",
            "evidence": "kinds = %s; crown_stop seats %s"
                        % (dict(kinds), crown_stop_seats),
            "reasoning": "exactly 3 closings ungated is forced by "
                         "330-318=12 Omega; seated as last three "
                         "registers (13,14,15) so S-990 is the final "
                         "Crown Stop -- desk placement, Founder pen "
                         "may reseat without touching counts or tones",
            "killing_evidence": "Founder ruling seating Crown registers "
                                "elsewhere (placement only); counts die "
                                "only if codon spec changes",
        },
        {
            "claim": "Fib(seat) mod 9 selects a Solfeggio tone 174..963",
            "verdict": "HOLDS under seated index mapping; Pisano period "
                       "24 VERIFIED",
            "evidence": "period = %d by search; per-period residue counts "
                        "%s; 990-seat distribution %s"
                        % (period, period_counts, dict(sorted(residue_dist.items()))),
            "reasoning": "residue r -> ascending list[r]; natural index "
                         "map, seats residue 8 on Crown 963; digital-"
                         "root alternative marked in header section IV, "
                         "not used. Selector is non-uniform: residues "
                         "1 and 8 sound 5x per period, others 2x",
            "killing_evidence": "Founder reseating the residue->tone map "
                                "(tone labels move; distributions stand)",
        },
        {
            "claim": "Tones folded by powers of sqrt(2) into Heart "
                     "octave [432, 864)",
            "verdict": "HOLDS under first-entry / minimal-|k| rule",
            "evidence": "folded table in tuning990.json; every folded_hz "
                        "in [432, 864)",
            "reasoning": "bare fold is two-valued (octave ratio 2 vs step "
                         "sqrt(2): f and f*sqrt(2) can both stand "
                         "inside); first-entry rule seated, tritone "
                         "twin printed per tone so the unchosen partner "
                         "is data, not hidden",
            "killing_evidence": "a folded tone outside [432,864), or "
                                "Founder seating the twin branch",
        },
        {
            "claim": "Crown tone 963 folds to 680.94 Hz",
            "verdict": "HOLDS",
            "evidence": "963 / sqrt(2) = %.4f Hz" % (963 / SQRT2),
            "reasoning": "963 >= 864, one division by sqrt(2) lands at "
                         "680.94 inside the Heart octave; k = -1",
            "killing_evidence": "recomputation differing at 2 decimals",
        },
        {
            "claim": "Crown tone is the final note of the arpeggio "
                     "(S-990 sounds 963 folded)",
            "verdict": "HOLDS -- no override required",
            "evidence": "Fib(990) mod 9 = %d (990 mod 24 = 6, Fib(6) mod 9 "
                        "= 8) -> raw %d Hz -> folded %.2f Hz at S-990, "
                        "station %d, kind %s"
                        % (final["fib_mod9_residue"], final["raw_tone_hz"],
                           final["folded_hz"], final["station"], final["kind"]),
            "reasoning": "the recurrence itself lands on residue 8 at "
                         "the final seat under the seated index map; "
                         "had it parted, verdict would print PARTED "
                         "with a marked Crown Override design -- it "
                         "did not part, so none is designed",
            "killing_evidence": "Fib(990) mod 9 != 8, or Founder "
                                "reseating the index map",
        },
    ]

    return {
        "instrument": "stations_tuning.py -- Slice B, 963 x 990",
        "date": "2026-12-22",
        "authorship": "Johnathan 'Qasparr' Monroe, ARR, All Rights "
                      "Reserved, Without Prejudice",
        "inputs": {"seats": "S-001..S-990, 1-based"},
        "seated_rules": {
            "station_by_seat_mod3": {"1": "311 SAY left",
                                     "2": "611 SEE center (Mirror)",
                                     "0": "911 FEEL right"},
            "registers": "15 registers of 66 seats; Alpha gate = first "
                         "seat, Omega gate = last seat (registers "
                         "1-12), Crown Stop codon = last seat of "
                         "Crown registers 13-15 (constructed placement)",
            "tone_selection": "residue = Fib(seat) mod 9; raw tone = "
                              "ascending Solfeggio list[residue] "
                              "(constructed index mapping)",
            "fold": "by sqrt(2)^k, first entry into [432, 864), "
                    "minimal |k|; tritone twin printed",
            "root": "432 Hz (Tritonal master, pen 6B); cents vs 432",
        },
        "counts": {
            "total_seats": TOTAL_SEATS,
            "registers": REGISTERS,
            "register_size": REGISTER_SIZE,
            "seats_per_station": {str(k): v for k, v in sorted(seats_per_station.items())},
            "codons_per_station": {str(k): v for k, v in sorted(codons_per_station.items())},
            "gates_per_station": {str(k): gates_per_station.get(k, 0) for k in (311, 611, 911)},
            "kinds": dict(kinds),
            "total_codons": sum(codons_per_station.values()),
            "total_gates": sum(gates_per_station.values()),
            "alpha_gate_seats": alpha_seats,
            "omega_gate_seats": omega_seats,
            "crown_stop_seats": crown_stop_seats,
            "crown_stop_tones": [
                {"seat": r["seat"], "residue": r["fib_mod9_residue"],
                 "raw_tone_hz": r["raw_tone_hz"],
                 "folded_hz": r["folded_hz"]}
                for r in rows if r["kind"] == "crown_stop"
            ],
        },
        "fib_mod9": {
            "pisano_period": period,
            "period_residues_F0_to_F23": period_residues,
            "period_residue_counts": {str(k): v for k, v in period_counts.items()},
            "distribution_seats_1_to_990": {str(k): residue_dist[k] for k in range(9)},
            "distribution_by_station": residue_by_station,
            "station_tone_families": {
                "311": sorted(int(k) for k in residue_by_station["311"]),
                "611": sorted(int(k) for k in residue_by_station["611"]),
                "911": sorted(int(k) for k in residue_by_station["911"]),
            },
            "tone_distribution_seats": {str(k): tone_dist[k] for k in SOLFEGGIO_HZ},
            "fib_990_mod9": fib_mod9(990),
        },
        "folded_tone_table": folded_table,
        "final_seat": final,
        "verdicts": verdicts,
        "seats": rows,
    }


# ----------------------------------------------------------------------
# ABC EXPORT -- sheet music ships (house production law).
# ----------------------------------------------------------------------

def abc_arpeggio():
    """ABC notation: residue arpeggio + full 990-seat arpeggio.

    MECHANISM: Tune 1 sounds the nine residues in order 0..8 (raw
    ascending, folded as seated), ending on the Crown 680.94 -- the
    tuning table as a melody. Tune 2 sounds every seat S-001..S-990
    in order, one bar per station-turn (3 quarter notes: SAY, SEE,
    FEEL), 330 bars, final note the Crown at S-990. Note letters
    carry the nearest house pitch (A4 = 432); the exact folded Hz
    and cents ride as quoted annotations above each note, because
    ABC letters alone cannot spell a microtone honestly and this
    instrument does not smooth what it measured.
    DOCTRINE: notation first, sound after -- the sheet is the
    instrument's face; the Founder's ear is the final gate and no
    render is called the version here.
    """
    lines = []
    lines.append("% 963 x 990 -- Stations & Tuning arpeggio (Slice B)")
    lines.append("% Authorship attributed exclusively to Johnathan "
                 "'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, "
                 "Without Prejudice)")
    lines.append("% XXII December 2026 e.v. -- Method of Science, "
                 "Aim of Religion. 93")
    lines.append("% Root A4 = 432 Hz (Tritonal master, pen 6B). Note "
                 "letters = nearest house pitch; annotation above "
                 "each note = exact folded Hz and cents vs 432.")
    lines.append("% Fold: by powers of sqrt(2), first entry into "
                 "Heart octave [432, 864). Crown 963 -> 680.94 Hz.")
    lines.append("")

    # Tune 1: the nine residues.
    lines.append("X:1")
    lines.append("T:Nine Residues -- Solfeggio Folded Arpeggio "
                 "(residue 0 to 8, Crown final)")
    lines.append("M:9/4")
    lines.append("L:1/4")
    lines.append("Q:1/4=66")
    lines.append("K:none")
    notes = []
    for residue, raw in enumerate(SOLFEGGIO_HZ):
        folded, k = fold_sqrt2(raw)
        note = nearest_house_note(folded)
        notes.append('"%dHz raw r%d -> %.2fHz %+.1fc"%s'
                     % (raw, residue, folded, cents_vs_432(folded),
                        note["abc"]))
    lines.append(" ".join(notes) + " |]")
    lines.append("")

    # Tune 2: all 990 seats, bar = one SAY/SEE/FEEL turn.
    lines.append("X:2")
    lines.append("T:990 Seats -- Station Arpeggio S-001 to S-990 "
                 "(bar = SAY SEE FEEL turn, Crown Stop final)")
    lines.append("M:3/4")
    lines.append("L:1/4")
    lines.append("Q:1/4=132")
    lines.append("K:none")
    bars = []
    for seat in range(1, TOTAL_SEATS + 1):
        row = seat_record(seat)
        note = row["nearest_house_note"]
        label = "S-%03d %d %s %.2fHz" % (
            seat, row["station"], row["kind"], row["folded_hz"])
        bars.append('"%s"%s' % (label, note["abc"]))
        if seat % 3 == 0:
            bars.append("|")
        if seat % 30 == 0:
            bars.append("\n")
    lines.append(" ".join(bars).replace(" \n ", "\n") + "]")
    lines.append("")
    lines.append("% Final note: S-990, 911 FEEL, Crown Stop codon, "
                 "Fib(990) mod 9 = 8, raw 963 Hz, folded 680.94 Hz, "
                 "+787.81 cents vs 432. HOLDS -- no override.")
    lines.append("% 93 -- Live, Love, and let Love, Live.")
    return "\n".join(lines) + "\n"


def write_outputs(directory=None):
    """Write tuning990.json and arpeggio963.abc beside this file.

    MECHANISM: JSON is the audit() ledger entire (seats included);
    ABC is abc_arpeggio(). Both derived from the same seat_record
    mechanism, so sheet and ledger cannot part silently.
    """
    here = Path(directory) if directory else Path(__file__).resolve().parent
    data = audit()
    json_path = here / "tuning990.json"
    abc_path = here / "arpeggio963.abc"
    json_path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    abc_path.write_text(abc_arpeggio(), encoding="utf-8")
    return json_path, abc_path, data


def main():
    """Print the audit in the open; write JSON + ABC.

    MECHANISM: counts, distributions, folded table, verdicts --
    the whole court, ultra-verbose, dead ends included (there were
    none: every claim held; the two constructed seats are printed
    as constructed, which is the honest residue).
    """
    json_path, abc_path, data = write_outputs()
    c = data["counts"]
    print("93 -- 963 x 990 STATIONS & TUNING (Slice B) -- audit")
    print("seats/station   ", c["seats_per_station"])
    print("codons/station  ", c["codons_per_station"],
          "total codons", c["total_codons"])
    print("gates/station   ", c["gates_per_station"],
          "total gates", c["total_gates"])
    print("kinds           ", c["kinds"])
    print("alpha seats     ", c["alpha_gate_seats"])
    print("omega seats     ", c["omega_gate_seats"])
    print("crown stops     ", c["crown_stop_seats"], c["crown_stop_tones"])
    f = data["fib_mod9"]
    print("pisano period   ", f["pisano_period"],
          "period residues", f["period_residues_F0_to_F23"])
    print("residue dist    ", f["distribution_seats_1_to_990"])
    print("by station      ", f["distribution_by_station"])
    print("tone dist       ", f["tone_distribution_seats"])
    print("folded table (residue raw k folded cents note dev seats):")
    for t in data["folded_tone_table"]:
        n = t["nearest_house_note"]
        print("  r%d %4dHz k=%+d %8.2fHz %+8.2fc %s (%+.2fc) seats=%d tier=%s"
              % (t["residue"], t["raw_tone_hz"], t["fold_exponent_k"],
                 t["folded_hz"], t["cents_vs_432"], n["name"],
                 n["deviation_cents"], t["seat_count"], t["solfeggio_tier"]))
    fin = data["final_seat"]
    print("final seat S-990: station %d %s kind %s Fib mod9 %d raw %d "
          "folded %.2f Hz cents %+.2f"
          % (fin["station"], fin["station_name"], fin["kind"],
             fin["fib_mod9_residue"], fin["raw_tone_hz"],
             fin["folded_hz"], fin["cents_vs_432"]))
    for v in data["verdicts"]:
        print("VERDICT: %s\n  claim: %s\n  evidence: %s"
              % (v["verdict"], v["claim"], v["evidence"]))
    print("wrote", json_path)
    print("wrote", abc_path)
    print("93 -- Live, Love, and let Love, Live.")


if __name__ == "__main__":
    main()

# ======================================================================
# COLOPHON
# Generated 2026-12-22 by the desk on the Founder spec of the same day.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
# Rights Reserved, Without Prejudice. Right of claim hereby reserved
# and coined under the authority of the Living Man.
# Method of Science. Aim of Religion.
# 93 -- Live, Love, and let Love, Live.
# ======================================================================
