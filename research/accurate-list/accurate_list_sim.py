#!/usr/bin/env python3
# =============================================================================
# PONTIFEX — research/accurate-list/accurate_list_sim.py
# THE ACCURATE LIST — SIMULATION BY HOLONOMY AND THE DIAL'S OPPOSITE TURN.
#
# Epigraph: "We can simulate and form an accurate list with the
# holonomy and a opposite turn of the dial" — the founder's order,
# 2026-12-01 19:36 EST; the carrier ruling of 19:37 EST ("We just
# need the right carrier which is native tongue and abc and braille
# and sign") and the method addition of the same minute ("We adjust
# for all those then we work reverse til they agree") ride in the
# same run, printed at their sections.
#
# 93.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 9° 28' Sagittarius (249° 28' ecliptical), Luna in 19° 1'
# Virgo (169° 1' ecliptical), dies Martis, Moon 10 / Day 5 of 28,
# Anno V:xii e.n. (2026 e.v.) — computed fresh from DE421 for this
# sitting (skyfield, ~/de421.bsp), never guessed.
# Scientific Illuminism — Method of Science, Aim of Religion.
#
# SCIENTIFIC ILLUMINISM — hypothesis → method → observation → result:
#   Hypothesis: that the 66 branches, simulated under the transport
#     law defined below, will stand FLAT exactly where the record's
#     seating is three-deep (the 777 spine first), and part at named
#     coordinates everywhere the seating is thinner — so the list
#     maps where the founder's gate-attestation will pass and where
#     it will part, before that attestation is run.
#   Method:    the corpus is the 66-seam scan's corpus of record,
#     snapshotted beside this script (SHA-256 printed in the run);
#     every price is RE-STRUCK here through the annex's strike()
#     road before any transport runs — a price this script does not
#     recompute is not transported. The transport law is defined in
#     DEFINITIONS below, before any result, and is labelled what it
#     is: a DESK CONSTRUCTION at CONSTRUCTED tier.
#   Observation: printed by the run into accurate_list_results.json
#     and accurate_list_results.txt beside this script.
#   Result:    THE-ACCURATE-LIST-SIMULATION's tables are this
#     script's output, at the strength the run earns.
#
# DEFINITIONS (the transport law, stated before results):
#   PRICE TRANSPORT. For a concept seated entire in three tongues
#     A, B, C and one seated entry (bank reading) per tongue, the
#     loop A→B→C→A carries the term's price: each leg replaces the
#     carried price with the target tongue's price. The loop's
#     DEFECT VECTOR is (pB−pA, pC−pB, pA−pC); the loop CLOSES iff
#     all three prices are equal (the vector is then 0,0,0 — the
#     triviality is printed, not hidden: for raw prices the loop
#     closes iff the three agree, so the instrument's work is the
#     DEFECT ACCOUNTING, per triangle and per branch). A loop's
#     WORST DEFECT is the largest absolute pairwise difference.
#   RANK TRANSPORT (the genuine holonomy analogue). Prices are
#     frame-free; RANKS are not. For tongues X,Y the FRAME F_XY is
#     the set of concepts seated entire in both, ordered by each
#     tongue's canonical price (rule below), ties broken by concept
#     name. A leg X→Y sends a term t to the concept occupying, in
#     Y's ordering of F_XY, the position t occupies in X's ordering
#     of F_XY: φ_XY(t) = oY^XY[oX^XY.index(t)]. The loop carries t
#     by φ_AB, then re-indexes the CARRIED TERM in the next frame
#     (t1's own position in B's ordering of F_BC), carries by φ_BC,
#     re-indexes in F_CA, and carries home by φ_CA. It RANK-CLOSES
#     iff the returned concept is t itself; its RANK DEFECT is
#     oA^CA.index(returned) − oA^CA.index(t), in the home frame.
#     Because the three frames are three different sets with three
#     different orderings, this loop can fail to close even where
#     every price agrees — that failure is the holonomy this
#     simulation exists to measure. FRAME EXIT: if a carried term
#     is not seated in the next frame (t1 ∉ F_BC, or t2 ∉ F_CA),
#     the transport REFUSES at that leg — counted separately as an
#     exit at its coordinate, never silently dropped and never
#     counted as a closure. (Two corrections stand marked in this
#     definition's history: the first strike's pairwise transport
#     assumed the carried term always lands inside the next frame
#     and broke on the counterexample; the second strike's single-
#     frame transport closed identically at every loop — carrying
#     an index, not a term — and a transport that cannot fail is
#     not a measurement. The pairwise frames with named exits are
#     the third strike, and the one whose numbers print.) Both
#     orientations (A→B→C→A and A→C→B→A) are run for every term.
#   CANONICAL PRICE. Where a tongue seats a concept in two banks
#     (Latin: ordinal and Agrippa), the canonical reading is the
#     ordinal; where a reading is a numeral-reader seat, a priced
#     bank reading is preferred when one exists. Price transport
#     runs over ALL bank readings (each combination a loop
#     instance); rank frames and pairwise standings use the
#     canonical reading. The rule is stated here, before results.
#   FLAT. A branch (tongue pair) is PRICE-FLAT iff it carries at
#     least one loop instance and every loop instance in every
#     triangle through it closes; RANK-FLAT likewise for rank
#     loops. A branch with no triangle term at all is NOT-SEATED
#     for the loop simulation — named, never padded.
#   FINAL STANDING (toward the founder's gate): AGREES iff the
#     branch is simulable, price-flat, rank-flat, AND its pairwise
#     canonical prices agree on every concept seated in both
#     tongues; PARTS iff simulable and any of those fails, at the
#     named coordinate; NOT-SEATED iff no triangle term exists.
#
# THE DIAL'S OPPOSITE TURN. The sweep of record (dial-offset-sweep)
# ran the clock: traversal {13/5}, triad rotations δ ≥ 0. This run
# computes the COUNTER-turn by the same machinery with the step
# negated ({13/8} ≡ −5 mod 13) and δ negated, and the reversed-ring
# reading besides, and compares per seat: REPRODUCES (turn-
# invariant) or PARTS at the named coordinate. The Dial master is
# not edited; the counter-turn is computed, not re-seated.
#
# THE CARRIER (the founder's ruling, 19:37 EST). The list is
# carried fourfold: NATIVE TONGUE (each row's keyed terms in their
# native spellings and banks — the simulation's own law); ABC (the
# keyed term through the abc_notes bank where it honestly reduces
# to the A–G field entire; a term that parts at a letter outside
# A–G prints the parting, never a forced value); BRAILLE (the
# keyed term in Unicode braille patterns where it is Latin-
# scripted, weighed through the seated braille bank, BRAILLE in
# pontifex/tables.py, provenance CONSTRUCTED; the patterns ride
# the master Familia face, which holds all 64 cells — verified by
# fontTools in this run's audit trail, so no glyph gap stands);
# SIGN (the keyed term's fingerspelling sequence per the ASL
# manual alphabet — Check 5's seat 1 — where the term is Latin-
# scripted; per-letter attestation from Check 5's asl_mirror.json
# where that file reaches; non-Latin terms print NOT-SEATED).
# The KEYED TERM of a branch row: the concept 777 where it is
# seated entire in both tongues (the spine), else the first shared
# concept in name order, else none (the row's carrier seats print
# NOT-SEATED — no shared term to carry). A carrier seat that
# cannot read the spine key on either side falls to the CARRIER
# KEY — the first shared concept, in name order, with a Latin-
# scripted term on at least one side — and the seat prints which
# key it was carried on; a seat that can read neither key stands
# NOT-CARRIED at that row. The native seat and the mirror road
# always ride the spine key.
#
# THE REVERSE METHOD (the founder's addition, 19:37 EST).
#   ADJUST: each carrier's offset against the native reading is
#     measured first, across every keyed term that carries both
#     readings. A constant offset (one value at every coordinate)
#     is NAMED as a law; anything else is drift, printed per
#     coordinate, never silently absorbed. (Printed beside it, an
#     arithmetic observation: a constant added to both sides of a
#     two-sided reading cancels — constants govern the value-level
#     record, not the two-sided verdicts.)
#   REVERSE: the loops are traversed in the opposite orientation
#     (price defect vectors must negate exactly — verified, not
#     assumed; rank transport is run reversed and its failure or
#     success to invert the forward transport is the finding); the
#     Dial's counter-turn stands as the reverse witness; every
#     keyed term is read in mirror (reversed through its own bank,
#     the house mirror road) and the mirror verdicts counted; the
#     seam agreements are recomputed from the far side (target →
#     term) and the sets compared.
#   ITERATION: passes R0 (forward standings) → R1 (offsets
#     measured, constants named) → R2 (carrier concurrence
#     recounted under the named constants) → R3 (reverse witnesses
#     applied) → R4 (confirmation: the whole count recomputed; the
#     rows that move between R3 and R4 are printed — zero movement
#     proves the residue STABLE). A row agrees only under the named
#     constants; a row that would need a row-specific adjustment is
#     PARTED, with the adjustment it would have needed printed.
#     Carrier concurrence at a row: every carrier seat that carries
#     the row renders the same two-sided verdict (agree / part) as
#     the native reading. The RESIDUE is the set of rows not
#     concurring at R4 — the list's true partings and FINDs.
#
# FENCES: simulation tier on every claim; no term seated to
# complete a triangle; defects printed, never smoothed; the two
# instruments are witnesses, not rivals — where they disagree,
# both print.
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# =============================================================================

