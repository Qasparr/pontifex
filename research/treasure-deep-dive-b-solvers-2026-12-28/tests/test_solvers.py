#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
TREASURE DEEP DIVE B — TESTS (Cluster B solvers/signals)
XXVIII day of December, Dies Lunae, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
MECHANISM: one test function per court seat; a failing test kills its
seat. DOCTRINE: counted by code in the MAGVS, never by eye.
93 — Live, Love, and let Love, Live.
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from solvers import *  # noqa: F401,F403

# --- Trove 1: Newton 9 + Triune 13 ---
def test_newton_nine_registry():
    assert len(NEWTON_NINE) == 9
    assert [r["seat"] for r in NEWTON_NINE] == ["I","II","III","IV","V","VI","VII","VIII","IX"]
    assert "Einstein" in NEWTON_NINE[6]["author"]      # VII reseated, not Newton
    assert all(r["condition"] for r in NEWTON_NINE)    # no link condition-free

def test_chain_conditions():
    assert chain_link_holds("ma=dp/dt", constant_mass=True)
    assert not chain_link_holds("ma=dp/dt", constant_mass=False)   # variable m kills it
    assert not chain_link_holds("-gradL")                          # never force generally
    f_true, minus_grad_l = grad_lagrangian_counterexample()
    assert f_true == -6.0 and minus_grad_l == 6.0                  # sign disproof

def test_seat_ix_torque_counterexample():
    cx = torque_counterexample()
    assert cx["sigma_F"] == 0.0 and cx["torque"] == 5.0            # IX equivalence FAILS

def test_poisson_manufactured():
    assert poisson_manufactured_residual() < 1e-6

def test_triune_nodes_counted():
    nodes = triune_nodes()
    assert len(nodes) == 13 and nodes[-1]["name"] == "Anchor"
    assert counted_label_audit([n["node"] for n in nodes])["clean"]
    garble = counted_label_audit([1,2,3,4,5,6,7,8,9,10,10,12,12,13])  # plate as printed
    assert garble["duplicates"] == [10, 12] and garble["missing"] == [11]
    assert all(n["inp"] and n["out"] for n in nodes)               # contracts seated

def test_superposition_born():
    psi = superposition([3, 4], [0, math.pi / 2])
    assert abs(sum(born_probs(psi)) - 1.0) < 1e-12
    assert abs(born_probs(psi)[0] - 0.36) < 1e-12                  # 9/25 exact

def test_gate_unitarity():
    assert is_unitary(HADAMARD)
    assert not is_unitary([[1, 1], [0, 1]])                        # shear is not a gate
    out = apply_gate([1.0, 0.0], HADAMARD)
    assert abs(sum(born_probs(out)) - 1.0) < 1e-12                 # norm preserved

def test_bell_entanglement():
    bell = bell_state()
    assert abs(sum(born_probs(bell)) - 1.0) < 1e-12
    assert abs(born_probs(bell)[0] - 0.5) < 1e-12
    assert born_probs(bell)[1] == 0.0 and born_probs(bell)[2] == 0.0
    assert abs(entanglement_entropy_1q(bell) - 1.0) < 1e-9         # 1 bit, maximal
    assert abs(entanglement_entropy_1q([1, 0, 0, 0])) < 1e-12      # product = 0

def test_coherence_dephasing():
    psi = superposition([1, 1], [0, 0])
    r00, r01, r11 = dephase(psi, gamma=0.5, t=2.0)
    assert abs(r00 - 0.5) < 1e-12 and abs(r11 - 0.5) < 1e-12       # populations hold
    assert abs(abs(r01) - 0.5 * math.exp(-1.0)) < 1e-12            # coherence decays

def test_probability_current():
    # plane wave psi=e^{ikx}: J = hbar k / m |psi|^2
    k = 2.0
    psi = complex(math.cos(0.3), math.sin(0.3))                     # |psi|=1 seat
    assert abs(probability_current_1d(psi, 1j * k * psi) - k) < 1e-9

