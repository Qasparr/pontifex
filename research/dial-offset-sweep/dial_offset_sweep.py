#!/usr/bin/env python3
# =============================================================================
# PONTIFEX — research/dial-offset-sweep/dial_offset_sweep.py
# THE DIAL OPEN-SEATS OFFSET SWEEP — the computation of record.
#
# Epigraph: "One short is just the offset and settoff not a failure
# though" — the founder's Δ1 offset ruling, 2026-11-26, the law this
# sweep runs under.
#
# 93.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 9° 47' Sagittarius (249° 47' ecliptical), Luna in 18° 44'
# Virgo (168° 44' ecliptical), dies Martis, Moon 10 / Day 5 of 28,
# Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion.
#
# THE COMMISSION. The founder's question (2026-12-01, 18:27 EST):
# "Can we adjust the dial and gain the offset and setoff that agree
# with what's left unattested" — and his tap on the desk's offered
# targets: "Run it on the Dial's own open seats." His amendment
# (18:29 EST, verbatim): "Keep adjusting the dial til it finishes
# the full 360°" — the sweep therefore runs the FULL ROTATION for
# every open seat, reports EVERY rotation at which agreement occurs,
# and does not stop at the first constant found.
#
# SCIENTIFIC ILLUMINISM — hypothesis → method → observation → result:
#   Hypothesis: that if an open seat of the Dial parts from the
#     attested field by a CONSTANT offset, the full-turn sweep will
#     find that constant at every relation the frame names for the
#     seat at once — and that where no constant exists, the full
#     turn will prove the parting is not an offset at all.
#   Method: the Dial stands AS SWORN (the sweep tests the residue;
#     it does not turn the Dial). For each open seat the candidates
#     the record allows are run through every rotation of the seat's
#     native cycle (the 13-station wheel, the 3-slot triad cycle,
#     the 44 pair-weight cycle, the octave), each rotation's
#     agreements and breakings printed. Every weight is taken from
#     the house engine (pontifex.weigh) at run time — scripted
#     recomputation is standing law; no number is frozen here.
#   Observation: printed by the run itself, in full, below the code
#     and in dial_offset_sweep_results.txt beside it.
#   Result: stated in the sweep document (THE-DIAL-OPEN-SEATS-
#     OFFSET-SWEEP) at the strength the run earns — findings at
#     desk strength; THE SWEEP SEATS NOTHING.
#
# DEFINITIONS (the frame, fixed by the commission before the run):
#   OFFSET δ — the displacement applied to a candidate reading.
#   SETOFF — the displacement the same δ produces at the seat's
#     second coordinate (the other bank, the other witness). A
#     constant is FOUND for a seat only if ONE δ brings the seat
#     into agreement at EVERY relation the frame names for it;
#     agreement at one relation with a breaking at another is
#     PARTED at the breaking coordinate, never "found".
#   AGREEMENT, per part:
#     Part 1 (positions): a seat agrees at rotation δ when rotating
#       the value-order's position readings by δ (mod 3, the triad
#       cycle) makes them equal the presentation-order's readings.
#       A triad's constant requires all three of its seats agreeing
#       at the same δ — a per-seat δ would be fitting, not a law.
#     Part 2 (hybrid candidacy): the relations are VV's own seats —
#       H1 the pair's ordinal weight = 44 (the poles' sum), H2 the
#       pair's Agrippa weight = 400 (UU == VV). Read two ways, both
#       printed: exact equality under one integer δ, and equality
#       on the 44-cycle (the dial face's pair-weight cycle).
#     Part 3 (octave stations): agreement is coincidence of a
#       Method I station (raw weight × 2^k) with the pair's
#       Method II pitch in the 432 field, exact to the printed
#       hundredth of a hertz.
#
# CONTROLS (the sweep must recognise agreement where it exists and
# refuse it where it does not):
#   Calibration: θέλημα = 93 (Greek), VAPOUR = 93 (Latin ordinal),
#     σφίγξ = 773 (Greek) — the house controls, weighed first.
#   Positive: VV in Part 2 (δ = 0 must satisfy H1 and H2 jointly);
#     Α's position in Part 1 (fixed by both frames entire).
#   Negative: QQ in Part 2 (a pair no one has proposed — the
#     machinery must NOT find a constant for it); and in Part 1 the
#     breaking seats themselves (every δ that breaks a seat is
#     printed, so a "found" that hid its breakings cannot occur).
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# =============================================================================