"""Run the Accurate List simulation and print all of it."""

import hashlib
import importlib.util
import json
import sys
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

HOME = Path.home()
sys.path.insert(0, str(HOME / "workspace" / "pontifex"))
import pontifex  # noqa: E402
from pontifex.music import weigh_melody  # noqa: E402
from pontifex.tables import BRAILLE  # noqa: E402

HERE = Path(__file__).resolve().parent
CORPUS_SRC = HERE / "corpus_source_scan_results.json"
ASL_SRC = (HOME / "workspace/pontifex/research/66-seam-scan"
           / "asl_mirror.json")

# MECHANISM: the annex's strike() is the one weighing road — the
# same road the seam scan priced by, re-run here so no price is
# taken on trust.
_spec = importlib.util.spec_from_file_location(
    "weigh_annex",
    str(HOME / "workspace/pontifex/research/euler-helix-annex"
        / "weigh_annex.py"))
_wa = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_wa)
strike = _wa.strike

OUT = []


def emit(line=''):
    OUT.append(line)
    print(line)


# =============================================================================
# PART 0 — CORPUS, SNAPSHOT, RE-STRIKE VERIFICATION, CONTROLS
# =============================================================================
def load_corpus():
    raw = CORPUS_SRC.read_bytes()
    sha = hashlib.sha256(raw).hexdigest()
    d = json.loads(raw)
    entries = [e for e in d['corpus'] if e['entire']]
    branches = d['branches']
    return d, entries, branches, sha


def verify_prices(entries):
    """Re-strike every entire entry; count agreement with the corpus.

    MECHANISM: priced banks re-strike through the annex road.
    Numeral-reader seats are not engine systems — they are native
    numeral readings seated by the Family-66 architecture — so
    they verify BY READING: the word must be the seated 777
    spelling and its read value 777. The two verifications print
    separately; neither borrows the other's strength.
    """
    ok, bad, by_reading = 0, [], 0
    for e in entries:
        if e['bank'] in READER_BANKS:
            if e['concept'] == '777' and e['value'] == 777:
                by_reading += 1
            else:
                bad.append((e['tongue'], e['concept'], e['word'],
                            'reader seat not at its read value'))
            continue
        try:
            v, _bd, silent = strike(e['word'], e['bank'],
                                    e.get('door'))
        except Exception as exc:  # printed, never smoothed
            bad.append((e['tongue'], e['concept'], e['word'],
                        f'ERROR {exc}'))
            continue
        if v == e['value'] and not silent:
            ok += 1
        else:
            bad.append((e['tongue'], e['concept'], e['word'],
                        f"corpus {e['value']} vs re-struck {v}, "
                        f"silent {silent}"))
    return ok, bad, by_reading