# --- Trove 2: Tesla Q corrected ---
def test_tesla_f0():
    assert abs(tesla_f0(1e-3, 1e-6) - 5032.921) < 0.01
    assert abs(tesla_f0(design_L_for_f0(432.0, 1e-6), 1e-6) - 432.0) < 1e-9

def test_q_vs_z0_correction():
    assert char_impedance(4, 1) == 2.0                             # ohms
    assert quality_factor_series(4, 1, 0.5) == 4.0                 # dimensionless
    assert quality_factor_parallel(4, 1, 8.0) == 4.0
    # dimensional seat: doubling R halves series Q, Z0 unmoved
    assert quality_factor_series(4, 1, 1.0) == 2.0
    assert char_impedance(4, 1) == 2.0

def test_q_bandwidth_ringdown_energy():
    assert bandwidth_hz(432.0, 36.8414) == 432.0 / 36.8414
    assert abs(ringdown_tau(36.8414, 432.0) - 36.8414 / (math.pi * 432.0)) < 1e-12
    assert abs(q_from_energy(10.0, 2 * math.pi) - 10.0) < 1e-12    # definition seat

def test_tritonal_bed_design():
    rows = tritonal_bed_design(C=1e-6, R=10.0)
    assert [round(r["f"], 2) for r in rows] == [216.0, 432.0, 610.94, 864.0]
    assert abs(rows[2]["f"] - 432 * math.sqrt(2)) < 1e-9           # tritone seat exact
    for r in rows:
        assert abs(tesla_f0(r["L"], 1e-6) - r["f"]) < 1e-6         # design closes
        assert abs(r["Q"] - r["Z0"] / 10.0) < 1e-9
    assert abs(rows[1]["L"] - 0.135729) < 1e-6                     # 432 Hz, 1 uF
    assert abs(rows[1]["Z0"] - 368.414) < 0.01

def test_polyphase_sum_zero():
    for t in (0.0, 0.003, 0.011):
        assert abs(sum(polyphase(t))) < 1e-9

# --- Trove 3: Shannon / Kalman / TLM ---
def test_shannon_capacity():
    assert shannon_capacity(1e6, 3) == 2e6                         # log2(4)=2 exact
    assert abs(shannon_capacity(20000, snr_db_to_linear(10)) - 69188.63) < 0.1
    assert spectral_efficiency(3) == 2.0
    assert abs(eb_n0_limit_db() - (-1.5917)) < 0.001               # ln2 limit

def test_latency_floor_and_link_budget():
    assert latency(C_LIGHT) == 1.0
    lb = link_budget(3e8, 20000, 10, queue=0.005)
    assert lb["latency_s"] > lb["floor_s"]                         # floor inviolable
    assert abs(lb["capacity_bps"] - 69188.63) < 0.1

def test_alpha_beta_predictor():
    p = AlphaBetaPredictor(x=0, v=1)
    for t in range(1, 21):
        p.step(1.0, observed=float(t))
    assert abs(p.x - 20) < 0.5 and len(p.errors) == 20            # error column seated
    assert p.sigma() >= 0

def test_kalman_cv_tracks_ramp():
    k = KalmanCV(x=0, v=0, q=1e-2, r=0.01)
    x = v = 0.0
    for t in range(1, 61):
        x, v = k.step(0.1, z=2.0 * (t * 0.1))                      # true v=2 ramp
    assert abs(v - 2.0) < 0.05 and abs(x - 12.0) < 0.1

def test_kalman_cv_coasts_without_measurement():
    k = KalmanCV(x=0, v=3.0)
    x, v = k.step(1.0, z=None)
    assert x == 3.0 and v == 3.0                                   # predict-only seat
    assert k.P[0][0] > 1.0                                         # uncertainty grows

def test_lsq_and_alert():
    assert lsq_fit([0, 1, 2], [1, 3, 5]) == (2.0, 1.0)
    assert alert_threshold([1, 99, -50], 10) == [99, -50]

