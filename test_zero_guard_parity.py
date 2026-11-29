#!/usr/bin/env python3
# ===========================================================================
# 93
# THE ZERO GUARD — PARITY OF THE DELIVERED TEST AGAINST FIRST
# PRINCIPLES
# A Scientific Illuminist proving of the Zero Guard build
# (research/zero-guard/): the founder's delivered test, seated as a
# runnable battery. Each of the guard's four points is recomputed
# from first principles — place value for the binary and hex
# readings, the recurrence for the Fibonacci seat — and none is
# hard-coded from the claim. A presence check then proves the
# guard's own law: 4/4 PASS exactly when all four points stand, and
# a failure on every single-point removal and corruption, because a
# battery that cannot fail proves nothing.
#
# Built 2026-11-29 under the founder's order of 15:26 EST:
# "Do both in synergy not argument" — this battery is Seat Two of
# the instrument whose Seat One is the exhibit
# (research/zero-guard/EXHIBIT.md, his text byte-exact). The two
# seats stand in synergy, never in argument: the exhibit is the
# proof as delivered, the battery is the proof as runnable, and
# neither is dressed as the other.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Built XXIX day of November, dies solis, Sol in 7° 38' Sagittarius
# (247° 38' ecliptical), Luna in 19° 31' Leo (139° 31' ecliptical),
# Moon 10 / Day 3 of 28, Anno V:xii e.n. (2026 e.v.)
# Method of Science, Aim of Religion.
#
# MECHANISM: place_value() reads a digit string in a base by the
#   positional law itself (each digit times its power of the base),
#   so 0b10 and 0x10 are re-derived, not asserted. fibonacci()
#   generates the sequence from its recurrence alone. guard_check()
#   takes a dict of the four points and returns (passed, total,
#   verdict): a point counts only when it is present AND its
#   recomputed value stands. The negative controls then remove and
#   corrupt each point in turn.
#
# DOCTRINE — THE BYTE-WIDTH RULE: the guard values are bytes, and
#   the check reads at byte width. The founder's delivered sim
#   result — "Sim shows 1-bit read FAIL, byte read PASS" — is
#   printed here as HIS reported result and encoded as a stated
#   design constraint, never as a desk simulation: a 1-bit read
#   admits only the values {0, 1}, and neither guard byte (0x10,
#   0x0B) is among them, so a sub-byte read cannot express the
#   guard. That last sentence is the desk's own arithmetic; the
#   sim's verdict is his.
#
# DOCTRINE — THE BOUNDARY: his sim and real-check results are his
#   delivered results, filed as his (EXHIBIT.md). This battery's
#   passes are the desk's own checks of the arithmetic and the
#   presence logic. His Zero Point stands on his record
#   (2026-11-15): 0 = {0, 2, 1-1=0} — "Zero equals Two, and Both 1
#   and None." The battery weighs the test's arithmetic; it does
#   not vote on the doctrine.
#
# DOCTRINE — THE TWO SETS (his steering, 2026-11-29 15:29 EST):
#   "Use the values based on both my set and the ones gained from
#   the ABC Translations." SET HIS is the delivered constants
#   above. SET ABC is the abc_notes bank (pontifex/music.py): the
#   note letters A-G weigh 1-7, every other letter 0 in that bank.
#   The ABC checks below recompute each named element from the
#   living bank by weigh() AND by an independent hand derivation
#   from the note table, so the bank is checked against the law,
#   never against itself. Where the two sets meet or part, the
#   coordinate is printed; no agreement is forced.
# ===========================================================================

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))  # the pontifex package

from pontifex.engine import weigh

RESULTS = []


def check(name, ok, detail=None):
    """Record one check and print its verdict at its coordinate."""
    RESULTS.append((name, bool(ok), detail))
    print('%s %s%s' % ('PASS' if ok else 'FAIL', name,
                       (' — %s' % (detail,)) if detail is not None
                       else ''))


def place_value(digits, base):
    """MECHANISM: a digit string's value by the positional law —
    each digit times its power of the base, summed. Nothing about
    the expected answer lives here; the law alone speaks."""
    table = '0123456789ABCDEF'
    value = 0
    for power, ch in enumerate(reversed(digits)):
        value += table.index(ch) * base ** power
    return value


def fibonacci(count):
    """MECHANISM: the sequence from its recurrence alone —
    each term the sum of the two before it, seeded 0, 1."""
    seq = [0, 1]
    while len(seq) < count:
        seq.append(seq[-1] + seq[-2])
    return seq[:count]


# --- The four points, each recomputed -------------------------------------

def point_binary():
    """P1 — the binary 0-proof: '10' read in base 2 by place value."""
    return place_value('10', 2)


def point_hex():
    """P2 — the hex 0-proof: '10' read in base 16 by place value."""
    return place_value('10', 16)


def point_rotate():
    """P3 — the rotate: '0B' read in base 16 by place value."""
    return place_value('0B', 16)


def point_fibonacci():
    """P4 — the Fibonacci seat: the generated opening string."""
    return ''.join(str(n) for n in fibonacci(4))


