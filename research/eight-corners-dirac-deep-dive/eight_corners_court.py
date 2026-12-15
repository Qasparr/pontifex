#!/usr/bin/env python3
# 93
# THE EIGHT CORNERS COURT — independent recomputation instrument.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# XV day of December, Dies Martis, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism: Method of Science, Aim of Religion.
# Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights
# Reserved, Without Prejudice. Right of claim hereby reserved and coined under
# the authority of the Living Man.
#
# MECHANISM: explicit 8x8 real matrices built from quaternion left-multiplication
# blocks verify A^2=K^2=(AK)^2=-I and AK=-KA; random sphere points verify
# J^2=-I iff b^2+c^2+d^2=1 (a=0); the post's spinor map is checked norm-exact on
# random vectors; residual U(1) circle checked; ordinal weighings + denunciation.
# DOCTRINE: what the stated relations alone prove is separated from what needs
# the author's specific Hamiltonian construction (commutant classification) and
# from physical claims (electron, electromagnetism) which no algebra here courts.
# Wells: Measurement (method travels with number); Classical (Hamilton 1843).
# Inquiries: Who Partin; What cube/quaternion/Dirac; Where FB group + GitHub;
# When 2026-12-15; Why origin of i; How Lean 4 modules claimed.
import json, math, random
import numpy as np

def L(q):
    # MECHANISM: left-multiplication matrix of quaternion q=(a,b,c,d), basis 1,i,j,k.
    a,b,c,d = q
    return np.array([[a,-b,-c,-d],[b,a,-d,c],[c,d,a,-b],[d,-c,b,a]], float)

def blk(M):
    # MECHANISM: embed H action on R8 as two parity blocks (H^2 seat).
    Z = np.zeros((4,4)); return np.block([[M,Z],[Z,M]])

I8 = np.eye(8)
A = blk(L((0,1,0,0)))   # i-direction
K = blk(L((0,0,1,0)))   # j-direction
AK = A @ K
checks = {}
checks['A2=-I'] = bool(np.allclose(A@A, -I8))
checks['K2=-I'] = bool(np.allclose(K@K, -I8))
checks['AK2=-I'] = bool(np.allclose(AK@AK, -I8))
checks['AK=-KA'] = bool(np.allclose(AK, -(K@A)))
checks['K4=I'] = bool(np.allclose(np.linalg.matrix_power(K,4), I8))

# Sphere of imaginary units: J=bA+cK+dAK, J^2=-(b^2+c^2+d^2)I; a!=0 leaves cross terms.
rng = random.Random(93)
sphere_ok, offsphere_ok = True, True
for _ in range(200):
    v = np.array([rng.gauss(0,1) for _ in range(3)]); v /= np.linalg.norm(v)
    J = v[0]*A + v[1]*K + v[2]*AK
    sphere_ok &= bool(np.allclose(J@J, -I8, atol=1e-9))
    J2 = 0.3*I8 + J  # a != 0 must fail
    offsphere_ok &= not bool(np.allclose(J2@J2, -I8, atol=1e-9))
checks['sphere_J2=-I_200pts'] = sphere_ok
checks['a_nonzero_fails'] = offsphere_ok

# Spinor map of record: psi=(f0-i f3, f5+i f6, f4-i f7, -f1-i f2); norm must equal |f|^2.
norm_ok = True
for _ in range(200):
    f = np.array([rng.gauss(0,1) for _ in range(8)])
    psi = np.array([f[0]-1j*f[3], f[5]+1j*f[6], f[4]-1j*f[7], -f[1]-1j*f[2]])
    norm_ok &= abs(np.vdot(psi,psi).real - f@f) < 1e-9
checks['spinor_map_norm_exact'] = norm_ok
checks['spinor_map_uses_each_corner_once'] = sorted([0,3,5,6,4,7,1,2]) == list(range(8))

# Residual U(1): F=cos t I + sin t K is orthogonal, F(-t)=F(t)^-1, period 2pi; K=90deg seat.
u1_ok = True
for t in [0.1, 0.7, 1.9, 3.3]:
    F = math.cos(t)*I8 + math.sin(t)*K
    u1_ok &= bool(np.allclose(F@F.T, I8)) and bool(np.allclose(F@ (math.cos(t)*I8 - math.sin(t)*K), I8))
checks['U1_circle_orthogonal'] = u1_ok
checks['dimensions_R8_H2_C4'] = bool(8 == 2*4 == 4*2)
checks = {k: bool(v) for k, v in checks.items()}

def ordinal(w): return sum(ord(c)-64 for c in w.upper() if c.isalpha())
def denounce(w):
    # MECHANISM: Denunciation Calibration transform (Pig Latin seat): onset to end + AY.
    w = w.upper(); vowels = 'AEIOU'
    if w[0] in vowels: return w + 'WAY'
    i = 0
    while i < len(w) and w[i] not in vowels: i += 1
    return w[i:] + w[:i] + 'AY'
words = ['CUBE','CORNERS','EIGHT','DIRAC','QUATERNION','SPHERE','SPINOR','IMAGINARY','CIRCLE','ELECTRON']
weigh = {w: ordinal(w) for w in words}
weigh['QVANTVM_dress_QUANTUM'] = (ordinal('QUANTUM'), ordinal('QVANTVM'))
den = {w: denounce(w) for w in ['CUBE','DIRAC','SPHERE','SPINOR']}
out = {'checks': checks, 'all_pass': all(checks.values()), 'weighings_ordinal': weigh, 'denunciation': den}
print(json.dumps(out, indent=2))
with open(__file__.rsplit('/',1)[0] + '/audit.json','w') as fh: json.dump(out, fh, indent=2)
# Colophon: generation note — desk recomputation, exclusive authorship as headed,
# ARR/WP. Method of Science. Aim of Religion. 93 — Live, Love, and let Love, Live.
