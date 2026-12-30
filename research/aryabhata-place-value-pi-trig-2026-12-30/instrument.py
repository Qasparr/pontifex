#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
ARYABHATA INSTRUMENT — place-value, pi, half-chord
XXX day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
MECHANISM: positional expansion exact; pi approximation error
measured; chord c=2R sin(theta/2) exact; sine difference
proportionality checked; weighings asserted.
DOCTRINE: ARYABHATA 77 = AXONEME 77; PLACE 37 = SEAL;
SINE 47 = BABALON; POSITION 117 = BLUEPRINT.
93 — Live, Love, and let Love, Live.
"""
import math

def ordinal(w):
    return sum(ord(c) - 64 for c in w.upper() if c.isalpha())

WEIGHINGS = {
    "ARYABHATA": 77, "AXONEME": 77, "PLACE": 37, "SEAL": 37,
    "SINE": 47, "BABALON": 47, "DECIMAL": 47, "POSITION": 117,
    "BLUEPRINT": 117, "ROTATION": 112, "TRISTATE": 112,
    "VALUE": 61, "CHORD": 48, "JYA": 36, "LAW": 36, "ZERO": 64,
    "VOCARE": 64, "DIAMETER": 75, "MARRY": 75,
    "CIRCUMFERENCE": 123, "RATIO": 63, "QVEEN": 63, "KNOW": 63,
    "VERSE": 69, "ECLIPSE": 69, "EARTH": 52, "MAGVS": 62,
}
for w, v in WEIGHINGS.items():
    assert ordinal(w) == v, (w, ordinal(w), v)

# Place-value exact
assert 3582 == 3 * 1000 + 5 * 100 + 8 * 10 + 2
assert 205 == 2 * 100 + 0 * 10 + 5

# Pi approximation, error declared
approx = 62832 / 20000
assert approx == 3.1416
err = abs(approx - math.pi)
assert 7e-6 < err < 8e-6, err
assert err > 0  # exact-pi claim fails proofed

# Half-chord / chord exact
for deg in (30, 60, 90, 120):
    th = math.radians(deg)
    for R in (1, 3438):  # 3438 ~ Aryabhata radius seat in minutes
        c = 2 * R * math.sin(th / 2)
        assert abs(c - math.sqrt(2 * R * R * (1 - math.cos(th)))) < 1e-9

# Sine table seats
sines = [math.sin(math.radians(a)) for a in range(0, 91, 15)]
assert abs(sines[2] - 0.5) < 1e-12
assert abs(sines[-1] - 1.0) < 1e-12
# Second differences oppose the sine (proportionality sign seat)
d1 = [sines[i + 1] - sines[i] for i in range(len(sines) - 1)]
d2 = [d1[i + 1] - d1[i] for i in range(len(d1) - 1)]
assert all(x < 0 for x in d2[1:]), d2

print(f"PASS {len(WEIGHINGS)} weighings; pi approx {approx} err {err:.3e}; "
      f"place-value exact; chord exact; sine seats {len(sines)}")