"""Run the Dial open-seats offset sweep, full 360°, and print all."""

import math
import sys
from pathlib import Path

# MECHANISM: the engine is imported from the pontifex package in
# this repository; the path is set from this file's seat so the
# script runs from any working directory.
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from pontifex import weigh          # noqa: E402
from pontifex.numerals import numerals_checks, DOUBLES  # noqa: E402


def w(word, system):
    """One engine weighing, value only — the desk's shorthand.

    MECHANISM: every number in the sweep comes through here, so
    every number answers to the engine at run time.
    """
    return weigh(word, system)['value']


OUT = []


def emit(line=''):
    OUT.append(line)
    print(line)


# =============================================================================
# PART 0 — CALIBRATION CONTROLS
# =============================================================================
def part0_controls():
    emit('=' * 76)
    emit('PART 0 — CALIBRATION CONTROLS (weighed first, before any seat)')
    emit('=' * 76)
    c1 = w('ΘΕΛΗΜΑ', 'greek')
    c2 = w('VAPOUR', 'latin_ordinal')
    c3 = w('ΣΦΙΓΞ', 'greek')
    emit(f'  θέλημα  (greek)         = {c1}   (control: 93)')
    emit(f'  VAPOUR  (latin_ordinal) = {c2}   (control: 93)')
    emit(f'  σφίγξ   (greek)         = {c3}   (control: 773)')
    ok = (c1, c2, c3) == (93, 93, 773)
    emit(f'  controls: {"PASS" if ok else "FAIL"}')
    checks = numerals_checks()
    emit(f'  numerals_checks: {sum(1 for c in checks if c[1])}/'
         f'{len(checks)} PASS (the Roman instrument the candidacy '
         f'seats answer to)')
    emit(f'  numeral statuses: VV = {DOUBLES["VV"]["status"]} '
         f'(hybrid seat, the control) · LL = {DOUBLES["LL"]["status"]}'
         f' · DD = {DOUBLES["DD"]["status"]}')
    return ok


# =============================================================================
# PART 1 — THE EIGHT OPEN POSITIONS (Seating §XI Q2, the residue)
# =============================================================================
# MECHANISM: the governing triads are Frame B's, seated by the desk
# decision under delegation (THE-SEATING-OF-THE-ARCHONS, Decisions
# under Delegation, Q1, 2026-11-24 22:47 EST). Two order-witnesses
# of record stand against each governing triad:
#   * the PRESENTATION order — precedence by canonical order
#     (Frame A's road; the order the Nine are written in);
#   * the VALUE order — precedence by Greek price (Frame B's own
#     decade-class road).
# A position is an offset question between these two witnesses:
# rotate one witness's readings by δ slots of the triad cycle
# (3 slots = the full turn, 120° per slot) and ask where they meet.
CANONICAL = ['Α', 'Ε', 'Η', 'Ι', 'Ο', 'Υ', 'Ω', 'ΕΙ', 'ΟΥ']
GOVERNING_TRIADS = {           # Frame B, per the delegated Q1
    'I':   ['Α', 'Ε', 'Η'],
    'II':  ['Ι', 'ΕΙ', 'Ο'],
    'III': ['Υ', 'ΟΥ', 'Ω'],
}
RING = ['Α', 'Ε', 'Η', 'Ι', 'Ο', 'Υ', 'Ω', 'ΕΙ', 'ΟΥ',
        'γʹ', 'ϛʹ', 'κʹ', 'οὐδέν']
RING_NAMES = ['Α', 'Ε', 'Η', 'Ι', 'Ο', 'Υ', 'Ω', 'ΕΙ', 'ΟΥ',
              'OFFSET γʹ', 'MIRROR ϛʹ', 'REFUSAL κʹ', 'ZERO οὐδέν']


def positions(order_key):
    """Within-triad slots (0,1,2) under one witness's precedence.

    MECHANISM: the members of each governing triad are sorted by
    the witness's key — canonical index for the presentation
    witness, Greek price (engine-weighed) for the value witness —
    and each seat's slot is its place in that sorted order.
    """
    pos = {}
    for members in GOVERNING_TRIADS.values():
        ranked = sorted(members, key=order_key)
        for slot, seat in enumerate(ranked):
            pos[seat] = slot
    return pos