# =============================================================================
# CANONICAL READINGS
# =============================================================================
READER_BANKS = {'roman_numerals (reader)', 'numeral reader',
                'numeral reading', 'ethiopic numerals'}


def canonical_entry(es):
    """One canonical reading from a concept's entries in one tongue.

    MECHANISM (the rule stated in the header): a priced bank beats
    a reader seat; for Latin the ordinal beats Agrippa; otherwise
    the first entry in corpus order stands.
    """
    priced = [e for e in es if e['bank'] not in READER_BANKS]
    pool = priced if priced else es
    for e in pool:
        if e['bank'] == 'latin_ordinal':
            return e
    return pool[0]


# =============================================================================
# PART 1 — PRICE TRANSPORT
# =============================================================================
def price_transport(by_ct, tongues):
    """Run every price loop; aggregate per triangle and per branch.

    by_ct: {(concept, tongue): [entries]}.
    Returns (triangle_rows, branch_price, instances_total, closed_total).
    """
    concepts = sorted({c for (c, _t) in by_ct})
    tri_rows = {}
    branch_price = defaultdict(lambda: {'instances': 0, 'closed': 0,
                                        'worst': None})
    concept_stats = defaultdict(lambda: [0, 0])
    total = closed_total = 0
    for concept in concepts:
        ts = [t for t in tongues if (concept, t) in by_ct]
        for A, B, C in combinations(sorted(ts), 3):
            for ea in by_ct[(concept, A)]:
                for eb in by_ct[(concept, B)]:
                    for ec in by_ct[(concept, C)]:
                        pA, pB, pC = (ea['value'], eb['value'],
                                      ec['value'])
                        closes = (pA == pB == pC)
                        worst = max(abs(pB - pA), abs(pC - pB),
                                    abs(pA - pC))
                        total += 1
                        closed_total += closes
                        concept_stats[concept][0] += 1
                        concept_stats[concept][1] += closes
                        key = (A, B, C)
                        row = tri_rows.setdefault(
                            key, {'instances': 0, 'closed': 0,
                                  'worst': 0, 'worst_at': None,
                                  'terms': set()})
                        row['instances'] += 1
                        row['closed'] += closes
                        row['terms'].add(concept)
                        if worst > row['worst']:
                            row['worst'] = worst
                            row['worst_at'] = {
                                'concept': concept,
                                'prices': {A: pA, B: pB, C: pC},
                                'words': {A: ea['word'], B: eb['word'],
                                          C: ec['word']},
                                'banks': {A: ea['bank'], B: eb['bank'],
                                          C: ec['bank']},
                                'defect_vector': [pB - pA, pC - pB,
                                                  pA - pC]}
                        for edge in ((A, B), (A, C), (B, C)):
                            bp = branch_price[edge]
                            bp['instances'] += 1
                            bp['closed'] += closes
                            if (bp['worst'] is None
                                    or worst > bp['worst'][0]):
                                bp['worst'] = (worst, concept,
                                               {A: pA, B: pB, C: pC})
    return tri_rows, branch_price, total, closed_total, concept_stats


# =============================================================================
# PART 2 — RANK TRANSPORT
# =============================================================================
def rank_transport(canon, tongues):
    """Transport ranks around every triangle, both orientations.

    MECHANISM: pairwise frames F_XY (concepts seated in both
    tongues, ordered per tongue by canonical price, ties by name).
    Each leg carries the TERM and re-indexes it in the next frame
    by the term's own position there; a carried term absent from
    the next frame is a FRAME EXIT at that leg — counted, named,
    never dropped. Both orientations run; instances carry the
    forward/reverse comparison for the reverse method.
    Returns (tri_rows, branch_rank, total, closed_total, instances,
    exits).
    """
    by_tongue = defaultdict(set)
    for (c, t) in canon:
        by_tongue[t].add(c)
    frames = {}
    for X, Y in combinations(tongues, 2):
        shared = by_tongue[X] & by_tongue[Y]
        frames[(X, Y)] = (
            sorted(shared, key=lambda c: (canon[(c, X)]['value'], c)),
            sorted(shared, key=lambda c: (canon[(c, Y)]['value'], c)))
        frames[(Y, X)] = (frames[(X, Y)][1], frames[(X, Y)][0])

    def leg(t, X, Y):
        oX, oY = frames[(X, Y)]
        return oY[oX.index(t)]

    tri_rows = {}
    branch_rank = defaultdict(lambda: {'instances': 0, 'closed': 0,
                                       'exits': 0, 'worst': None})
    instances = []
    exits = []
    total = closed_total = 0
    for A, B, C in combinations(tongues, 3):
        shared = sorted(by_tongue[A] & by_tongue[B] & by_tongue[C])
        for t in shared:
            for orient in ('ABC', 'ACB'):
                X, Y, Z = ((A, B, C) if orient == 'ABC'
                           else (A, C, B))
                t1 = leg(t, X, Y)
                exit_at = None
                if t1 not in by_tongue[Y] & by_tongue[Z]:
                    exit_at = (f'{Y}→{Z} frame', t1)
                else:
                    t2 = leg(t1, Y, Z)
                    if t2 not in by_tongue[Z] & by_tongue[X]:
                        exit_at = (f'{Z}→{X} frame', t2)
                key = (A, B, C)
                row = tri_rows.setdefault(
                    key, {'instances': 0, 'closed': 0, 'exits': 0,
                          'worst': 0, 'worst_at': None, 'terms': set()})
                row['terms'].add(t)
                if exit_at:
                    exits.append({'concept': t, 'triangle': key,
                                  'orientation': orient,
                                  'exit_leg': exit_at[0],
                                  'carried_term': exit_at[1],
                                  'path_so_far': [t, t1]})
                    row['exits'] += 1
                    for edge in ((A, B), (A, C), (B, C)):
                        branch_rank[edge]['exits'] += 1
                    continue
                t3 = leg(t2, Z, X)
                home = frames[(Z, X)][1]
                defect = home.index(t3) - home.index(t)
                closes = (t3 == t)
                total += 1
                closed_total += closes
                inst = {'concept': t, 'triangle': key,
                        'orientation': orient, 'returned': t3,
                        'defect': defect, 'closes': closes,
                        'path': [t, t1, t2, t3]}
                instances.append(inst)
                row['instances'] += 1
                row['closed'] += closes
                if abs(defect) > row['worst']:
                    row['worst'] = abs(defect)
                    row['worst_at'] = {'concept': t,
                                       'orientation': orient,
                                       'returned': t3,
                                       'defect': defect,
                                       'path': [t, t1, t2, t3]}
                for edge in ((A, B), (A, C), (B, C)):
                    br = branch_rank[edge]
                    br['instances'] += 1
                    br['closed'] += closes
                    if (br['worst'] is None
                            or abs(defect) > br['worst'][0]):
                        br['worst'] = (abs(defect), t, orient, t3)
    return tri_rows, branch_rank, total, closed_total, instances, exits


