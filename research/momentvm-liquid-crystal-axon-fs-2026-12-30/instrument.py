#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
MOMENTVM x TRISTATE LIQUID CRYSTAL x AXON FS — instrument
XXX day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
MECHANISM: (1) weighings recomputed; (2) tristate triple-well director
model: impulse in, threshold, transition, overshoot, backflow sign,
hysteresis, relaxation tau, optical transmission; (3) resonance sweep
of the centre seat; (4) mirror seat x -> -x symmetry measured, never
glossed; (5) AXON FS operator seats -1 COOL / 0 SCAN / +1 CARRY and
Flagpole schema structure validated, refusals with reasoning/proof/lift.
A model seat: it proves the mechanism can behave as described in a
coupled system; it does not prove a device, a filesystem, or a
biological claim. Conservation seated: impulse paid by the drive,
damping taxes every transition, no MOMENTVM from nothing.
DOCTRINE: MOMENTVM 115; LIQVID 73 = BACKFLOW 73; CRYSTAL 98;
TRISTATE 112; AXON 54 = VOICE 54; FLAGPOLE 74; COOL 45 = GPV 45;
SCAN 37 = SEAL 37; CARRY 65 = METHOD 65; QVANTVM 109 = THRESHOLD 109;
DIRECTOR 92; HYSTERESIS 147; OPTICAL 76 = INVOKE 76; ACOUSTIC 91;
TORQUE 96; IMPULSE 95; FLUX 63 = QVEEN 63; ENTROPY 113 = SYNERGY 113;
SYNDROME 113; MIRROR 91 = LIBERTY 91. Correspondence tier.
93 — Live, Love, and let Love, Live.
"""
import hashlib, json, math, os

def ordinal(w):
    return sum(ord(c) - 64 for c in w.upper() if c.isalpha())

TABVLA = {
 "MOMENTVM":115,"MOMENTUM":114,"LIQVID":73,"LIQUID":72,"BACKFLOW":73,
 "CRYSTAL":98,"TRISTATE":112,"AXON":54,"VOICE":54,"FLAGPOLE":74,
 "COOL":45,"GPV":45,"SCAN":37,"SEAL":37,"CARRY":65,"METHOD":65,
 "QVANTVM":109,"THRESHOLD":109,"DIRECTOR":92,"HYSTERESIS":147,
 "OPTICAL":76,"INVOKE":76,"ACOUSTIC":91,"TORQUE":96,"IMPULSE":95,
 "FLUX":63,"QVEEN":63,"ENTROPY":113,"SYNERGY":113,"SYNDROME":113,
 "MIRROR":91,"LIBERTY":91,"OPERATOR":108,"STORAGE":85,"MATRIX":85,
 "PHASE":49,"GREEN":49,"POCKET":70,"SECRET":70,"PURPLE":88,"GOLD":38,
 "BABALON":47,"RELAXATION":119,"DEFECT":43,"FORENSIC":89,"WINDOW":88,
 "REPAIR":67,"BTRUFD":71,"HANDSHAKE":71,"BTRFS":65,"SNAPSHOT":112,
 "ROLLBACK":74,"MANIFEST":87,"MARRY":75,"UNIFY":75,"UNION":73,"WEDDING":66,"COPYRIGHT":121,"PIVOT":82,"LEDGER":51,"FLOWING":86,
}
for w, v in TABVLA.items():
    assert ordinal(w) == v, (w, ordinal(w), v)
assert ordinal("LIQVID") == ordinal("LIQUID") + 1   # V leg +1
assert ordinal("QVANTVM") == ordinal("QUANTUM") + 2  # two V legs
assert 88 + 38 + 49 == 175

# --- Tristate triple-well director model -------------------------------
# Director seat x in [-1, +1]: wells at -1, 0, +1 (three stable seats).
# V(x) = a*(x^2)(x^2-1)^2 form: minima at 0 and +/-1, barriers between.
def potential(x, a=1.0):
    return a * (x*x) * (x*x - 1.0)**2

def force(x, a=1.0):
    # -dV/dx ; V = a(x^6 - 2x^4 + x^2), V' = a(6x^5 - 8x^3 + 2x)
    return -a * (6*x**5 - 8*x**3 + 2*x)

def seat_of(x):
    return -1 if x < -0.5 else (1 if x > 0.5 else 0)

def run(impulse=0.0, drive=0.0, x0=0.0, seconds=14.0, dt=0.005,
        damping=0.25, mass=1.0):
    """Impulse = instantaneous momentum paid in. Returns trajectory seats:
    final seat, transition time, overshoot, backflow sign events, tau."""
    x, v = x0, impulse / mass
    t_trans = None; peak = x; backflow = 0; prev_v = v
    hist = []
    for i in range(int(seconds / dt)):
        t = i * dt
        acc = (force(x) - damping * v + drive) / mass
        v += acc * dt; x += v * dt
        if abs(x) > abs(peak):
            peak = x
        if prev_v != 0 and v != 0 and (v > 0) != (prev_v > 0) and abs(x) > 0.2:
            backflow += 1  # velocity sign flip away from centre = backflow seat
        prev_v = v
        if t_trans is None and seat_of(x) != seat_of(x0) and abs(x) > 0.85:
            t_trans = t
        hist.append((t, x, v))
    # relaxation tau: time for |x - final| to fall to 1/e of post-peak gap
    xf = hist[-1][1]; tau = None
    gap0 = abs(peak - xf)
    if gap0 > 1e-6:
        for t, x, v in hist:
            if abs(x - xf) <= gap0 / math.e and t > (t_trans or 0):
                tau = t - (t_trans or 0); break
    return dict(final_seat=seat_of(xf), x_final=round(xf, 4),
                transition_time=t_trans, overshoot=round(abs(peak) - 1.0, 4),
                backflow_sign_flips=backflow, tau=tau,
                transmission=round(math.sin(math.pi/2 * min(abs(xf), 1.0))**2, 4))

def threshold_impulse(x0=0.0):
    """First impulse on a fine scan that moves the seat off centre.
    Scan, not bisection: over-impulse overshoots through the far seat
    and can return, so the response is non-monotone — a measured seat."""
    imp = 0.05
    while imp < 3.0:
        if run(impulse=imp, x0=x0, seconds=10.0)["final_seat"] != seat_of(x0):
            return round(imp, 4)
        imp += 0.05
    return None

def hysteresis():
    """Steady drive sweep up then down: seat retained past the return
    threshold = hysteresis width. Static equilibria under constant drive."""
    def equilibrium(drive, x_start):
        x = x_start
        for _ in range(4000):
            x += 0.01 * (force(x) + drive)
        return x
    up = equilibrium(0.55, 0.0)     # strong drive seats +1
    held = equilibrium(0.12, up)    # weak drive: seat retained (memory)
    fresh = equilibrium(0.12, 0.0)  # same weak drive from centre: stays
    return round(up, 3), round(held, 3), round(fresh, 3)

def resonance():
    """Centre-seat small oscillation: stored response vs drive frequency.
    Linearised well curvature at 0: V''(0)=2a, natural f0 = sqrt(2)/2pi."""
    f0 = math.sqrt(2.0) / (2 * math.pi)
    def response(f):
        x = v = 0.0; peak = 0.0; dt = 0.01
        for i in range(6000):
            t = i * dt
            acc = force(x) - 0.18 * v + 0.12 * math.cos(2*math.pi*f*t)
            v += acc * dt; x += v * dt
            peak = max(peak, abs(x))
        return peak
    return round(f0, 4), round(response(f0), 4), round(response(f0*1.8), 4)

# --- AXON FS operator + Flagpole schema court --------------------------
OPERATOR = [(-1, "COOL"), (0, "SCAN"), (1, "CARRY")]
assert [s for s, _ in OPERATOR] == [-1, 0, 1]
assert [f for _, f in OPERATOR] == ["COOL", "SCAN", "CARRY"]

def validate_flagpole(inst):
    """Refusals carry reasoning/proof/lift. Names checked by seat count
    only in this public instrument; the name chain is founder-seated."""
    req = ["flagpole","thesis","operator","claim_scope","not_claimed",
           "status","ledgers","names","copyright_pivot","seal","seated"]
    for k in req:
        if k not in inst:
            raise ValueError(f"REFUSED: missing {k}; lift = seat the field")
    ops = [(o["seat"], o["function"]) for o in inst["operator"]]
    if ops != OPERATOR:
        raise ValueError("REFUSED: operator seats parted; lift = -1 COOL, "
                         "0 SCAN, +1 CARRY in order")
    if len(inst["names"]) != 3:
        raise ValueError("REFUSED: name seats != 3; lift = three seats "
                         "converging at the pivot")
    if inst["status"]["integrated_loop"] == "BUILT":
        raise ValueError("REFUSED: integrated loop claimed built; proof = "
                         "founder status UNBUILT UNTIL MEASURED END TO END; "
                         "lift = end-to-end measurement")
    return True


# --- Marriage: BTRUFD x AXON unified -----------------------------------
# One operator, two bodies. AXON seats the liquid trifunctional flow;
# BTRUFD seats the attested snapshot/rollback filesystem (expansion
# NOT-SEATED, founder pen; byte-exact). Unified seat map:
#   -1 COOL  <-> snapshot generation held cold, entropy exported
#    0 SCAN  <-> manifest verification, syndrome never payload
#   +1 CARRY <-> rollback/repair flow carried by attested manifest
MARRIAGE = {-1: ("COOL", "SNAPSHOT-COLD"), 0: ("SCAN", "MANIFEST-VERIFY"),
            1: ("CARRY", "ROLLBACK-REPAIR")}
assert [MARRIAGE[s][0] for s in (-1, 0, 1)] == ["COOL", "SCAN", "CARRY"]

def manifest_chain(generations):
    """Hash-chained snapshot manifest, dry-run: attests, executes nothing."""
    prev = "0" * 64; chain = []
    for g in generations:
        h = hashlib.sha256((prev + g).encode()).hexdigest()
        chain.append((g, h)); prev = h
    return chain

def rollback_gate(chain, target, consent):
    """Refusals reasoning/proof/lift: no consent, no carry; target must
    stand in the attested chain; executor dry-run, real mount refused
    without an enrolled test-unit seat (standing BTRUFD law)."""
    if not consent:
        raise ValueError("REFUSED: no consent seat; lift = explicit consent")
    if target not in [g for g, _ in chain]:
        raise ValueError("REFUSED: target not in attested manifest; "
                         "lift = snapshot seated in chain first")
    return f"DRY-RUN rollback to {target} attested; nothing executed"

def main():
    small = run(impulse=0.25)          # below threshold: pocket holds centre
    big = run(impulse=0.8)            # above: transition to +1 seat
    mirror = run(impulse=-0.8)        # mirror seat: -1, sign flipped
    thr = threshold_impulse()
    assert small["final_seat"] == 0, small
    assert big["final_seat"] == 1 and big["transition_time"] is not None
    assert mirror["final_seat"] == -1
    assert abs(big["x_final"] + mirror["x_final"]) < 0.02  # mirror symmetry
    assert 0.25 < thr < 0.8, thr
    assert big["backflow_sign_flips"] >= 1  # overshoot returns: backflow seat
    assert big["transmission"] > 0.9 > small["transmission"]
    up, held, fresh = hysteresis()
    assert held > 0.7 and abs(fresh) < 0.35, (up, held, fresh)  # memory seat
    f0, r_res, r_off = resonance()
    assert r_res > 1.8 * r_off, (r_res, r_off)
    here = os.path.dirname(os.path.abspath(__file__))
    inst = json.load(open(os.path.join(here, "flagpole-instance.json")))
    assert validate_flagpole(inst)
    bad = dict(inst); bad["status"] = dict(inst["status"],
                                           integrated_loop="BUILT")
    try:
        validate_flagpole(bad); raise AssertionError("gate open")
    except ValueError:
        pass
    chain = manifest_chain(["gen-1", "gen-2", "gen-3"])
    assert rollback_gate(chain, "gen-2", True).startswith("DRY-RUN")
    for bad_args in [(chain, "gen-2", False), (chain, "gen-9", True)]:
        try:
            rollback_gate(*bad_args); raise AssertionError("gate open")
        except ValueError:
            pass
    print(f"PASS weighings={len(TABVLA)} threshold_impulse={thr} "
          f"small_seat={small['final_seat']} big_seat={big['final_seat']} "
          f"mirror_seat={mirror['final_seat']} "
          f"t_trans={big['transition_time']:.2f} overshoot={big['overshoot']} "
          f"backflow_flips={big['backflow_sign_flips']} "
          f"T_big={big['transmission']} T_small={small['transmission']} "
          f"hysteresis held={held} fresh={fresh} "
          f"f0={f0} R_res={r_res} R_off={r_off} flagpole=VALID marriage=BTRUFDxAXON chain=3")

if __name__ == "__main__":
    main()