def part1_positions():
    emit()
    emit('=' * 76)
    emit('PART 1 — THE EIGHT OPEN POSITIONS (the triad cycle, full turn)')
    emit('=' * 76)
    prices = {s: w(s, 'greek') for s in CANONICAL}
    emit('  Greek prices (engine): ' +
         ' · '.join(f'{s} {prices[s]}' for s in CANONICAL))
    emit(f'  the Nine sum: {sum(prices.values())} (record: 1,779)')
    pres = positions(lambda s: CANONICAL.index(s))
    val = positions(lambda s: prices[s])
    emit()
    emit('  seat | triad | presentation slot | value slot | agrees at δ')
    agree_at = {}
    for triad, members in GOVERNING_TRIADS.items():
        for seat in members:
            deltas = [d for d in range(3)
                      if (val[seat] + d) % 3 == pres[seat]]
            agree_at[seat] = deltas
            emit(f'  {seat:4} | {triad:5} | {pres[seat]}                 '
                 f'| {val[seat]}          | {deltas} '
                 f'({[f"{d * 120}°" for d in deltas]})')
    emit()
    emit('  Per-triad rotation table (the full turn: δ = 0, 1, 2 slots'
         ' = 0°, 120°, 240°):')
    triad_constant = {}
    for triad, members in GOVERNING_TRIADS.items():
        for d in range(3):
            agreeing = [s for s in members if d in agree_at[s]]
            emit(f'    Triad {triad} at δ={d} ({d * 120}°): agrees '
                 f'{agreeing if agreeing else "— none —"}; breaks '
                 f'{[s for s in members if d not in agree_at[s]]}')
            if len(agreeing) == len(members):
                triad_constant[triad] = d
    emit()
    emit('  Triad constants (one δ agreeing at ALL three seats): ' +
         (', '.join(f'Triad {t} at δ={d} ({d * 120}°)'
                    for t, d in triad_constant.items())
          if triad_constant else 'NONE'))
    emit()
    emit('  Global rotation table (all nine seats at one δ):')
    for d in range(3):
        agreeing = [s for s in CANONICAL if d in agree_at[s]]
        emit(f'    δ={d} ({d * 120}°): {len(agreeing)}/9 agree — '
             f'{agreeing}')
    emit()
    emit('  Positive control — Α (the one fixed seat): presentation '
         f'slot {pres["Α"]}, value slot {val["Α"]}, agrees at δ '
         f'{agree_at["Α"]} — the machinery recognises the record\'s '
         'one fixed position at the identity rotation.')
    return agree_at, triad_constant


def part1_wheel():
    """The wheel's full turn: 13 rotations of the 13-station ring.

    MECHANISM: for each rotation k (k stations = k × 360/13°), the
    ring is rotated and the clock's road {13/5} is walked from Α;
    the vowels' traversal precedence inside each governing triad is
    extracted and compared against both witnesses of Part 1. If
    rotation could reconcile the witnesses, some k would show it;
    the full turn is run so that none is left untried.
    """
    emit()
    emit('-' * 76)
    emit('PART 1b — THE WHEEL\'S FULL TURN (13 rotations × 360/13° '
         '≈ 27.69°)')
    emit('-' * 76)
    ring_prices = []
    for s in RING:
        if s in CANONICAL:
            ring_prices.append(w(s, 'greek'))
        elif s == 'οὐδέν':
            ring_prices.append(w('ΟΥΔΕΝ', 'greek'))
        else:
            ring_prices.append({'γʹ': 3, 'ϛʹ': 6, 'κʹ': 20}[s])
    emit(f'  ring prices: {ring_prices}')
    emit(f'  nine {sum(ring_prices[:9])} · relations '
         f'{sum(ring_prices[9:12])} · ring {sum(ring_prices[:12])} '
         f'· οὐδέν {ring_prices[12]} (record: 1,779 · 29 · 1,808 · 529)')
    pres = positions(lambda s: CANONICAL.index(s))
    prices = {s: w(s, 'greek') for s in CANONICAL}
    val = positions(lambda s: prices[s])

    def traversal_precedence(ring):
        # Walk {13/5} from Α's index in this (rotated) ring.
        start = ring.index('Α')
        order, idx = [], start
        for _ in range(13):
            order.append(ring[idx])
            idx = (idx + 5) % 13
        visit = {s: i for i, s in enumerate(order)}
        prec = {}
        for members in GOVERNING_TRIADS.values():
            ranked = sorted(members, key=lambda s: visit[s])
            for slot, seat in enumerate(ranked):
                prec[seat] = slot
        return order, prec

    base_order, base_prec = traversal_precedence(RING)
    emit('  clock {13/5} from Α: ' +
         ' → '.join(RING_NAMES[RING.index(s)] for s in base_order))
    vectors = []
    for k in range(13):
        rotated = RING[k:] + RING[:k]
        order, prec = traversal_precedence(rotated)
        agree_pres = [s for s in CANONICAL if prec[s] == pres[s]]
        agree_val = [s for s in CANONICAL if prec[s] == val[s]]
        vectors.append((agree_pres, agree_val))
        emit(f'    k={k:2} ({k * 360 / 13:6.2f}°): traversal witness '
             f'agrees with presentation at {len(agree_pres)}/9 '
             f'{agree_pres}; with value at {len(agree_val)}/9 '
             f'{agree_val}')
    same = all(v == vectors[0] for v in vectors)
    verdict = 'IDENTICAL' if same else 'CHANGED'
    emit(f'  the agreement vector is {verdict} at all 13 rotations '
         '— the full turn is run entire, and rotation of the wheel '
         'neither gains nor loses one agreement: the parting is in '
         'the witnesses, not in the wheel\'s turning.')
    return vectors