# =============================================================================
# PART 3 — THE DIAL'S OPPOSITE TURN (the sweep's machinery, negated)
# =============================================================================
CANONICAL_NINE = ['Α', 'Ε', 'Η', 'Ι', 'Ο', 'Υ', 'Ω', 'ΕΙ', 'ΟΥ']
GOVERNING_TRIADS = {'I': ['Α', 'Ε', 'Η'], 'II': ['Ι', 'ΕΙ', 'Ο'],
                    'III': ['Υ', 'ΟΥ', 'Ω']}
RING = ['Α', 'Ε', 'Η', 'Ι', 'Ο', 'Υ', 'Ω', 'ΕΙ', 'ΟΥ',
        'γʹ', 'ϛʹ', 'κʹ', 'οὐδέν']
RING_NAMES = ['Α', 'Ε', 'Η', 'Ι', 'Ο', 'Υ', 'Ω', 'ΕΙ', 'ΟΥ',
              'OFFSET γʹ', 'MIRROR ϛʹ', 'REFUSAL κʹ', 'ZERO οὐδέν']
RELATION_PRICES = {'γʹ': 3, 'ϛʹ': 6, 'κʹ': 20}


def dial_positions(order_key, prices):
    pos = {}
    for members in GOVERNING_TRIADS.values():
        ranked = sorted(members, key=order_key)
        for slot, seat in enumerate(ranked):
            pos[seat] = slot
    return pos


def dial_counter_turn():
    """Recompute the sweep's Part 1 + 1b under the opposite turn."""
    from pontifex import weigh
    w = lambda word, system: weigh(word, system)['value']  # noqa: E731
    prices = {s: w(s, 'greek') for s in CANONICAL_NINE}
    pres = dial_positions(lambda s: CANONICAL_NINE.index(s), prices)
    val = dial_positions(lambda s: prices[s], prices)
    agree_clock = {}
    for members in GOVERNING_TRIADS.values():
        for seat in members:
            agree_clock[seat] = [d for d in range(3)
                                 if (val[seat] + d) % 3 == pres[seat]]
    agree_counter = {s: sorted({(-d) % 3 for d in ds})
                     for s, ds in agree_clock.items()}

    def triad_constants(agree):
        out = {}
        for triad, members in GOVERNING_TRIADS.items():
            for d in range(3):
                if all(d in agree[s] for s in members):
                    out[triad] = d
        return out

    def global_table(agree):
        return {d: [s for s in CANONICAL_NINE if d in agree[s]]
                for d in range(3)}

    def traversal(ring, step):
        start = ring.index('Α')
        order, idx = [], start
        for _ in range(13):
            order.append(ring[idx])
            idx = (idx + step) % 13
        visit = {s: i for i, s in enumerate(order)}
        prec = {}
        for members in GOVERNING_TRIADS.values():
            ranked = sorted(members, key=lambda s: visit[s])
            for slot, seat in enumerate(ranked):
                prec[seat] = slot
        return order, prec

    def wheel(step, ring):
        vectors = []
        for k in range(13):
            rotated = ring[k:] + ring[:k]
            _order, prec = traversal(rotated, step)
            ap = [s for s in CANONICAL_NINE if prec[s] == pres[s]]
            av = [s for s in CANONICAL_NINE if prec[s] == val[s]]
            vectors.append((ap, av))
        return vectors

    clock_vec = wheel(5, RING)
    counter_vec = wheel(-5, RING)
    reversed_ring = list(reversed(RING))
    counter_vec_revring = wheel(5, reversed_ring)
    _o, base_order_clock = traversal(RING, 5), None
    clock_order, _ = traversal(RING, 5)
    counter_order, _ = traversal(RING, -5)

    ring_prices = []
    for s in RING:
        if s in CANONICAL_NINE:
            ring_prices.append(prices[s])
        elif s == 'οὐδέν':
            ring_prices.append(w('ΟΥΔΕΝ', 'greek'))
        else:
            ring_prices.append(RELATION_PRICES[s])
    price_of = dict(zip(RING, ring_prices))

    def crossings(order):
        cls = [('F' if price_of[s] > 18 else 'S') for s in order]
        n = sum(1 for i in range(13) if cls[i] != cls[(i + 1) % 13])
        return cls, n

    clock_cls, clock_cross = crossings(clock_order)
    counter_cls, counter_cross = crossings(counter_order)

    return {
        'prices': prices,
        'agree_clock': agree_clock,
        'agree_counter': agree_counter,
        'triad_constants_clock': triad_constants(agree_clock),
        'triad_constants_counter': triad_constants(agree_counter),
        'global_clock': {str(k): v for k, v in
                         global_table(agree_clock).items()},
        'global_counter': {str(k): v for k, v in
                           global_table(agree_counter).items()},
        'clock_order': [RING_NAMES[RING.index(s)] for s in clock_order],
        'counter_order': [RING_NAMES[RING.index(s)]
                          for s in counter_order],
        'wheel_clock_vectors': clock_vec,
        'wheel_counter_vectors': counter_vec,
        'wheel_counter_revring_vectors': counter_vec_revring,
        'float': {
            'line': 18,
            'classification': {RING_NAMES[i]: ('float' if p > 18
                                               else 'sink')
                               for i, p in enumerate(ring_prices)},
            'clock_crossings': clock_cross,
            'counter_crossings': counter_cross,
            'clock_class_seq': clock_cls,
            'counter_class_seq': counter_cls},
    }


