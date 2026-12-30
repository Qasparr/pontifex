#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
CURL OF A VECTOR FIELD — instrument
XXX day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
MECHANISM: numeric curl (dQ/dx - dP/dy) by central differences on
four seated fields; discrete Stokes loop integral vs area integral
of curl on a grid. Wells: Law (Stokes/Faraday/Ampere as law-seats),
Scripture/Quran/I Ching/TARO dry or glossed in MAGVS, hip-hop and
classical maxims in MAGVS footnotes. Full inquiry in MAGVS.
DOCTRINE: CURL 54 = VOICE; ROTATION 112 = TRISTATE; AXIS 53 = REBIS;
SWIRL 81 = STYLE; CURRENT 99 = THIRTEEN; FARADAY 56 = WILL;
AMPERE 58 = TABVLA; SPIN 58. Correspondence tier, reasoning inline.
93 — Live, Love, and let Love, Live.
"""
import math

def ordinal(w): return sum(ord(c)-64 for c in w.upper() if c.isalpha())
W = {"CURL":54,"VOICE":54,"VECTOR":83,"ROTATION":112,"TRISTATE":112,
 "CIRCULATION":125,"STOKES":89,"PADDLEWHEEL":95,"SWIRL":81,"STYLE":81,
 "AXIS":53,"REBIS":53,"NABLA":30,"FARADAY":56,"WILL":56,"AMPERE":58,
 "TABVLA":58,"SPIN":58,"FIELD":36,"LAW":36,"CURRENT":99,"THIRTEEN":99,
 "LOCAL":43,"GRR":43,"RIVER":72,"MARRIAGE":72,"THUMB":64,"VOCARE":64,
 "PURPLE":88,"GOLD":38,"GREEN":49,"BABALON":47,"MAGVS":62}
for w,v in W.items(): assert ordinal(w)==v,(w,ordinal(w),v)
assert ordinal("PURPLE")+ordinal("GOLD")+ordinal("GREEN")==175

def curl_z(F,x,y,h=1e-5):
    # MECHANISM: (curl F)_z = dQ/dx - dP/dy, central differences.
    dQdx=(F(x+h,y)[1]-F(x-h,y)[1])/(2*h)
    dPdy=(F(x,y+h)[0]-F(x,y-h)[0])/(2*h)
    return dQdx-dPdy

# Seat 1: solid rotation F=(-y,x): curl = 2 everywhere (twice angular velocity)
rot=lambda x,y:(-y,x)
assert abs(curl_z(rot,0.3,-0.7)-2)<1e-6
# Seat 2: shear F=(y,0): streamlines straight, curl=-1: paddlewheel spins.
# This is the treasure seat: straight flow, local spin.
shear=lambda x,y:(y,0.0)
assert abs(curl_z(shear,1.2,0.4)+1)<1e-6
# Seat 3: gradient field F=grad(x^2+y^2)=(2x,2y): irrotational, curl=0
grad=lambda x,y:(2*x,2*y)
assert abs(curl_z(grad,0.9,1.1))<1e-6
# Seat 4: point vortex F=(-y,x)/r^2: curl=0 away from origin,
# yet circulation around origin = 2pi. Local zero, global loop nonzero:
# the hole seat. Stokes needs the surface inside the domain.
vortex=lambda x,y:(-y/(x*x+y*y), x/(x*x+y*y))
assert abs(curl_z(vortex,1.0,0.5))<1e-4
def loop(F,r=1.0,n=4000):
    s=0.0
    for i in range(n):
        t=2*math.pi*i/n; x,y=r*math.cos(t),r*math.sin(t)
        tx,ty=-math.sin(t),math.cos(t); fx,fy=F(x,y)
        s+=(fx*tx+fy*ty)*(2*math.pi*r/n)
    return s
assert abs(loop(vortex)-2*math.pi)<1e-3
assert abs(loop(rot)-2*math.pi)<1e-3  # curl 2 x area pi = 2pi, Stokes exact
assert abs(loop(grad))<1e-3           # irrotational: zero net work round loop
# Discrete Stokes on shear over unit square: loop = curl*area = -1
def square_loop(F,n=2000):
    s=0.0
    for i in range(n):
        t=i/n
        s+=F(t,0)[0]/n; s+=F(1,t)[1]/n; s-=F(1-t,1)[0]/n; s-=F(0,1-t)[1]/n
    return s
assert abs(square_loop(shear)+1)<1e-3
# Right-hand rule seat: sign of curl = thumb direction; mirror flips sign.
mirror=lambda x,y:(y,-x)
assert abs(curl_z(mirror,0.2,0.2)+2)<1e-6
print(f"PASS weighings={len(W)} curl_rot=2 shear=-1 grad=0 "
      f"vortex_loop={loop(vortex):.6f} stokes_square={square_loop(shear):.6f}")
