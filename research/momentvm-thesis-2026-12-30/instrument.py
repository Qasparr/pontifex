#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
MOMENTVM THESIS — instrument
XXX day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
MECHANISM: (1) English ordinal + Greek isopsephy weighings recomputed;
(2) twin-well counts; (3) driven damped oscillator energy pooling and
threshold crossing; (4) Kuramoto-style phase-lock order parameter;
(5) NFC consent gate and Bluetooth coupling K(distance, signal,
latency) with refusals. A model seat: it proves the mechanism can
behave as described in a coupled system; it does not prove a
biological or universal physical claim. Conservation is seated:
drive energy in, damping out, no momentum from nothing.
DOCTRINE: MOMENTVM 115 = MOMENTUM 114 + 1 (the V leg);
INERTIA 76 = INVOKE 76; BINAURAL 78 = ARPEGGIO 78;
POCKET 70 = LILITH 70 = SECRET 70; PHASE 49 = GREEN 49;
EXPANSION 117 = BLUEPRINT 117; THRESHOLD 109 = TRITONAL 109;
POOL 58 = TABVLA 58; MUSIC 65 = METHOD 65;
FREQUENCY 114 = MOMENTUM 114 = SOVEREIGN 114;
HARMONIZED 113 = SYNERGY 113; CONSENT 90 = QASPARR 90.
Correspondence tier, reasoning inline in the MAGVS.
93 — Live, Love, and let Love, Live.
"""
import math

def ordinal(w):
    return sum(ord(c) - 64 for c in w.upper() if c.isalpha())

GREEK = dict(zip("αβγδεζηθικλμνξοπρστυφχψω",
                 [1,2,3,4,5,7,8,9,10,20,30,40,50,60,70,80,100,200,300,400,500,600,700,800]))
GREEK.update({"ς": 200})
def isopsephy(s):
    import unicodedata
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if not unicodedata.combining(c))
    return sum(GREEK[c] for c in s if c in GREEK)

TABVLA = {
 "MOMENTVM":115,"MOMENTUM":114,"INERTIA":76,"INVOKE":76,"BINAURAL":78,
 "ARPEGGIO":78,"POCKET":70,"LILITH":70,"SECRET":70,"PHASE":49,"GREEN":49,
 "EXPANSION":117,"BLUEPRINT":117,"THRESHOLD":109,"TRITONAL":109,
 "POOL":58,"TABVLA":58,"MUSIC":65,"METHOD":65,"FREQUENCY":114,
 "SOVEREIGN":114,"HARMONIZED":113,"SYNERGY":113,"CONSENT":90,
 "QASPARR":90,"COUPLING":97,"RESONANT":106,"EFFECTIVE":81,"STYLE":81,
 "SILENCE":67,"TUNNEL":86,"PURPLE":88,"GOLD":38,"COLOVRS":104,
 "BABALON":47,"BREAKTHROUGH":134,"CARRIER":72,"DIFFERENCE":75,
 "ENERGY":74,"SYSTEM":101,"RETURN":96,"VERIFY":85,"SEAL":37,
}
for w, v in TABVLA.items():
    assert ordinal(w) == v, (w, ordinal(w), v)
assert ordinal("MOMENTVM") == ordinal("MOMENTUM") + 1  # V leg +1
assert 88 + 38 + 49 == 175

# Greek bank, unmerged
assert isopsephy("ὁρμή") == 218          # momentum, impulse
assert isopsephy("ἀδράνεια") == 172      # inertia, inactivity
assert isopsephy("συντονισμός") == 1590   # tuning, attunement

# Twin wells: mirror sequences, equal sums, centre 3
ANIMA = [2,1,1,1,2,2,3]; ANIMVS = [3,2,2,1,1,1,2]
assert ANIMVS == ANIMA[::-1]
assert sum(ANIMA) == sum(ANIMVS) == 12
assert sum(ANIMA) + sum(ANIMVS) + 3 == 27  # CODE 27 seat
FLOW = ["FLOW","BLOCK","POOL","POCKET","EXPANSION","BREAKTHROUGH"]
assert len(FLOW) == 6
LOOP = ["SEED","ROOT","STEM","BUD","BLOOM","BUILD","VERIFY","SEAL","RETURN"]
assert len(LOOP) == 9

def oscillator(drive_freq=1.0, natural=1.0, damping=0.08, drive=0.35,
               seconds=120.0, dt=0.01):
    """Driven damped oscillator. Returns peak stored energy.
    MECHANISM: resonance (drive == natural) pools the most energy
    for the same drive; off-resonance pools less. Energy is paid
    by the drive and taxed by damping — conservation seated."""
    x = v = 0.0; peak = 0.0; w = 2 * math.pi * natural
    wd = 2 * math.pi * drive_freq
    for i in range(int(seconds / dt)):
        t = i * dt
        a = -w*w*x - 2*damping*w*v + drive*math.cos(wd*t)
        v += a * dt; x += v * dt
        peak = max(peak, 0.5*v*v + 0.5*w*w*x*x)
    return peak

def phase_lock(k=2.0, n=24, seconds=30.0, dt=0.01):
    """Kuramoto order parameter R: 0 scattered, 1 phase locked."""
    import random
    rng = random.Random(93)
    theta = [rng.uniform(0, 2*math.pi) for _ in range(n)]
    omega = [rng.gauss(0, 0.35) for _ in range(n)]
    for _ in range(int(seconds / dt)):
        mx = sum(math.cos(t) for t in theta) / n
        my = sum(math.sin(t) for t in theta) / n
        psi = math.atan2(my, mx); r = math.hypot(mx, my)
        theta = [t + dt*(o + k*r*math.sin(psi - t))
                 for t, o in zip(theta, omega)]
    mx = sum(math.cos(t) for t in theta) / n
    my = sum(math.sin(t) for t in theta) / n
    return math.hypot(mx, my)

def coupling_k(distance_m, rssi_dbm, latency_ms, consent):
    """Bluetooth living-field coupling. Refuses without consent:
    reasoning — NFC tap is the consent threshold; proof — no tap,
    no field; lift — an explicit tap with the seat named."""
    if not consent:
        raise ValueError("REFUSED: no NFC consent tap; lift = explicit tap")
    if distance_m <= 0 or latency_ms < 0:
        raise ValueError("REFUSED: impossible geometry/latency")
    k = math.exp(-distance_m / 10.0) * max(0.0, (rssi_dbm + 100) / 60.0)
    k /= (1.0 + latency_ms / 100.0)
    return round(k, 6)

def main():
    res = oscillator(1.0); off = oscillator(1.35)
    assert res > 3 * off, (res, off)          # resonance pools
    threshold = 0.5 * res
    assert res > threshold > off              # breakthrough seat
    r_weak, r_strong = phase_lock(0.05), phase_lock(2.5)
    assert r_strong > 0.85 > r_weak, (r_weak, r_strong)
    near = coupling_k(1, -45, 20, True); far = coupling_k(15, -85, 250, True)
    assert near > far > 0
    try:
        coupling_k(1, -45, 20, False); raise AssertionError("gate open")
    except ValueError:
        pass
    print(f"PASS weighings={len(TABVLA)} wells=12+12+3=27 "
          f"resonant_energy={res:.3f} off_resonance={off:.3f} "
          f"R_weak={r_weak:.3f} R_locked={r_strong:.3f} "
          f"K_near={near} K_far={far}")

if __name__ == "__main__":
    main()