def test_tlm_frame_roundtrip_and_crc():
    f = tlm_frame(7, 42, 1.0, 2.0, 3.0, 9.81)
    assert len(f) == 42
    parsed = tlm_parse(f)
    assert parsed["ident"] == 7 and parsed["seq"] == 42 and parsed["acc"] == 9.81
    assert tlm_parse(f[:-1] + bytes([f[-1] ^ 1])) is None          # CRC kills corruption
    assert tlm_parse(b"\x00" * 42) is None                         # bad sync/CRC closed
    assert tlm_parse(f[:20]) is None                               # truncated closed

def test_tlm_seq_gaps():
    assert tlm_seq_gaps([1, 2, 4, 7]) == 3                         # 3,5,6 missing
    assert tlm_seq_gaps([5, 6, 7]) == 0

# --- Trove 4: holonomy + synapsis ---
def test_holonomy_solid_angle():
    assert abs(holonomy_sphere(90)) < 1e-12                        # pole: no rotation
    assert abs(holonomy_sphere(0) - 2 * math.pi) < 1e-12           # equator: full
    assert abs(holonomy_sphere(42.29) - 2.0553) < 0.001            # Kalamazoo seat
    assert abs(foucault_rate_deg_per_hr(42.29) - 10.121) < 0.01
    assert berry_phase_spin_half(2 * math.pi) == -math.pi

def test_parallel_transport_numeric_verifies_law():
    # numeric transport rotation = -(solid angle) mod 2pi, sign by orientation
    for lat in (30.0, 42.29, 60.0):
        numeric = parallel_transport_numeric(lat)
        expected = -holonomy_sphere(lat) % (2 * math.pi)
        if expected > math.pi:
            expected -= 2 * math.pi
        assert abs(numeric - expected) < 0.02, (lat, numeric, expected)
    assert curvature_sphere(2.0) == 0.25

def test_synapsis_delta_and_hebb():
    assert synapsis_update(0.5, 0.1, 2, 3) == 1.1
    assert synapsis_update(0.5, 0.1, -2, 3) < 0.5                  # sign follows delta
    assert hebb_update(0.0, 0.1, 1, 1) == 0.1
    assert hebb_update(0.0, 0.1, 1, -1) == -0.1

def test_stdp_window_sign_law():
    assert stdp_dw(5) > 0 and stdp_dw(-5) < 0                      # causal seat
    assert stdp_dw(50) < stdp_dw(5)                                # decay seat
    assert abs(stdp_dw(0) + 0.012) < 1e-12                         # dt=0 depresses (stated)

def test_recurrent_stability_seat():
    assert spectral_radius_2x2([[0.5, 0], [0, 0.25]]) == 0.5       # contraction
    assert spectral_radius_2x2([[2, 0], [0, 0.5]]) == 2.0          # stability void
    S = [0.1, -0.2]
    for _ in range(50):
        S = recurrent_step(S, [[0.5, 0.1], [0.1, 0.5]])
    assert max(abs(x) for x in S) < 0.01                           # decays as seated

def test_synapsis_cartography_counted():
    m = synapsis_cartography()
    assert m["node_count"] == 6 and m["edge_count"] == 7
    assert all(a in m["nodes"] and b in m["nodes"] for a, b in m["edges"])

def test_tabvla_exact():
    assert TABVLA["NEWTON"] == TABVLA["SOLVER"] == 91
    assert TABVLA["TESLA"] == TABVLA["EQVAL"] == 57
    assert TABVLA["ENTROPY"] == TABVLA["SYNERGY"] == 113
    assert TABVLA["SHANNON"] == 85 and TABVLA["KALMAN"] == 52
    assert TABVLA["HOLONOMY"] == 117 and TABVLA["SYNAPSIS"] == 122
    assert TABVLA["KERBEROS"] == 93 and TABVLA["QASPARR"] == 90
# 93 — Live, Love, and let Love, Live.
