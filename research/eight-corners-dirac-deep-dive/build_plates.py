#!/usr/bin/env python3
# 93 — Plate builder, Eight Corners Deep Dive. Authorship attributed exclusively
# to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice).
# MECHANISM: PIL house plates, cream ground, verdict colours (green holds,
# red parts, gold weighing seat). DOCTRINE: reasoning rides with assignment.
from PIL import Image, ImageDraw, ImageFont
import math, os
HERE = os.path.dirname(os.path.abspath(__file__))
def font(sz, bold=False):
    p = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
    return ImageFont.truetype(p, sz)
BG=(250,246,235); INK=(30,28,40); GREEN=(35,105,60); RED=(140,40,40); GOLD=(176,120,20); GREY=(90,88,95)
def plate(name, title, rows):
    W,H=1400, 240+150*len(rows)+120
    im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im)
    d.text((W//2,70),title,font=font(46,True),fill=INK,anchor='mm')
    y=200
    for tag,head,sub,col in rows:
        d.text((70,y),tag,font=font(38,True),fill=col)
        d.text((330,y),head,font=font(36,True),fill=INK)
        d.text((330,y+58),sub,font=font(30),fill=GREY)
        y+=150
    d.text((W//2,H-55),'boundaries printed · 93 — Live, Love, and let Love, Live.',font=font(30,True),fill=INK,anchor='mm')
    im.save(os.path.join(HERE,'plates',name)); print(name, im.size)
plate('PLATE-I-THE-SEATS.png','PLATE I — EIGHT CORNERS, COURTED',[
 ('HOLDS','A² = K² = (AK)² = −I · AK = −KA','quaternion relations recomputed exact, 8×8 real',GREEN),
 ('HOLDS','Sphere of imaginary units S²','J² = −I iff a=0, b²+c²+d²=1 · 200 points',GREEN),
 ('HOLDS','R⁸ ≅ H² ≅ C⁴ spinor map','norm exact, every corner used once',GREEN),
 ('HOLDS','Residual circle U(1)','cos θ·I + sin θ·K orthogonal entire',GREEN),
 ('PARTS','Commutant classification','needs author Hamiltonian construction, not post alone',RED),
 ('PARTS','Electron / electromagnetism','algebra ≠ physical derivation; tests open',RED),
 ('91','SPINOR = 91 = CLEOPATRA = YAHVVEH','correspondence tier, arithmetic exact',GOLD),
])
plate('PLATE-II-TABVLA.png','PLATE II — TABVLA · VESTIGATOR',[
 ('11/11','Desk recomputation checks PASS','relations · sphere · norm · U(1) · dimensions',GREEN),
 ('92','CORNERS = ELECTRON = 92','flank of 93, never rounded',GOLD),
 ('71','SPHERE = 71','ORION seat of record, correspondence',GOLD),
 ('+2','QVANTVM 109 vs QUANTUM 107','two U→V seats, +1 operator each',GREEN),
 ('OPEN','Lean modules / LeanPool review','author-claimed, PR merged; review pending',RED),
 ('OPEN','Finite-orbit + exchange tests','image itself: conceptual, not yet proven',RED),
])
# Colophon: ARR/WP, Flagpole reserved. Method of Science. Aim of Religion.