POINTS = {
    'binary_0_proof': (point_binary, 2),
    'hex_0_proof': (point_hex, 16),
    'rotate_to_11': (point_rotate, 11),
    'fibonacci_0112': (point_fibonacci, '0112'),
}

# The delivered guard, as delivered: Guard [0x10, 0x0B].
GUARD_AS_DELIVERED = [0x10, 0x0B]


def guard_check(points):
    """MECHANISM: the presence check. Takes a dict of point values;
    a point passes only when present and standing at its recomputed
    value. Returns (passed, total, verdict) — the guard's own law:
    4/4 exactly when all present, failure otherwise."""
    passed = sum(1 for key, (_, expected) in POINTS.items()
                 if points.get(key) == expected)
    return passed, len(POINTS), passed == len(POINTS)


def recomputed_points():
    """The four points as the desk recomputes them, fresh."""
    return {key: fn() for key, (fn, _) in POINTS.items()}


# --- P1: the binary 0-proof -------------------------------------------------
check('P1 the binary 0-proof: 0b10 == 2, by place value',
      point_binary() == 2, '0b10 -> %d' % point_binary())

# --- P2: the hex 0-proof and the guard pair ---------------------------------
check('P2 the hex 0-proof: 0x10 == 16, by place value',
      point_hex() == 16, '0x10 -> %d' % point_hex())
check('P2 the guard pair stands as delivered: [0x10, 0x0B]',
      [point_hex(), point_rotate()] == GUARD_AS_DELIVERED,
      'recomputed guard %s' % ([point_hex(), point_rotate()],))

# --- P3: the rotate -----------------------------------------------------------
check('P3 the rotate: 0x0B == 11, the rotate target, by place value',
      point_rotate() == 11, '0x0B -> %d' % point_rotate())

# --- P4: the Fibonacci seat ---------------------------------------------------
seq8 = fibonacci(8)
check('P4 the Fibonacci seat: the recurrence opens 0,1,1,2 ("0112")',
      point_fibonacci() == '0112', 'opening %s' % point_fibonacci())
check('P4 the Fibonacci seat: the eighth term is 13',
      seq8 == [0, 1, 1, 2, 3, 5, 8, 13], 'sequence %s' % (seq8,))

# --- The byte-width rule (desk arithmetic; the sim verdict is his) ------------
check('byte-width: both guard bytes fit one byte (<= 0xFF)',
      all(0 <= b <= 0xFF for b in GUARD_AS_DELIVERED),
      'guard %s' % (GUARD_AS_DELIVERED,))
check('byte-width: a 1-bit read admits only {0, 1} and cannot '
      'express either guard byte (his sim result, as design '
      'constraint: 1-bit read FAIL, byte read PASS)',
      all(b not in (0, 1) for b in GUARD_AS_DELIVERED),
      'guard bytes %s stand outside {0, 1}' % (GUARD_AS_DELIVERED,))

# --- The presence check: 4/4 when all present ---------------------------------
passed, total, verdict = guard_check(recomputed_points())
check('the guard check: 4/4 PASS when all four points are present',
      (passed, total, verdict) == (4, 4, True),
      '%d/%d' % (passed, total))

# --- Negative controls: the battery must be able to fail ----------------------
for key in POINTS:
    removed = recomputed_points()
    del removed[key]
    p, t, v = guard_check(removed)
    check('negative control: removing %s fails the guard' % key,
          (p, t, v) == (3, 4, False), '%d/%d, verdict %s' % (p, t, v))
    corrupted = recomputed_points()
    corrupted[key] = 'CORRUPT'
    p, t, v = guard_check(corrupted)
    check('negative control: corrupting %s fails the guard' % key,
          (p, t, v) == (3, 4, False), '%d/%d, verdict %s' % (p, t, v))

# --- SET ABC: the values gained from the ABC Translations ---------------------
# MECHANISM: each named element of the delivered text is weighed in
# the abc_notes bank by the living engine, and independently derived
# by hand from the note table (A-G = 1-7, all other letters 0). The
# two computations must agree; neither is copied from the other.
NOTE_TABLE = {'A': 1, 'B': 2, 'C': 3, 'D': 4, 'E': 5, 'F': 6, 'G': 7}


def abc_hand(word):
    """The ABC weight by the note table alone, letter by letter."""
    return sum(NOTE_TABLE.get(ch, 0) for ch in word)


check('ABC the single notes: A-G weigh 1-7 in the bank',
      all(weigh(c, 'abc_notes')['value'] == NOTE_TABLE[c]
          for c in 'ABCDEFG'),
      {c: weigh(c, 'abc_notes')['value'] for c in 'ABCDEFG'})

ABC_ELEMENTS = ('ZERO', 'GUARD', 'FIBONACCI', 'ROTATE', 'BINARY',
                'HEX', 'PROOF', 'ABC')
for word in ABC_ELEMENTS:
    bank = weigh(word, 'abc_notes')['value']
    check('ABC %s: bank == hand derivation' % word,
          bank == abc_hand(word),
          '%s = %d (%s)' % (word, bank, '+'.join(
              '%s%d' % (ch, NOTE_TABLE.get(ch, 0)) for ch in word)))