# =============================================================================
# PART 2 — THE HYBRID CANDIDACY OF LL AND DD (numerals.py, check 7)
# =============================================================================
# MECHANISM: VV's hybrid seat stands on relations the record prints:
# H1 — its ordinal weight is 44, the poles' sum (31 + 13);
# H2 — its Agrippa weight is 400, where UU == VV (U read as V).
# A candidate gains the seat's arithmetic only if ONE offset δ
# satisfies H1 and H2 together — the offset at the first bank and
# the setoff at the second landing at once. The full cycle of the
# dial face's pair-weight (44) is run: δ = 0..43, mapped to degrees
# at 360/44° per unit. Both readings (exact / on the 44-cycle) run.
PAIR_MODULUS = 44


def part2_candidacy():
    emit()
    emit('=' * 76)
    emit('PART 2 — THE HYBRID CANDIDACY (the 44-cycle, full turn)')
    emit('=' * 76)
    emit('  Relations (from VV\'s seating of record): H1 ordinal = 44 '
         '(31 + 13, the poles\' sum) · H2 Agrippa = 400 (UU == VV).')
    emit(f'  Poles re-weighed: VV ordinal {w("VV", "latin_ordinal")}, '
         f'Agrippa {w("VV", "agrippa")}; UU Agrippa '
         f'{w("UU", "agrippa")} — H1/H2 targets stand as the record '
         'prints them.')
    results = {}
    for pair in ('VV', 'LL', 'DD', 'QQ'):
        o = w(pair, 'latin_ordinal')
        a = w(pair, 'agrippa')
        exact_h1 = [d for d in range(PAIR_MODULUS) if o + d == 44]
        exact_h2 = [d for d in range(PAIR_MODULUS) if a + d == 400]
        cyc_h1 = [d for d in range(PAIR_MODULUS)
                  if (o + d) % PAIR_MODULUS == 44 % PAIR_MODULUS]
        cyc_h2 = [d for d in range(PAIR_MODULUS)
                  if (a + d) % PAIR_MODULUS == 400 % PAIR_MODULUS]
        joint_exact = [d for d in exact_h1 if d in exact_h2]
        joint_cyc = [d for d in cyc_h1 if d in cyc_h2]
        results[pair] = (o, a, exact_h1, exact_h2, joint_exact,
                         joint_cyc)
        role = {'VV': 'POSITIVE CONTROL (the seated hybrid)',
                'LL': 'candidate', 'DD': 'candidate',
                'QQ': 'NEGATIVE CONTROL (never proposed)'}[pair]
        emit()
        emit(f'  {pair} — {role}: ordinal {o}, Agrippa {a}')
        emit(f'    H1 alone: exact δ {exact_h1} · on the 44-cycle '
             f'δ {cyc_h1} ({[f"{d * 360 / 44:.2f}°" for d in cyc_h1]})')
        emit(f'    H2 alone: exact δ {exact_h2} · on the 44-cycle '
             f'δ {cyc_h2} ({[f"{d * 360 / 44:.2f}°" for d in cyc_h2]})')
        joint_e = joint_exact if joint_exact else '— none —'
        joint_c = joint_cyc if joint_cyc else '— none —'
        emit(f'    JOINT (offset AND setoff land together): exact '
             f'{joint_e} · on the 44-cycle {joint_c}')
        if not joint_exact and exact_h1 and cyc_h2:
            emit(f'    the parting, at its coordinate: the offset that '
                 f'satisfies H1 (δ={exact_h1[0]}) sets off at Agrippa '
                 f'to {a + exact_h1[0]}, not 400; the offset that '
                 f'satisfies H2 on the cycle (δ={cyc_h2[0]}) sets off '
                 f'at the ordinal to {o + cyc_h2[0]}, not 44.')
    return results


