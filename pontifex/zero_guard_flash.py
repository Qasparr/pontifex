# ===========================================================================
# 93
# THE ZERO GUARD — FLASH AND VERIFY
# A Scientific Illuminist instrument of the Zero Guard build
# (research/zero-guard/): Stage Two, built on the battery's guard
# under the founder's order of 2026-11-29 15:31 EST — "Do the
# Battery first then the Flash and Verify to the running build."
# The battery stood complete and passing (test_zero_guard_parity.py)
# before this stage began.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Built XXIX day of November, dies solis, Sol in 7° 38' Sagittarius
# (247° 38' ecliptical), Luna in 19° 31' Leo (139° 31' ecliptical),
# Moon 10 / Day 3 of 28, Anno V:xii e.n. (2026 e.v.)
# Method of Science, Aim of Religion.
#
# MECHANISM — FLASH: build_image() lays both value sets into a
#   16-byte test image at byte width, in the layout table below —
#   SET HIS (the delivered constants) at 0x00-0x07, SET ABC (the
#   abc_notes weighs, recomputed from the living bank at build
#   time, never hard-coded) at 0x08-0x0F. flash() writes the image
#   to a path.
#
# MECHANISM — VERIFY: verify_image() reads an image back BYTE-WISE
#   and checks every layout slot against its recomputed
#   expectation. It returns (verdict, failures): PASS only on a
#   full match; every failure is named at its point's coordinate.
#   A sub-byte read (width != 8) is REFUSED outright, before any
#   comparison: a 1-bit read admits only {0, 1}, and neither guard
#   byte stands in {0, 1}, so a sub-byte read cannot express the
#   guard and there is nothing honest to compare.
#
# DOCTRINE — THE BYTE-WIDTH RULE, AND WHOSE RESULT IS WHOSE: the
#   founder's delivered sim result — "Sim shows 1-bit read FAIL,
#   byte read PASS" — is HIS reported result, printed as his in
#   the exhibit. This module encodes it as the stated design
#   constraint above and shows the desk's own mechanics beside it
#   (the refusal, and the {0, 1} arithmetic). The desk does not
#   dress its mechanics as his sim.
#
# DOCTRINE — THE LAYOUT (16 bytes; the length is 0x10, the hex
#   0-proof itself — printed as observation):
#   0x00 1B HIS guard[0]            0x10 = 16
#   0x01 1B HIS guard[1] / rotate   0x0B = 11
#   0x02 1B HIS binary 0-proof      2
#   0x03 1B HIS Fibonacci term 8    13
#   0x04 4B HIS Fibonacci opening   "0112" (ASCII)
#   0x08 1B ABC ZERO                5
#   0x09 1B ABC GUARD               12
#   0x0A 1B ABC FIBONACCI           15
#   0x0B 1B ABC ROTATE              6
#   0x0C 1B ABC BINARY              3
#   0x0D 1B ABC HEX                 5
#   0x0E 1B ABC PROOF               6
#   0x0F 1B ABC ABC                 6
# ===========================================================================

from pontifex.engine import weigh

# SET ABC element order in the image's second half (offsets 0x08+).
ABC_LAYOUT = ('ZERO', 'GUARD', 'FIBONACCI', 'ROTATE', 'BINARY',
              'HEX', 'PROOF', 'ABC')

# SET HIS fixed slots: (offset, name, bytes). The Fibonacci opening
# is the delivered string "0112" carried as its ASCII bytes.
HIS_LAYOUT = (
    (0x00, 'HIS guard[0] (hex 0-proof)', bytes([0x10])),
    (0x01, 'HIS guard[1] (rotate to 11)', bytes([0x0B])),
    (0x02, 'HIS binary 0-proof (0b10 = 2)', bytes([0b10])),
    (0x03, 'HIS Fibonacci term 8 (13)', bytes([13])),
    (0x04, 'HIS Fibonacci opening "0112"', b'0112'),
)

IMAGE_SIZE = 16


def abc_values():
    """SET ABC, recomputed from the living abc_notes bank."""
    return {word: weigh(word, 'abc_notes')['value']
            for word in ABC_LAYOUT}


def build_image():
    """FLASH (build): lay both sets into the 16-byte image."""
    image = bytearray(IMAGE_SIZE)
    for offset, _name, payload in HIS_LAYOUT:
        image[offset:offset + len(payload)] = payload
    values = abc_values()
    for i, word in enumerate(ABC_LAYOUT):
        image[0x08 + i] = values[word]
    return bytes(image)


def layout_slots():
    """The verify points: (offset, name, expected bytes), recomputed
    fresh — SET HIS from the delivered constants, SET ABC from the
    living bank — so verify never trusts the image's own say-so."""
    slots = list(HIS_LAYOUT)
    values = abc_values()
    for i, word in enumerate(ABC_LAYOUT):
        slots.append((0x08 + i, 'ABC %s' % word,
                      bytes([values[word]])))
    return slots


def flash(path):
    """FLASH (write): write the image to path at byte width."""
    image = build_image()
    with open(path, 'wb') as f:
        f.write(image)
    return image


def verify_image(data, width=8):
    """VERIFY: read back byte-wise and check every point.

    Returns (verdict, failures): verdict is 'PASS' only on a full
    match, 'FAIL' with each failure named at its coordinate, or
    'REFUSED' for a sub-byte read — his sim's constraint, encoded:
    a 1-bit read cannot express the guard values."""
    if width != 8:
        return ('REFUSED',
                ['sub-byte read (width %d) refused: a %d-bit read '
                 'admits only values 0..%d, and neither guard byte '
                 '(0x10, 0x0B) is expressible' % (width, width,
                                                  2 ** width - 1)])
    failures = []
    if len(data) != IMAGE_SIZE:
        failures.append('image length %d != %d (a point is missing '
                        'or the image is corrupt)' % (len(data),
                                                      IMAGE_SIZE))
    for offset, name, expected in layout_slots():
        got = data[offset:offset + len(expected)]
        if got != expected:
            failures.append('%s at 0x%02X: expected %s, read %s'
                            % (name, offset, list(expected),
                               list(got)))
    return ('PASS' if not failures else 'FAIL', failures)


def verify_file(path, width=8):
    """VERIFY a flashed image file, read back from disk byte-wise."""
    with open(path, 'rb') as f:
        data = f.read()
    return verify_image(data, width=width)

# ===========================================================================
# 93 — Live, Love, and let Love, Live.
# ===========================================================================