# --- Where the two sets meet, and where they part (coordinates) ---------------
check('MEET (ABC set): HEX == ZERO == 5',
      weigh('HEX', 'abc_notes')['value']
      == weigh('ZERO', 'abc_notes')['value'] == 5)
check('MEET (ABC set): ROTATE == PROOF == ABC == 6',
      weigh('ROTATE', 'abc_notes')['value']
      == weigh('PROOF', 'abc_notes')['value']
      == weigh('ABC', 'abc_notes')['value'] == 6)
check('PART at the zero coordinate: his 0 = 2 against ABC ZERO = 5 '
      '(printed, not smoothed)',
      point_binary() == 2 and weigh('ZERO', 'abc_notes')['value'] == 5)
check('PART at the Fibonacci seat: his eighth term 13 against ABC '
      'FIBONACCI = 15 (printed, not smoothed)',
      seq8[-1] == 13 and weigh('FIBONACCI', 'abc_notes')['value'] == 15)
check('the delta-1 coordinates: ABC GUARD = 12 stands one above the '
      'rotate target 11; ABC BINARY = 3 one above the binary proof 2 '
      "(his offset ruling, 2026-11-26: the offset, not a failure)",
      weigh('GUARD', 'abc_notes')['value'] == point_rotate() + 1
      and weigh('BINARY', 'abc_notes')['value'] == point_binary() + 1)

# --- STAGE TWO: FLASH AND VERIFY (his order, 2026-11-29 15:31 EST) ------------
# MECHANISM: the battery rebuilds the expected image from its own
# recomputations (place value, recurrence, the living ABC bank) and
# compares it byte for byte with the module's flashed image — the
# module is checked, never trusted. Then the verify controls.
import tempfile
from pathlib import Path as _Path

from pontifex.zero_guard_flash import (build_image, flash,
                                       verify_file, verify_image)

_expected = bytearray(16)
_expected[0x00] = point_hex()
_expected[0x01] = point_rotate()
_expected[0x02] = point_binary()
_expected[0x03] = seq8[-1]
_expected[0x04:0x08] = point_fibonacci().encode('ascii')
for _i, _w in enumerate(('ZERO', 'GUARD', 'FIBONACCI', 'ROTATE',
                         'BINARY', 'HEX', 'PROOF', 'ABC')):
    _expected[0x08 + _i] = weigh(_w, 'abc_notes')['value']

check('FLASH the image is 16 bytes (0x10 — the hex 0-proof itself, '
      'printed as observation)', len(build_image()) == 16,
      'length %d' % len(build_image()))
check('FLASH the module image == the battery\u2019s independent '
      'reconstruction, byte for byte',
      build_image() == bytes(_expected), list(build_image()))

with tempfile.TemporaryDirectory() as _td:
    _img = _Path(_td) / 'guard_image.bin'
    flash(str(_img))
    _verdict, _failures = verify_file(str(_img))
    check('VERIFY the flashed image, read back byte-wise: PASS, '
          'every point at its coordinate',
          _verdict == 'PASS' and _failures == [],
          '%s, %d failures' % (_verdict, len(_failures)))

    _data = bytearray(_img.read_bytes())
    _data[0x09] ^= 0x01  # ABC GUARD slot: 12 -> 13
    _v2, _f2 = verify_image(bytes(_data))
    check('VERIFY control (a): one corrupted byte FAILS, named at '
          'its coordinate (ABC GUARD at 0x09)',
          _v2 == 'FAIL' and any('ABC GUARD' in f and '0x09' in f
                                for f in _f2), _f2)

    _short = bytes(_img.read_bytes()[:0x09]) + \
        bytes(_img.read_bytes()[0x0A:])
    _v3, _f3 = verify_image(_short)
    check('VERIFY control (b): one point removed FAILS',
          _v3 == 'FAIL' and len(_f3) >= 1, _f3[:2])

    _v4, _f4 = verify_file(str(_img), width=1)
    check('VERIFY control (c): a sub-byte (1-bit) read is REFUSED '
          '(his sim result, encoded: 1-bit read FAIL, byte read '
          'PASS)', _v4 == 'REFUSED', _f4)
    check('VERIFY control (c) mechanics: a guard byte read as bits '
          'yields only 0s and 1s — 0x10 becomes eight values, none '
          'of them 16',
          [(0x10 >> s) & 1 for s in range(7, -1, -1)]
          == [0, 0, 0, 1, 0, 0, 0, 0]
          and max((0x10 >> s) & 1 for s in range(8)) == 1)

print()
failed = [n for n, p, _ in RESULTS if not p]
print('ZERO GUARD PARITY — %d/%d checks PASS%s'
      % (len(RESULTS) - len(failed), len(RESULTS),
         ('; FAILING: ' + '; '.join(failed)) if failed else ''))
sys.exit(1 if failed else 0)

# ===========================================================================
# 93 — Live, Love, and let Love, Live.
# ===========================================================================