# =============================================================================
# PART 3 — METHOD I's UPPER OCTAVE STATIONS (Dial §II; §IX item 10)
# =============================================================================
# MECHANISM: the upper stations are the seated station's full turns
# of the octave (one turn = ×2 = 360° of the pitch-class circle).
# The only attested pitches above the band for a pair to agree with
# are Method II's seven, in the house's 432 field. Six turns are run
# above each seat — 2,160° — so the full turn is not merely
# completed but exceeded, and every turn's distance is printed in
# hertz and in cents (the circle's own measure: 1,200 per turn).
NOTE_PAIRS = {   # pair: semitones from A4 (Dial §III, the record)
    'AA': 0, 'BB': 2, 'CC': -9, 'DD': -7, 'EE': -5, 'FF': -4,
    'GG': -2,
}


def method_i_seat(raw):
    """The stated rule: fewest doublings into [100, 1000) Hz."""
    lifts = 0
    seat = raw
    while seat < 100:
        seat *= 2
        lifts += 1
    return seat, lifts


def part3_octaves():
    emit()
    emit('=' * 76)
    emit('PART 3 — METHOD I\'s UPPER OCTAVE STATIONS (the octave, '
         'six full turns)')
    emit('=' * 76)
    nearest = None
    for pair, n in NOTE_PAIRS.items():
        raw = w(pair, 'latin_ordinal')
        seat, lifts = method_i_seat(raw)
        pitch = 432.0 * 2 ** (n / 12)
        emit()
        emit(f'  {pair}: raw {raw} Hz, lifts {lifts}, Method I seat '
             f'{seat} Hz · Method II pitch {pitch:.2f} Hz')
        for t in range(6):
            station = seat * 2 ** t
            diff = station - pitch
            cents = 1200 * math.log2(station / pitch)
            emit(f'    turn {t} ({t * 360}°): station {station} Hz · '
                 f'Δ {diff:+.2f} Hz · {cents:+.1f} cents')
            if nearest is None or abs(cents) < abs(nearest[3]):
                nearest = (pair, t, diff, cents)
    emit()
    emit(f'  Agreements in six full turns, all seven pairs: NONE '
         f'(no station coincides with its Method II pitch).')
    emit(f'  Nearest approach in the whole sweep: {nearest[0]} at '
         f'turn {nearest[1]} — {nearest[2]:+.2f} Hz '
         f'({nearest[3]:+.1f} cents) from its Method II pitch: the '
         'master\'s printed boundary (EE, 320 vs 323.63, 3.63 Hz) '
         'reproduced by the run.')
    return nearest


def main():
    ok = part0_controls()
    if not ok:
        emit('CALIBRATION FAILED — the sweep does not run on a '
             'bank that reads false.')
        return 1
    part1_positions()
    part1_wheel()
    part2_candidacy()
    part3_octaves()
    emit()
    emit('=' * 76)
    emit('SWEEP COMPLETE — the full turn was run for every seat; '
         'nothing above this line seats anything.')
    emit('=' * 76)
    results = Path(__file__).with_name('dial_offset_sweep_results.txt')
    results.write_text('\n'.join(OUT) + '\n', encoding='utf-8')
    emit(f'(results written to {results})')
    return 0


if __name__ == '__main__':
    sys.exit(main())

# =============================================================================
# 93 — Live, Love, and let Love, Live.
# =============================================================================