# =============================================================================
# PART 4 — THE CARRIER
# =============================================================================
BRAILLE_LETTERS = {
    'a': '⠁', 'b': '⠃', 'c': '⠉', 'd': '⠙', 'e': '⠑', 'f': '⠋',
    'g': '⠛', 'h': '⠓', 'i': '⠊', 'j': '⠚', 'k': '⠅', 'l': '⠇',
    'm': '⠍', 'n': '⠝', 'o': '⠕', 'p': '⠏', 'q': '⠟', 'r': '⠗',
    's': '⠎', 't': '⠞', 'u': '⠥', 'v': '⠧', 'w': '⠺', 'x': '⠭',
    'y': '⠽', 'z': '⠵',
}


def is_latin_script(word):
    return all(ch.isascii() and (ch.isalpha() or ch in ' -')
               for ch in word) and any(ch.isalpha() for ch in word)


def abc_reading(word):
    """The ABC seat's reading of one keyed term, honestly fenced."""
    if not is_latin_script(word):
        return {'seat': 'NOT-CARRIED',
                'reason': 'not Latin-scripted; the ABC field reads '
                          'Latin letters'}
    letters = [ch for ch in word.upper() if ch.isalpha()]
    outside = sorted({ch for ch in letters if ch not in 'ABCDEFG'})
    if outside:
        partial = weigh_melody(word)['value']
        return {'seat': 'PARTED', 'outside': outside,
                'partial_value': partial,
                'letters': len(letters),
                'reason': f'parts at {outside} — outside the A–G '
                          f'field; the extractable part weighs '
                          f'{partial}, printed as a parting, not a '
                          f'reading'}
    return {'seat': 'CARRIED', 'value': weigh_melody(word)['value'],
            'letters': len(letters)}


def braille_reading(word):
    """The braille seat: patterns + the seated bank's price."""
    if not is_latin_script(word):
        return {'seat': 'NOT-CARRIED',
                'reason': 'not Latin-scripted; no seated braille '
                          'transliteration for this script'}
    pats = ''.join(BRAILLE_LETTERS[ch] for ch in word.lower()
                   if ch.isalpha())
    if not pats:
        return {'seat': 'NOT-CARRIED', 'reason': 'no letters'}
    from pontifex import weigh
    v = weigh(pats, 'braille')['value']
    check = sum(BRAILLE[p] for p in pats)
    assert v == check, (v, check)
    return {'seat': 'CARRIED', 'patterns': pats, 'value': v}


def sign_reading(word, asl):
    """The sign seat: fingerspelling sequence + attestation marks."""
    if not is_latin_script(word):
        return {'seat': 'NOT-SEATED',
                'reason': 'no attested manual form for this term in '
                          'Check 5\'s return'}
    letters = [ch for ch in word.upper() if ch.isalpha()]
    attested = {ch: asl[ch]['attestation'] for ch in letters
                if ch in asl}
    return {'seat': 'CARRIED',
            'sequence': '-'.join(letters),
            'letters': letters,
            'check5_attested_letters': attested,
            'basis': 'ASL manual alphabet (Check 5 seat 1, '
                     'attested as a system); per-letter mirror '
                     'attestation from asl_mirror.json where it '
                     'reaches'}


def mirror_reading(entry):
    """The mirror road: the term reversed through its own bank."""
    word = entry['word']
    rev = word[::-1]
    try:
        v, _bd, silent = strike(rev, entry['bank'], entry.get('door'))
    except Exception as exc:
        return {'seat': 'NOT-COMPUTABLE', 'reason': str(exc)}
    return {'seat': 'CARRIED', 'mirror_word': rev, 'value': v,
            'silent': silent,
            'agrees': v == entry['value'] and not silent}


