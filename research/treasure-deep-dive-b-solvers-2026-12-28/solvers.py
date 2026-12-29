#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
TREASURE DEEP DIVE B — SOLVER / SIGNAL TROVES (Cluster B)
XXVIII day of December, Dies Lunae, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2
MECHANISM: four solver/signal troves from the prior 116 treasures, one
at a time — (1) Newton system upgraded to 9 + Triune Flowing quantum
circuit 13 nodes, (2) Tesla resonance Q corrected, (3) Shannon /
predictive-Kalman / TLM frame, (4) holonomy + synapsis cartography.
Every seat is a computable function with a falsifier in tests/.
DOCTRINE: analogy never printed as identity; a FAIL ships reasoning,
proof, and lift, or it prints as OBJECTION. Literal reading is the seat.
93 — Live, Love, and let Love, Live.
"""
import cmath
import math
import struct
import zlib

G = 6.67430e-11          # CODATA 2018, m^3 kg^-1 s^-2
C_LIGHT = 299792458.0    # exact SI, m/s

# =====================================================================
# TROVE 1 — NEWTON SYSTEM UPGRADED TO 9 + TRIUNE CIRCUIT 13 NODES
# Treasures 49-55. Registry I-IX, each link condition-checked.
# =====================================================================
# MECHANISM: the nine seats as data, so attribution/conditions are
# machine-auditable, not prose. DOCTRINE: VII is Einstein 1905; printing
# it as Newton FAILS attribution (proof in MAGVS §I, lift = reseat).
NEWTON_NINE = [
    dict(seat="I",    eq="F = ma",                       author="Newton 1687",
         condition="inertial frame; constant m (else F = dp/dt)"),
    dict(seat="II",   eq="F = G m1 m2 / r^2",            author="Newton 1687",
         condition="point masses or spherically symmetric bodies; weak field"),
    dict(seat="III",  eq="F = -grad V",                  author="Lagrange/Hamilton form",
         condition="conservative force; V time-independent"),
    dict(seat="IV",   eq="F = dp/dt",                    author="Newton 1687 (Lex II)",
         condition="general form; p = gamma m v relativistically"),
    dict(seat="V",    eq="F = m d2x/dt2",                author="Newton 1687",
         condition="constant m; = I only then"),
    dict(seat="VI",   eq="F12 = -F21",                   author="Newton 1687 (Lex III)",
         condition="instantaneous interaction; field momentum otherwise"),
    dict(seat="VII",  eq="E = mc^2",                     author="Einstein 1905, NOT Newton",
         condition="rest energy; E^2 = (pc)^2 + (mc^2)^2 in motion"),
    dict(seat="VIII", eq="laplacian Phi = 4 pi G rho",   author="Poisson 1813",
         condition="Phi = -GM/r sign convention; Newtonian gravity"),
    dict(seat="IX",   eq="Sigma F = 0 <=> dL/dt = 0",    author="plate claim",
         condition="FAILS as equivalence: torque tau = dL/dt is independent"),
]

def chain_link_holds(link, *, constant_mass=True, conservative=True,
                     weak_field=True, inertial=True):
    """MECHANISM: unified chain F=ma=Gm1m2/r^2=-gradV=dp/dt holds link by
    link only under stated conditions. DOCTRINE: unconditional chain
    FAILS (treasure 53); each link names its killing condition."""
    table = {
        "ma=dp/dt": constant_mass,
        "ma=gravitation": weak_field and inertial,
        "gravitation=-gradV": conservative,
        "-gradL": False,   # -grad L is not force generally: L=T-V, grad mixes
    }
    return table[link]

def torque_counterexample():
    """MECHANISM: pure couple — two equal opposite forces offset by d:
    Sigma F = 0 exactly, torque tau = F*d != 0, so dL/dt != 0. This is
    the constructive disproof of seat IX read literally."""
    F, d = 10.0, 0.5
    return dict(sigma_F=F - F, torque=F * d)   # 0.0 and 5.0 N m

def grad_lagrangian_counterexample():
    """MECHANISM: free particle L = (1/2) m v^2 has grad_x L = 0 while a
    particle in V(x)=kx^2/2 has F=-kx; -grad_x L = +kx != F. Sign kills
    the '-grad L' chain link. Returns (F_true, minus_grad_L) at x=2,k=3."""
    k, x = 3.0, 2.0
    return -k * x, +k * x      # -6 vs +6: opposite, not equal

def poisson_manufactured_residual(n=201):
    """MECHANISM: manufactured solution Phi=x^2 => laplacian=2 exactly;
    stencil residual vs 4 pi G rho with rho=2/(4 pi G) must vanish.
    DOCTRINE: treasure 55 verified by construction, not assertion."""
    dx = 1.0 / (n - 1)
    phi = [(i * dx) ** 2 for i in range(n)]
    rho = 2.0 / (4 * math.pi * G)
    return max(abs((phi[i-1] - 2*phi[i] + phi[i+1]) / dx**2 - 4*math.pi*G*rho)
               for i in range(1, n - 1))

# --- Triune Flowing quantum circuit: 13 nodes = 12 ring + 1 anchor ---
# MECHANISM: node taxonomy as pipeline stages with input/output
# contracts (treasure 50); labels generated 1..13 so the plate's
# duplicated 10/12, missing 11 (treasure 49 FAILS as labelled) cannot
# recur. DOCTRINE: counted by code, never by eye.
TRIUNE_NODES = [
    ("psi",       "state vector in",      "amplitudes out"),
    ("Qubit",     "basis |0>,|1>",        "2-level system"),
    ("Phase",     "relative phase phi",   "interference term"),
    ("Gate U",    "unitary U, U+U=I",     "rotated state"),
    ("Entangle",  "product state",        "non-separable state"),
    ("Measure",   "amplitudes",           "Born probabilities |c|^2"),
    ("Coherence", "off-diagonal rho_ij",  "dephasing rate"),
    ("Superpose", "basis states",         "sum c_n |n>, sum|c|^2=1"),
    ("Field",     "mode operators",       "field state"),
    ("Flow J",    "probability current",  "continuity d rho/dt + div J = 0"),
    ("Node X",    "crossing seat",        "routing decision"),
    ("Topology",  "winding / braid class","protected invariant"),
    ("Anchor",    "reference frame",      "phase + label origin (node 13)"),
]

def triune_nodes():
    return [dict(node=i + 1, name=n, inp=a, out=b)
            for i, (n, a, b) in enumerate(TRIUNE_NODES)]

def counted_label_audit(labels):
    dup = sorted({x for x in labels if labels.count(x) > 1})
    missing = [i for i in range(1, max(labels) + 1) if i not in labels] if labels else []
    return dict(count=len(labels), duplicates=dup, missing=missing,
                distinct=len(set(labels)), clean=not dup and not missing)

def superposition(coeffs, phases):
    """MECHANISM: Phi = sum c_n e^{i phi_n} |n>, normalised so
    sum |c_n|^2 = 1 (treasure 51 corrected seat)."""
    norm = math.sqrt(sum(abs(c) ** 2 for c in coeffs))
    if norm == 0:
        raise ValueError("zero state has no normalisation")
    return [c / norm * cmath.exp(1j * p) for c, p in zip(coeffs, phases)]

def born_probs(state):
    return [abs(c) ** 2 for c in state]

def apply_gate(state, U):
    """MECHANISM: 2x2 unitary on a 1-qubit state; unitarity checked by
    caller via is_unitary. DOCTRINE: a non-unitary 'gate' is not a gate."""
    return [U[0][0]*state[0] + U[0][1]*state[1],
            U[1][0]*state[0] + U[1][1]*state[1]]

def is_unitary(U, tol=1e-9):
    # U+ U = I entrywise for 2x2
    for i in range(2):
        for j in range(2):
            s = sum(U[k][i].conjugate() * U[k][j] for k in range(2))
            if abs(s - (1.0 if i == j else 0.0)) > tol:
                return False
    return True

HADAMARD = [[1/math.sqrt(2), 1/math.sqrt(2)],
            [1/math.sqrt(2), -1/math.sqrt(2)]]

def bell_state():
    """MECHANISM: H on qubit A then CNOT: (|00>+|11>)/sqrt2, built by
    matrix action on the 4-vector, not asserted. Returns amplitudes."""
    s = [1.0, 0.0, 0.0, 0.0]                       # |00>
    h = 1 / math.sqrt(2)
    s = [h*s[0] + h*s[2], h*s[1] + h*s[3],         # H on A
         h*s[0] - h*s[2], h*s[1] - h*s[3]]
    s = [s[0], s[1], s[3], s[2]]                   # CNOT A->B swaps |10>,|11>
    return s

def entanglement_entropy_1q(state4):
    """MECHANISM: reduced density matrix of qubit A, von Neumann entropy
    in bits: 0 = product, 1 = maximally entangled (Bell)."""
    rho = [[0j, 0j], [0j, 0j]]
    for a in range(2):
        for ap in range(2):
            rho[a][ap] = sum(state4[2*a+b] * state4[2*ap+b].conjugate()
                             for b in range(2))
    tr = rho[0][0] + rho[1][1]
    det = rho[0][0]*rho[1][1] - rho[0][1]*rho[1][0]
    disc = max(0.0, (tr/2)**2 - det.real)
    evals = [ (tr/2).real + math.sqrt(disc), (tr/2).real - math.sqrt(disc) ]
    return -sum(e * math.log2(e) for e in evals if e > 1e-15)

def dephase(state, gamma, t):
    """MECHANISM: coherence seat — off-diagonal decays e^{-gamma t};
    populations untouched. Returns (rho00, rho01, rho11)."""
    r01 = state[0] * state[1].conjugate() * math.exp(-gamma * t)
    return abs(state[0])**2, r01, abs(state[1])**2

def probability_current_1d(psi, dpsi_dx, hbar=1.0, m=1.0):
    """MECHANISM: Flow J seat — J = (hbar/m) Im(psi* dpsi/dx);
    continuity d rho/dt + dJ/dx = 0 is the falsifier."""
    return (hbar / m) * (psi.conjugate() * dpsi_dx).imag

# =====================================================================
# TROVE 2 — TESLA RESONANCE, Q CORRECTED (treasures 75-77)
# =====================================================================
# MECHANISM: f0 = 1/(2 pi sqrt(LC)); Z0 = sqrt(L/C) OHMS (characteristic
# impedance); series Q = (1/R) sqrt(L/C) = Z0/R DIMENSIONLESS; parallel
# Q = R sqrt(C/L) = R/Z0. DOCTRINE: plate printing sqrt(L/C) AS Q FAILS
# dimensionally (ohms != dimensionless) — proof + lift in MAGVS §II.
def tesla_f0(L, C):
    return 1.0 / (2 * math.pi * math.sqrt(L * C))

def char_impedance(L, C):
    return math.sqrt(L / C)                    # Z0, ohms — NOT Q

def quality_factor_series(L, C, R):
    return char_impedance(L, C) / R            # dimensionless

def quality_factor_parallel(L, C, R):
    return R / char_impedance(L, C)            # dimensionless

def bandwidth_hz(f0, Q):
    return f0 / Q                              # half-power bandwidth

def ringdown_tau(Q, f0):
    """Amplitude 1/e time: tau = 2Q/omega0 = Q/(pi f0)."""
    return Q / (math.pi * f0)

def q_from_energy(stored, dissipated_per_cycle):
    """Q = 2 pi * stored / dissipated-per-cycle (definition seat)."""
    return 2 * math.pi * stored / dissipated_per_cycle

def design_L_for_f0(f0, C):
    """MECHANISM: Resonantia bed design — L that resonates at f0 with C."""
    return 1.0 / ((2 * math.pi * f0) ** 2 * C)

TRITONAL_BED = [216.0, 432.0, 432.0 * math.sqrt(2), 864.0]  # 610.940... seat

def tritonal_bed_design(C=1e-6, R=10.0):
    """MECHANISM: per-bed-seat L, Z0, series Q, bandwidth, ringdown.
    DOCTRINE: 432 path is house seat 6B (decided), tier CONSTRUCTED as
    tuning doctrine; the LC arithmetic is ATTESTED physics."""
    rows = []
    for f in TRITONAL_BED:
        L = design_L_for_f0(f, C)
        Q = quality_factor_series(L, C, R)
        rows.append(dict(f=f, L=L, Z0=char_impedance(L, C), Q=Q,
                         bw=bandwidth_hz(f, Q), tau=ringdown_tau(Q, f)))
    return rows

def polyphase(t, f=60.0):
    return [math.sin(2*math.pi*f*t - k*2*math.pi/3) for k in range(3)]

# =====================================================================
# TROVE 3 — SHANNON / PREDICTIVE-KALMAN / TLM FRAME (43-48)
# =====================================================================
# MECHANISM: C = B log2(1+SNR) bits/s, SNR linear. DOCTRINE: any
# throughput claim above C at given (B,SNR) FAILS by theorem, not taste.
def shannon_capacity(bandwidth, snr_linear):
    return bandwidth * math.log2(1 + snr_linear)

def snr_db_to_linear(db):
    return 10 ** (db / 10)

def spectral_efficiency(snr_linear):
    return math.log2(1 + snr_linear)           # bits/s/Hz

def eb_n0_limit_db():
    """Shannon limit Eb/N0 >= ln 2 = -1.59 dB as spectral efficiency -> 0."""
    return 10 * math.log10(math.log(2))

def latency(distance, queue=0.0, processing=0.0, serialization=0.0):
    """Treasure 45 PARTED: plate d/c+queue is first-order; processing +
    serialization seats added. Floor d/c is inviolable."""
    return distance / C_LIGHT + queue + processing + serialization

def link_budget(distance, bandwidth, snr_db, queue=0.0):
    """Orbital-mesh hop seat (treasure 46): capacity + latency per hop."""
    return dict(capacity_bps=shannon_capacity(bandwidth, snr_db_to_linear(snr_db)),
                latency_s=latency(distance, queue=queue),
                floor_s=distance / C_LIGHT)

class AlphaBetaPredictor:
    """MECHANISM: integrate -> extrapolate -> correct with telemetry;
    error column + sigma are mandatory seats (treasure 43)."""
    def __init__(self, x=0.0, v=0.0, alpha=0.6, beta=0.2):
        self.x, self.v, self.alpha, self.beta, self.errors = x, v, alpha, beta, []
    def step(self, dt, observed=None):
        self.x += self.v * dt
        if observed is not None:
            err = observed - self.x
            self.errors.append(err)
            self.x += self.alpha * err
            self.v += self.beta * err / dt
        return self.x
    def sigma(self):
        if len(self.errors) < 2:
            return 0.0
        mu = sum(self.errors) / len(self.errors)
        return math.sqrt(sum((e - mu) ** 2 for e in self.errors) / len(self.errors))

class KalmanCV:
    """MECHANISM: 2-state constant-velocity Kalman filter [x, v],
    F=[[1,dt],[0,1]], H=[1,0], process noise q (accel spectral density
    seat), measurement noise r. Hand-rolled 2x2 algebra, stdlib only.
    DOCTRINE: optimal linear estimator under Gaussian seats; alpha-beta
    is its steady-state special case."""
    def __init__(self, x=0.0, v=0.0, p=1.0, q=1e-3, r=0.01):
        self.x, self.v = x, v
        self.P = [[p, 0.0], [0.0, p]]
        self.q, self.r = q, r
    def step(self, dt, z=None):
        # predict
        self.x = self.x + self.v * dt
        P = self.P
        # P = F P F^T + Q, Q = q*[[dt^4/4, dt^3/2],[dt^3/2, dt^2]]
        a = P[0][0] + dt * (P[1][0] + P[0][1]) + dt*dt * P[1][1] + self.q * dt**4 / 4
        b = P[0][1] + dt * P[1][1] + self.q * dt**3 / 2
        c = P[1][0] + dt * P[1][1] + self.q * dt**3 / 2
        d = P[1][1] + self.q * dt*dt
        self.P = [[a, b], [c, d]]
        if z is None:
            return self.x, self.v
        S = self.P[0][0] + self.r
        K = [self.P[0][0] / S, self.P[1][0] / S]
        innov = z - self.x
        self.x += K[0] * innov
        self.v += K[1] * innov
        P = self.P
        self.P = [[(1-K[0])*P[0][0], (1-K[0])*P[0][1]],
                  [P[1][0] - K[1]*P[0][0], P[1][1] - K[1]*P[0][1]]]
        return self.x, self.v

def lsq_fit(xs, ys):
    n = len(xs); mx, my = sum(xs)/n, sum(ys)/n
    slope = sum((x-mx)*(y-my) for x, y in zip(xs, ys)) / sum((x-mx)**2 for x in xs)
    return slope, my - slope * mx

def alert_threshold(values, limit):
    return [v for v in values if abs(v) > limit]

# --- TLM mini-frame v2: SYNC/ID/SEQ/TIME/POS/VEL/ACC/CHK (CRC-32) ---
TLM_SYNC = 0xEB90
def tlm_frame(ident, seq, t, pos, vel, acc):
    """MECHANISM: fixed 2+2+2+8+8+8+8+4 = 42-byte frame, big-endian,
    CRC-32 over all preceding bytes. SEQ added over v1 so dropped
    frames are countable, not silent."""
    body = struct.pack(">HHHdddd", TLM_SYNC, ident, seq, t, pos, vel, acc)
    return body + struct.pack(">I", zlib.crc32(body) & 0xFFFFFFFF)

def tlm_parse(frame):
    """Returns dict or None on bad sync/length/CRC — fail-closed."""
    if len(frame) != 42:
        return None
    body, chk = frame[:-4], struct.unpack(">I", frame[-4:])[0]
    if zlib.crc32(body) & 0xFFFFFFFF != chk:
        return None
    sync, ident, seq, t, pos, vel, acc = struct.unpack(">HHHdddd", body)
    if sync != TLM_SYNC:
        return None
    return dict(sync=sync, ident=ident, seq=seq, t=t, pos=pos, vel=vel, acc=acc)

def tlm_seq_gaps(seqs):
    """Count missing sequence numbers in a received run (mod nothing:
    SEQ wraps at 65536, stated tolerance)."""
    if not seqs:
        return 0
    seen = set(seqs)
    return sum(1 for s in range(min(seqs), max(seqs) + 1) if s not in seen)

# =====================================================================
# TROVE 4 — HOLONOMY + SYNAPSIS CARTOGRAPHY (treasures 40-42)
# =====================================================================
# MECHANISM: parallel transport around a latitude loop on the unit
# sphere rotates a tangent vector by the enclosed solid angle
# Omega = 2 pi (1 - sin lat). DOCTRINE: path-dependence IS the seat;
# a closed loop returning identity where curvature != 0 falsifies.
def holonomy_sphere(lat_deg):
    return 2 * math.pi * (1 - math.sin(math.radians(lat_deg)))

def foucault_rate_deg_per_hr(lat_deg):
    """Earth-rate seat: 15.041 deg/hr * sin(lat); same sin(lat) law as
    holonomy, complementary reading (Omega vs precession)."""
    return 15.041 * math.sin(math.radians(lat_deg))

def berry_phase_spin_half(solid_angle):
    """Spin-1/2 Berry phase = -Omega/2 (sign = convention, magnitude law)."""
    return -solid_angle / 2

def parallel_transport_numeric(lat_deg, steps=720):
    """MECHANISM: integrate parallel transport of a tangent vector around
    the latitude circle by projection steps (no formula assumed);
    returns rotation angle vs initial vector, signed. Verifies the
    solid-angle law by construction."""
    lat = math.radians(lat_deg)
    # point on sphere, tangent basis e_theta (south), e_phi (east)
    def frame(phi):
        p = (math.cos(lat)*math.cos(phi), math.cos(lat)*math.sin(phi), math.sin(lat))
        e_th = (-math.sin(lat)*math.cos(phi), -math.sin(lat)*math.sin(phi), math.cos(lat))
        e_ph = (-math.sin(phi), math.cos(phi), 0.0)
        return p, e_th, e_ph
    # start vector = e_theta at phi=0
    _, e_th, _ = frame(0.0)
    v = list(e_th)
    for i in range(1, steps + 1):
        phi = 2 * math.pi * i / steps
        p, _, _ = frame(phi)
        # project v onto tangent plane at p, renormalise (parallel transport)
        dot = sum(v[k] * p[k] for k in range(3))
        v = [v[k] - dot * p[k] for k in range(3)]
        n = math.sqrt(sum(x*x for x in v))
        v = [x / n for x in v]
    _, e_th0, e_ph0 = frame(0.0)
    cosang = sum(v[k] * e_th0[k] for k in range(3))
    sinang = sum(v[k] * e_ph0[k] for k in range(3))
    return math.atan2(sinang, cosang)

def curvature_sphere(radius=1.0):
    """Gaussian curvature K = 1/R^2; holonomy = integral K dA = Omega."""
    return 1.0 / radius**2

# --- Synapsis cartography ---
def synapsis_update(w, eta, delta, x):
    """dw_ij = eta * delta * x_i (delta rule, treasure 41)."""
    return w + eta * delta * x

def hebb_update(w, eta, pre, post):
    return w + eta * pre * post

def stdp_dw(dt_ms, a_plus=0.01, a_minus=0.012, tau_plus=20.0, tau_minus=20.0):
    """MECHANISM: spike-timing window: pre-before-post (dt>0) potentiates,
    post-before-pre depresses, exponential decay. Sign law is the seat."""
    if dt_ms > 0:
        return a_plus * math.exp(-dt_ms / tau_plus)
    return -a_minus * math.exp(dt_ms / tau_minus)

def recurrent_step(S, W, f=math.tanh):
    return [f(sum(W[i][j] * S[j] for j in range(len(S)))) for i in range(len(W))]

def spectral_radius_2x2(W):
    """MECHANISM: stability seat for recurrent cartography — rho(W) < 1
    (with 1-Lipschitz f) is sufficient for contraction; rho >= 1 voids
    any stability claim (treasure 42 falsifier)."""
    tr = W[0][0] + W[1][1]
    det = W[0][0]*W[1][1] - W[0][1]*W[1][0]
    disc = tr*tr/4 - det
    if disc >= 0:
        return max(abs(tr/2 + math.sqrt(disc)), abs(tr/2 - math.sqrt(disc)))
    return math.sqrt(det)      # complex pair modulus

def synapsis_cartography():
    """Counted map: nodes + directed edges of the synapsis seats."""
    nodes = ["pre", "post", "delta", "eta", "weight", "recurrent_state"]
    edges = [("pre", "weight"), ("delta", "weight"), ("eta", "weight"),
             ("weight", "post"), ("post", "delta"), ("weight", "recurrent_state"),
             ("recurrent_state", "pre")]
    return dict(nodes=nodes, edges=edges,
                node_count=len(nodes), edge_count=len(edges))

# =====================================================================
# TABVLA — English ordinal bank, exact, reasoning in MAGVS §V
# =====================================================================
def ordinal(word):
    return sum(ord(c) - 64 for c in word.upper() if c.isalpha())

TABVLA = {w: ordinal(w) for w in
          ["NEWTON", "SOLVER", "TESLA", "EQVAL", "SHANNON", "KALMAN",
           "HOLONOMY", "SYNAPSIS", "CIRCUIT", "ANCHOR", "TRITONAL",
           "RESONANTIA", "ENTROPY", "SYNERGY", "KERBEROS", "QASPARR"]}

if __name__ == "__main__":
    print("nodes", counted_label_audit([n["node"] for n in triune_nodes()]))
    print("plate garble", counted_label_audit([1,2,3,4,5,6,7,8,9,10,10,12,12,13]))
    print("torque cx", torque_counterexample(), grad_lagrangian_counterexample())
    print("poisson residual", poisson_manufactured_residual())
    print("bell", bell_state(), "entropy", entanglement_entropy_1q(bell_state()))
    for row in tritonal_bed_design():
        print("bed", {k: round(v, 6) for k, v in row.items()})
    print("shannon 20kHz/10dB", shannon_capacity(20000, snr_db_to_linear(10)),
          "Eb/N0 limit", eb_n0_limit_db())
    print("holonomy lat42.29", holonomy_sphere(42.29),
          "numeric", parallel_transport_numeric(42.29))
    print("tabvla", TABVLA)
# 93 — Live, Love, and let Love, Live.
