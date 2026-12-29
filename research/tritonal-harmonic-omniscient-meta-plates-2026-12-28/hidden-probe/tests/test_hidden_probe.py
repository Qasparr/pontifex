#!/usr/bin/env python3
# 93 — tests for the Hidden Engineering Treasure Probe instruments.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (-ARR).
# Scientific Illuminism — every treasure falsifiable; a failing test kills its seat.
import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from hidden_probe import *

def test_keyrings():
    assert keyring_allows("MASTER", "policy")
    assert not keyring_allows("USER", "policy")
    assert not keyring_allows("GUEST", "fabric", now=0, expires=10)
    assert keyring_allows("GUEST", "avf_guest_chamber", now=5, expires=10)
    assert not keyring_allows("GUEST", "avf_guest_chamber", now=11, expires=10)
    assert not keyring_allows("GUEST", "avf_guest_chamber")  # no expiry = no guest
def test_guest_chamber():
    assert guest_isolated()
    s = GuestSession({"x": 1}); s.exit(); assert s.purged and s.data == {}
def test_dns_egress_audit():
    d = SplitHorizonDNS(); d.add("USER", "house", "10.0.0.2"); d.add("MASTER", "house", "10.0.0.1")
    assert d.query("USER", "house") != d.query("MASTER", "house")
    assert d.query("GUEST", "house") is None
    assert not egress_allowed("vendor.example") and egress_allowed("local", ("local",))
    a = AuditChain(); a.append("measure"); a.append("sign"); assert a.verify()
    a.rows[0]["event"] = "tamper"; assert not a.verify()
def test_counted_labels():
    # the plates' own garbles, caught by code
    assert counted_label_audit([1,2,3,4,5,6,7,8,9,10,10,12,12,13])["duplicates"] == [10, 12]
    assert counted_label_audit([1,2,3,4,5,6,7,8,9,10,10,12,12,13])["missing"] == [11]
    assert counted_label_audit(ring_labels())["clean"]
    assert binding_strip()[-1] == "BP-13" and len(binding_strip()) == 13
    assert len(FACES_12) == 12 and len(set(FACES_12)) == 12
    assert measure_sign_verify(b"plate")["verify"]
def test_newton():
    assert equilibrium([5, -5]) and accel(10, 2) == 5
    assert abs(gravitation(1, 1, 1) - G) < 1e-20
    assert gravitation(1, 1, 2) == gravitation(1, 1, 1) / 4   # double distance, quarter force
    assert weight(1) == 9.81 and momentum(2, 3) == 6
    assert impulse(10, 0.5) == 5 and abs(impulse_integral([(0,0),(1,10),(2,0)]) - 10) < 1e-9
    assert kinetic(2, 2) == 4 and kinetic(2, 4) == 4 * kinetic(2, 2)
    assert abs(potential(1, 10) - 98.1) < 1e-9
    M, R = 5.972e24, 6.371e6
    assert abs(gravity_field(M, R) - 9.81) < 0.02
    assert abs(orbital_velocity(M, R) - 7905) < 30
    assert kepler_period(M, 4*R) / kepler_period(M, R) == 8.0  # T^2 ~ r^3
    assert centripetal(10, 5) == 20 and gravity_gradient(M, R) < 0
    fx, fy = vector_decompose(10, 30); assert abs(vector_compose(fx, fy)[0] - 10) < 1e-9
    y, v, a = falling_apple(2.0); assert abs(y + 19.62) < 1e-9 and abs(v - 19.62) < 1e-9
    assert abs(force_from_potential(lambda x: 3*x*x, 2.0) + 12) < 1e-4   # F=-grad V
    assert friction_threshold(5, 10, 1) == 0 and friction_threshold(20, 10, 2) == 5
def test_tesla_shannon():
    assert abs(tesla_f0(1e-3, 1e-6) - 5032.9) < 1
    assert char_impedance(4, 1) == 2                          # ohms, not Q
    assert quality_factor(4, 1, 0.5) == 4                     # Q=(1/R)sqrt(L/C)
    assert abs(sum(polyphase(0.003))) < 1e-9                  # 3-phase sums to zero
    assert [digital_root(n) for n in (3, 6, 9, 18, 27)] == [3, 6, 9, 9, 9]
    assert shannon_capacity(1e6, 3) == 2e6
    assert latency(C_LIGHT) == 1.0 and latency(0, queue=0.1) == 0.1