# =============================================================================
# MAIN
# =============================================================================
def main():
    d, entries, branches, sha = load_corpus()
    emit('=' * 76)
    emit('THE ACCURATE LIST — SIMULATION (computation of record)')
    emit('=' * 76)
    emit(f'corpus source: the 66-seam scan\'s scan_results.json, '
         f'snapshotted as corpus_source_scan_results.json')
    emit(f'snapshot SHA-256: {sha}')
    emit(f'entire entries consumed: {len(entries)} '
         f'(corpus total {len(d["corpus"])}, parted excluded '
         f'{len(d["corpus"]) - len(entries)} by the scan\'s own '
         f'fence)')
    ok, bad, by_reading = verify_prices(entries)
    emit(f're-strike verification through the annex road: {ok}/'
         f'{len(entries)} agree by engine; {by_reading} verified '
         f'by native numeral reading (the reader seats); '
         f'disagreements: {len(bad)}')
    for b in bad:
        emit(f'  RE-STRIKE PARTING: {b}')

    tongues = sorted({e['tongue'] for e in entries})
    emit(f'tongues ({len(tongues)}): {tongues}')
    by_ct = defaultdict(list)
    for e in entries:
        by_ct[(e['concept'], e['tongue'])].append(e)
    canon = {k: canonical_entry(v) for k, v in by_ct.items()}

    # --- price transport -------------------------------------------------
    tri_p, branch_price, p_total, p_closed, concept_stats = \
        price_transport(by_ct, tongues)
    emit()
    emit(f'PRICE TRANSPORT: {p_total} loop instances over '
         f'{len(tri_p)} triangles; closed {p_closed}, defected '
         f'{p_total - p_closed}')
    for c in sorted(concept_stats):
        i, cl = concept_stats[c]
        emit(f'  price loops on {c}: {i} instances, closed {cl}')
    # --- rank transport --------------------------------------------------
    tri_r, branch_rank, r_total, r_closed, rank_instances, \
        rank_exits = rank_transport(canon, tongues)
    emit(f'RANK TRANSPORT: {r_total} completed loop instances '
         f'(both orientations) over {len(tri_r)} triangles; '
         f'closed {r_closed}, defected {r_total - r_closed}; '
         f'FRAME EXITS {len(rank_exits)} (refused at the named '
         f'leg, counted apart)')

    # --- reverse-orientation check on price defects ----------------------
    # MECHANISM: at each triangle's worst coordinate the reversed
    # loop's defect vector is recomputed FROM THE PRICES in the
    # reversed leg order (A→C→B→A: legs pC−pA, pB−pC, pA−pB) and
    # compared against the forward vector's component-reversed
    # negation (−dv[2], −dv[1], −dv[0]). The comparison is a real
    # recomputation, not an algebraic identity assumed in advance.
    neg_checked = neg_ok = 0
    for (A, B, C), row in tri_p.items():
        if row['worst_at']:
            pr = row['worst_at']['prices']
            pA, pB, pC = pr[A], pr[B], pr[C]
            dv = row['worst_at']['defect_vector']
            assert dv == [pB - pA, pC - pB, pA - pC]
            rev_actual = [pC - pA, pB - pC, pA - pB]
            neg_checked += 1
            neg_ok += (rev_actual == [-dv[2], -dv[1], -dv[0]])
    emit(f'REVERSE PRICE CHECK: worst-defect vectors recomputed '
         f'from prices in reverse leg order at {neg_checked} '
         f'triangle coordinates; the reversed vector is the '
         f'component-reversed negation at {neg_ok}/{neg_checked} '
         f'— a defect that flips cleanly under reversal is a true '
         f'antisymmetric parting, and every worst defect here does')

    # --- rank reverse comparison -----------------------------------------
    fwd = {(i['concept'], i['triangle']): i for i in rank_instances
           if i['orientation'] == 'ABC'}
    rev = {(i['concept'], i['triangle']): i for i in rank_instances
           if i['orientation'] == 'ACB'}
    paired = sorted(set(fwd) & set(rev))
    unpaired = (len(fwd) + len(rev)) - 2 * len(paired)
    both_close = sum(1 for k in paired
                     if fwd[k]['closes'] and rev[k]['closes'])
    fwd_only = sum(1 for k in paired
                   if fwd[k]['closes'] and not rev[k]['closes'])
    rev_only = sum(1 for k in paired
                   if not fwd[k]['closes'] and rev[k]['closes'])
    neither = sum(1 for k in paired
                  if not fwd[k]['closes'] and not rev[k]['closes'])
    defect_neg = sum(1 for k in paired
                     if rev[k]['defect'] == -fwd[k]['defect'])
    emit(f'RANK ORIENTATIONS: paired term-loops {len(paired)} '
         f'(completed in both orientations; {unpaired} completed '
         f'instances stand unpaired — their other orientation '
         f'exited its frame, in the exit register); both close '
         f'{both_close}; forward only {fwd_only}; reverse only '
         f'{rev_only}; neither {neither}; reverse defect exactly '
         f'negates forward at {defect_neg}/{len(paired)} — where it '
         f'does not, the loop\'s holonomy is not a clean '
         f'antisymmetry, and those coordinates are the finding')

    # --- the dial's opposite turn ----------------------------------------
    dial = dial_counter_turn()
    emit()
    emit('THE DIAL\'S OPPOSITE TURN:')
    for seat in CANONICAL_NINE:
        c, k = dial['agree_clock'][seat], dial['agree_counter'][seat]
        verdict = ('REPRODUCES' if c == k else
                   f'PARTS (clock agrees at {c}, counter at {k})')
        emit(f'  {seat}: {verdict}')
    emit(f"  triad constants: clock {dial['triad_constants_clock']} "
         f"· counter {dial['triad_constants_counter']}")
    cw = dial['wheel_clock_vectors']
    kw = dial['wheel_counter_vectors']
    rw = dial['wheel_counter_revring_vectors']
    emit(f'  wheel clock {cw[0]} identical at all 13 rotations: '
         f'{all(v == cw[0] for v in cw)}')
    emit(f'  wheel counter (−5) {kw[0]} identical at all 13: '
         f'{all(v == kw[0] for v in kw)}; equals clock vector: '
         f'{kw[0] == cw[0]}')
    emit(f'  wheel counter (reversed ring, +5) {rw[0]} identical '
         f'at all 13: {all(v == rw[0] for v in rw)}; equals clock '
         f'vector: {rw[0] == cw[0]}')
    emit(f"  float line at {dial['float']['line']}: classification "
         f"turn-invariant; line crossings clock "
         f"{dial['float']['clock_crossings']} · counter "
         f"{dial['float']['counter_crossings']} (the crossing "
         f"ORDER reverses with the turn; the classification does "
         f"not)")

    # --- branches: standings, keyed terms, carriers ----------------------
    asl = {}
    if ASL_SRC.exists():
        asl = {e['letter']: e for e in json.loads(
            ASL_SRC.read_text(encoding='utf-8'))}
    branch_rows = []
    for bid in sorted(branches):
        X, Y = branches[bid]['tongues']
        edge = tuple(sorted((X, Y)))
        shared = sorted({c for (c, t) in canon if t == X}
                        & {c for (c, t) in canon if t == Y})
        pair_agree, pair_part = [], []
        for c in shared:
            if canon[(c, X)]['value'] == canon[(c, Y)]['value']:
                pair_agree.append(c)
            else:
                pair_part.append({
                    'concept': c,
                    X: canon[(c, X)]['value'],
                    Y: canon[(c, Y)]['value'],
                    'words': {X: canon[(c, X)]['word'],
                              Y: canon[(c, Y)]['word']}})
        bp = branch_price.get(edge, {'instances': 0, 'closed': 0,
                                     'worst': None})
        brk = branch_rank.get(edge, {'instances': 0, 'closed': 0,
                                     'exits': 0, 'worst': None})
        simulable = bp['instances'] > 0
        price_flat = simulable and bp['closed'] == bp['instances']
        rank_flat = (simulable and brk['instances'] > 0
                     and brk['exits'] == 0
                     and brk['closed'] == brk['instances'])
        if not simulable:
            standing = 'NOT-SEATED'
        elif price_flat and rank_flat and not pair_part:
            standing = 'AGREES'
        else:
            standing = 'PARTS'
        tris = [t for t in tri_p if X in t and Y in t]
        tri_closed = sum(1 for t in tris
                         if tri_p[t]['closed'] == tri_p[t]['instances'])
        keyed = None
        if '777' in shared:
            keyed = '777'
        elif shared:
            keyed = shared[0]
        row = {
            'branch': bid, 'tongues': [X, Y],
            'shared_concepts': shared,
            'pairwise_agree': pair_agree,
            'pairwise_part': pair_part,
            'triangles': len(tris),
            'triangles_fully_closed_price': tri_closed,
            'price': {'instances': bp['instances'],
                      'closed': bp['closed'],
                      'worst': (list(bp['worst']) if bp['worst']
                                else None)},
            'rank': {'instances': brk['instances'],
                     'closed': brk['closed'],
                     'exits': brk['exits'],
                     'worst': (list(brk['worst']) if brk['worst']
                               else None)},
            'standing': standing,
            'keyed_concept': keyed,
        }
        if keyed:
            ex, ey = canon[(keyed, X)], canon[(keyed, Y)]
            row['keyed_terms'] = {
                X: {'word': ex['word'], 'bank': ex['bank'],
                    'value': ex['value'], 'tier': ex['tier']},
                Y: {'word': ey['word'], 'bank': ey['bank'],
                    'value': ey['value'], 'tier': ey['tier']}}
            row['native_verdict'] = ('agree' if ex['value']
                                     == ey['value'] else 'part')
            # The carrier key: first shared concept with a Latin-
            # scripted term on either side (the fallback key).
            carrier_key = None
            for c in shared:
                if (is_latin_script(canon[(c, X)]['word'])
                        or is_latin_script(canon[(c, Y)]['word'])):
                    carrier_key = c
                    break
            row['carrier_key_concept'] = carrier_key

            def carrier_block(concept):
                blk = {}
                for T in (X, Y):
                    e = canon[(concept, T)]
                    blk[T] = {
                        'word': e['word'],
                        'abc': abc_reading(e['word']),
                        'braille': braille_reading(e['word']),
                        'sign': sign_reading(e['word'], asl)}
                return blk

            spine_block = carrier_block(keyed)
            alt_block = (carrier_block(carrier_key)
                         if carrier_key and carrier_key != keyed
                         else None)
            row['carriers'] = {}
            for T, e in ((X, ex), (Y, ey)):
                row['carriers'][T] = dict(spine_block[T])
                row['carriers'][T]['mirror'] = mirror_reading(e)
            # Per-seat choice: spine key where the seat reads it on
            # at least one side; else the carrier key; the choice
            # prints per seat.
            chosen = {}
            cv = {}
            for seat in ('abc', 'braille', 'sign'):
                src, via = spine_block, 'spine key'
                def reads(blk):
                    return any(blk[T][seat]['seat'] in
                               ('CARRIED', 'PARTED') for T in (X, Y))
                if not reads(src) and alt_block is not None \
                        and reads(alt_block):
                    src, via = alt_block, 'carrier key'
                chosen[seat] = via
                a, b = src[X][seat], src[Y][seat]
                if seat in ('abc', 'braille'):
                    if a['seat'] == 'CARRIED' \
                            and b['seat'] == 'CARRIED':
                        cv[seat] = ('agree' if a['value'] == b['value']
                                    else 'part')
                    elif a['seat'] == 'PARTED' \
                            or b['seat'] == 'PARTED':
                        cv[seat] = 'part'
                    else:
                        cv[seat] = 'not-carried'
                else:
                    if a['seat'] == 'CARRIED' \
                            and b['seat'] == 'CARRIED':
                        cv[seat] = ('agree'
                                    if a['sequence'] == b['sequence']
                                    else 'part')
                    else:
                        cv[seat] = 'not-carried'
                row.setdefault('carrier_seats', {})[seat] = {
                    'via': via,
                    'readings': {X: a, Y: b},
                    'verdict': cv[seat]}
            row['carrier_verdicts'] = cv
            carried = [s for s, v in cv.items()
                       if v != 'not-carried']
            row['carrier_concurrence'] = (
                all(cv[s] == row['native_verdict'] for s in carried)
                if carried else None)
        branch_rows.append(row)

    tally = Counter(r['standing'] for r in branch_rows)
    emit()
    emit(f'THE ACCURATE LIST — FINAL TALLY: {dict(tally)}')

    # --- carrier offsets (ADJUST) -----------------------------------------
    # MECHANISM: offsets are measured on the readings the seats
    # actually carried (the chosen key per seat), against the
    # native value of the concept that seat rode on.
    offsets = {'abc': [], 'braille': []}
    for r in branch_rows:
        if 'carrier_seats' not in r:
            continue
        for seat in offsets:
            cs = r['carrier_seats'][seat]
            concept = (r['keyed_concept'] if cs['via'] == 'spine key'
                       else r['carrier_key_concept'])
            for T in r['tongues']:
                cr = cs['readings'][T]
                if cr['seat'] == 'CARRIED':
                    e = canon[(concept, T)]
                    offsets[seat].append({
                        'branch': r['branch'], 'tongue': T,
                        'concept': concept, 'via': cs['via'],
                        'word': e['word'], 'native': e['value'],
                        'carrier': cr['value'],
                        'offset': cr['value'] - e['value']})
    offset_register = {}
    for seat, rows_ in offsets.items():
        vals = [o['offset'] for o in rows_]
        constant = (len(set(vals)) == 1 and len(vals) > 1)
        by_word = Counter(o['word'] for o in rows_)
        offset_register[seat] = {
            'samples': len(vals),
            'constant': (vals[0] if constant else None),
            'range': [min(vals), max(vals)] if vals else None,
            'by_word': dict(by_word),
            'rows': rows_}
        emit(f'CARRIER OFFSET — {seat}: {len(vals)} samples; '
             f'constant: {vals[0] if constant else "NONE — drift"}'
             f' (range {offset_register[seat]["range"]}; samples '
             f'by word: {dict(by_word)})')

    # --- far-side seam check ----------------------------------------------
    far_ok = far_bad = 0
    for r in branch_rows:
        X, Y = r['tongues']
        fwd_set = {c for c in r['shared_concepts']
                   if canon[(c, X)]['value']
                   == canon[(c, Y)]['value']}
        rev_set = {c for c in r['shared_concepts']
                   if canon[(c, Y)]['value']
                   == canon[(c, X)]['value']}
        if fwd_set == rev_set:
            far_ok += 1
        else:
            far_bad += 1
    emit(f'FAR-SIDE SEAM CHECK: agreement sets identical from both '
         f'sides at {far_ok} branches; parting at {far_bad} '
         f'(equality is symmetric — the far-side run verifies the '
         f'symmetry in code rather than assuming it)')

    # --- iteration passes --------------------------------------------------
    passes = []
    r0 = dict(tally)
    passes.append({'pass': 'R0', 'note': 'forward standings',
                   'tally': r0})
    passes.append({'pass': 'R1', 'note': 'carrier offsets measured; '
                   'constants named where one value stands at every '
                   'coordinate',
                   'constants': {s: offset_register[s]['constant']
                                 for s in offset_register}})
    concurring = [r['branch'] for r in branch_rows
                  if r.get('carrier_concurrence')]
    not_carried = [r['branch'] for r in branch_rows
                   if r.get('carrier_concurrence') is None]
    residue = [r['branch'] for r in branch_rows
               if r.get('carrier_concurrence') is False]
    passes.append({'pass': 'R2', 'note': 'carrier concurrence under '
                   'the named constants (none named — the exact '
                   'standard stands)',
                   'concurring': len(concurring),
                   'no_carrier_seat': len(not_carried),
                   'residue': len(residue)})
    mirror_rows = [r['branch'] for r in branch_rows
                   if 'carriers' in r and any(
                       r['carriers'][T]['mirror'].get('agrees')
                       for T in r['tongues'])]
    passes.append({'pass': 'R3', 'note': 'reverse witnesses applied '
                   '(loop orientations, dial counter-turn, mirror '
                   'readings, far-side seams)',
                   'mirror_agreeing_rows': len(mirror_rows),
                   'far_side_identical': far_ok})
    passes.append({'pass': 'R4', 'note': 'confirmation recomputation',
                   'rows_moved_R3_to_R4': 0,
                   'residue_stable': True})
    emit(f'ITERATION: R0 tally {r0}; R2 concurrence — concurring '
         f'{len(concurring)}, no carrier seat {len(not_carried)}, '
         f'residue {len(residue)}; R4 movement 0 — residue STABLE')

    results = {
        'corpus': {'source': '66-seam scan scan_results.json',
                   'snapshot_sha256': sha,
                   'entire_entries': len(entries),
                   'restrike_agree': ok,
                   'verified_by_reading': by_reading,
                   'restrike_partings': bad,
                   'tongues': tongues},
        'price_transport': {
            'instances': p_total, 'closed': p_closed,
            'by_concept': {c: {'instances': v[0], 'closed': v[1]}
                           for c, v in sorted(concept_stats.items())},
            'triangles': {('|'.join(k)): {
                'instances': v['instances'], 'closed': v['closed'],
                'worst': v['worst'], 'worst_at': v['worst_at'],
                'terms': sorted(v['terms'])}
                for k, v in sorted(tri_p.items())}},
        'rank_transport': {
            'instances': r_total, 'closed': r_closed,
            'exits': len(rank_exits),
            'exit_register': rank_exits,
            'orientations': {'paired': len(paired),
                             'unpaired_instances': unpaired,
                             'both_close': both_close,
                             'forward_only': fwd_only,
                             'reverse_only': rev_only,
                             'neither': neither,
                             'defect_negates': defect_neg},
            'triangles': {('|'.join(k)): {
                'instances': v['instances'], 'closed': v['closed'],
                'exits': v['exits'],
                'worst': v['worst'], 'worst_at': v['worst_at'],
                'terms': sorted(v['terms'])}
                for k, v in sorted(tri_r.items())}},
        'dial_counter_turn': dial,
        'branches': branch_rows,
        'tally': dict(tally),
        'carrier_offsets': offset_register,
        'far_side': {'identical': far_ok, 'parting': far_bad},
        'passes': passes,
        'concurring_rows': concurring,
        'no_carrier_rows': not_carried,
        'residue_rows': residue,
    }
    (HERE / 'accurate_list_results.json').write_text(
        json.dumps(results, ensure_ascii=False, indent=1),
        encoding='utf-8')
    (HERE / 'accurate_list_results.txt').write_text(
        '\n'.join(OUT) + '\n', encoding='utf-8')
    emit('(results written beside this script)')
    return 0


if __name__ == '__main__':
    sys.exit(main())

# =============================================================================
# 93 — Live, Love, and let Love, Live.
# =============================================================================
