#!/usr/bin/env python3
# ===========================================================================
# 93
# build_prime_polar_plates.py — strike the three exhibit plates
# of the Prime-Polar Audit from the instrument's own data.
#
# Epigraph: "Neither pattern is really about primes."
# — the Charthaus caption (Facebook, 2026-11-30), the found
#   exhibit under audit; its source link is its credit.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Built I day of December, dies Martis, Sol in 9° 26' Sagittarius,
# Luna in 14° 04' Virgo, Moon 10 / Day 5 of 28, Anno V:xii e.n.
# Method of Science, Aim of Religion.
#
# MECHANISM: every dot on every plate is placed by
#   pontifex.prime_polar.polar_point — the plates are drawn by
#   the instrument they exhibit, so a plate can never show a
#   structure the instrument does not compute. Faces: the Lex
#   Stellarrvm Familia as developed (Family-66 master,
#   fonts/lex-stellarrvm-family-66/LexStellarrvm.ttf) for all
#   plate lettering, per the founder's addition of 2026-12-01
#   10:07 EST. No ABC notation appears on the plates, so the ABC
#   member is not spent here; it is spent in the audit document,
#   where ABC does appear. Colours are the house colours: deep
#   purple field, gold dots, green for the primes where the
#   integers stand beside them.
#
# DOCTRINE: a plate is an exhibit, not a proof. The counts the
#   captions carry (20 arms, 280 rays, 44 arms) are the audit's
#   computed numbers, measured from the data by the parity
#   battery — the pictures illustrate them and vouch for
#   nothing. Each caption prints its bound, because a polar
#   plot without its bound is a claim without its coordinate.
# ===========================================================================

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager

from pontifex.prime_polar import polar_point, primes_upto

FONTS = ROOT / 'fonts' / 'lex-stellarrvm-family-66'
font_manager.fontManager.addfont(str(FONTS / 'LexStellarrvm.ttf'))
plt.rcParams['font.family'] = 'Lex Stellarrvm'

FIELD = '#2B1054'    # the house deep purple
GOLD = '#FFD700'     # the house gold
GREEN = '#3DDC74'    # the house green
FAINT = '#8E7CC3'    # lavender-grey for the integer body


def scatter_primes(ax, bound, size, color=GOLD):
    """Place every prime ≤ bound by the instrument's own point."""
    pts = [polar_point(p) for p in primes_upto(bound)]
    ax.scatter([q[2] for q in pts], [q[3] for q in pts],
               s=size, c=color, linewidths=0)
    return len(pts)


def dress(ax, title, subtitle, lim):
    ax.set_facecolor(FIELD)
    ax.set_xlim(-lim, lim)
    ax.set_ylim(-lim, lim)
    ax.set_aspect('equal')
    ax.axis('off')
    ax.text(0, lim * 1.10, title, color=GOLD, fontsize=23,
            ha='center', transform=ax.transData)
    ax.text(0, lim * 1.045, subtitle, color='#D9CFF2', fontsize=13,
            ha='center', transform=ax.transData)


def save(fig, name):
    out = HERE / name
    fig.savefig(out, facecolor=FIELD, bbox_inches='tight', dpi=200)
    plt.close(fig)
    print('struck', out)


# --- PLATE A — THE FAR VIEW: the 280 rays --------------------------------
fig, ax = plt.subplots(figsize=(10, 11.4))
fig.set_facecolor(FIELD)
n = scatter_primes(ax, 200_000, 0.55)
dress(ax, 'PLATE A — THE PRIME POLAR, FAR VIEW',
      'primes to 200,000 (17,984 dots) — the arms straightened '
      'into the 280 rays of step 710', 205_000)
save(fig, 'PLATE-A-far-view.png')

# --- PLATE B — THE CLOSE VIEW: the 20 spiral arms -------------------------
fig, ax = plt.subplots(figsize=(10, 11.4))
fig.set_facecolor(FIELD)
n = scatter_primes(ax, 2_000, 5.5)
dress(ax, 'PLATE B — THE PRIME POLAR, CLOSE VIEW',
      'primes to 2,000 (303 dots) — the 20 spiral arms of '
      'step 44, φ(44) = 20', 2_050)
save(fig, 'PLATE-B-close-view.png')

# --- PLATE C — THE INTEGER SKELETON: 44 arms, primes in 20 ----------------
fig, ax = plt.subplots(figsize=(10, 11.4))
fig.set_facecolor(FIELD)
ints = [polar_point(k) for k in range(2, 1321)]
ax.scatter([q[2] for q in ints], [q[3] for q in ints],
           s=3.2, c=FAINT, linewidths=0)
primes = set(primes_upto(1320))
pts = [polar_point(p) for p in sorted(primes)]
ax.scatter([q[2] for q in pts], [q[3] for q in pts],
           s=11, c=GREEN, linewidths=0)
dress(ax, 'PLATE C — THE INTEGER SKELETON',
      'integers 2 to 1,320 in lavender — 44 arms for all of '
      'them; primes in green stand in only 20', 1_355)
save(fig, 'PLATE-C-integer-skeleton.png')

# ===========================================================================
# 93 — Live, Love, and let Love, Live.
# ===========================================================================