def test_holonomy_synapsis_predictive_telemetry():
    assert abs(holonomy_sphere(90)) < 1e-12                  # pole loop: no rotation
    assert abs(holonomy_sphere(0) - 2*math.pi) < 1e-12
    assert synapsis_update(0.5, 0.1, 2, 3) == 1.1
    assert len(recurrent_step([0.1, -0.2], [[1, 0], [0, 1]])) == 2
    p = AlphaBetaPredictor(x=0, v=1)
    for t in range(1, 21): p.step(1.0, observed=float(t))
    assert abs(p.x - 20) < 0.5 and p.sigma() >= 0
    k = Kalman1D()
    for _ in range(50): est = k.update(5.0)
    assert abs(est - 5.0) < 0.1
    slope, intercept = lsq_fit([0, 1, 2], [1, 3, 5]); assert slope == 2 and intercept == 1
    assert alert_threshold([1, 99, -50], 10) == [99, -50]
    f = tlm_frame(0xEB90, 7, 1.0, 2.0, 3.0, 9.81); assert tlm_verify(f)
    assert not tlm_verify(f[:-1] + bytes([f[-1] ^ 1]))
def test_triune():
    psi = superposition([1, 1], [0, math.pi/2])
    assert abs(sum(abs(c)**2 for c in psi) - 1) < 1e-12
    assert sum(bell_state_probs().values()) == 1.0
    nodes = triune_nodes(); assert len(nodes) == 13 and nodes[-1]["name"] == "Anchor"
    assert ZERO_POINT == frozenset({0, 2})
    assert abrahadabra() == 418 and ordinal("TESLA") == ordinal("EQVAL") == 57
    assert ordinal("INVOKE") == ordinal("REVOKE") == 76
    assert fourfold()["square"] == 1 and "Einstein" in NEWTON_NINE[6]
def test_cyber():
    assert len(TEAM) == 9 and LIFECYCLE[0] == "PLAN" and LIFECYCLE[-1] == "IMPROVE"
    assert "BLAKE3" in STORAGE["hash"] and "Merkle Tree" in STORAGE["index"]
    assert merkle_root([b"a", b"b"]) != merkle_root([b"a", b"c"])
    blocks = [b"\x01\x02", b"\x03\x04"]; par = xor_parity(blocks)
    assert xor_parity([blocks[0], par]) == blocks[1]          # rebuild lost block
    assert threat_momentum(3, 4) == 12 and percentile([1,2,3,4,100], 95) > 4
    assert DES_BITS == 56 and keyspace_bits(26, 8) > 37
def test_equal_triumph_phantom():
    assert jain_fairness([1, 1, 1]) == 1.0 and jain_fairness([1, 0, 0]) < 0.4
    assert synergy_score([1, 2], 4) == 1                      # whole exceeds parts
    assert roman("MDCCLXXVI") == 1776 and len(PIPELINE_5) == 5
    assert abs(pendulum_period(1) - 2.006) < 0.01
    assert abs(organ_pipe_length(432) - 343/1728) < 1e-9
    assert overtones(100, 3) == [100, 200, 300]
    assert lever_interlock(True, False)["open"] == "scorpion"
    assert lever_interlock(True, True)["held"] and lever_interlock(False, False)["held"]
    g = {"foyer": ["cellars"], "cellars": ["lake"], "lake": ["phantom_house"]}
    assert passage_route(g, "foyer", "phantom_house")[-1] == "phantom_house"
    assert box5_allows("ERIK") and not box5_allows("GUEST") and len(OPERA_LEVELS) == 5
def test_calling_helm():
    c = Calling("binding-1")
    assert not c.advance("PROVOKE", "binding-1")              # correct order enforced
    assert c.advance("INVOKE", "binding-1")
    assert not c.advance("PROVOKE", "false-binding")          # Kerberos: cannot pass
    assert c.advance("PROVOKE", "binding-1") and c.advance("ENVOKE", "binding-1")
    assert c.revoke("binding-1") and c.stage == 0
    assert STEWARDSHIP == ["HOLD", "TEND", "RECORD", "SHARE", "TRANSMIT"]
    assert len(INVENTORY) == 8 and len(ROLLS) == 3 and COURSE["NORTH"] == "Keep"
    assert unrecorded_assets(INVENTORY, INVENTORY[:6]) == INVENTORY[6:]
    assert phi_check(PHI, 1) and not phi_check(2, 1)
# 93 — Live, Love, and let Love, Live.
