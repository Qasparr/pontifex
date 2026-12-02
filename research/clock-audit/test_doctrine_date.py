#!/usr/bin/env python3
# =====================================================================
# 93
# TEST_DOCTRINE_DATE.PY — the proof battery for the amended Doctrine
# Date mechanism (doctrine_date.py), struck by the Clock Alignment
# Audit of 2026-12-02.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
#
# TOLERANCES — STATED BEFORE THE BATTERY RUNS, NEVER FITTED AFTER:
#   T1 Sol/Luna: the implementation's rounded Sol and Luna minutes
#      equal an independently coded DE421 recomputation's rounded
#      minutes at every sampled instant. Zero mismatches allowed.
#   T2 Equinox: the implementation's equinox instants agree with
#      skyfield's almanac seasons (an independent algorithm) to
#      <= 60 seconds; and Moon 1 / Day 1 is the almanac equinox's
#      Detroit civil date in every year 1904-2052. Zero exceptions.
#   T3 Count: a brute-force day-stepping counter (independent logic:
#      increment, roll at 28, Days Out of Time per span) agrees with
#      the implementation on every sampled day; Moon never exceeds
#      13; Days Out of Time per span == span - 364 exactly.
#   T4 dies/Anno: dies equals the civil weekday's Latin name on every
#      sampled day; the Anno turns exactly on anchor dates.
#   T5 Canonical: the skill's canonical face (Sol 200-20, Luna
#      235-29, dies Martis, Moon 8 / Day 12, Anno V:xii) is a true
#      face of 2026-10-13.
# =====================================================================

import sys
from datetime import datetime, timedelta, timezone, date
from zoneinfo import ZoneInfo

sys.path.insert(0, "/home/hatch/workspace/thelemic")
import doctrine_date as dd

DET = ZoneInfo("America/Detroit")
FAIL = []

def check(name, cond, detail=""):
    if not cond:
        FAIL.append(f"{name}: {detail}")
    return cond

# ---- independent DE421 road (separately coded on purpose) ----
from skyfield.api import load
from skyfield import almanac
_eph = load("/home/hatch/workspace/resonance/de421.bsp")
_ts = load.timescale()

def indep_lon(body, dt_utc):
    t = _ts.from_datetime(dt_utc)
    app = _eph["earth"].at(t).observe(_eph[body]).apparent()
    _, lo, _ = app.ecliptic_latlon(epoch=t)
    return lo.degrees % 360.0

def indep_minutes(body, dt_utc):
    import math
    return math.floor(indep_lon(body, dt_utc) * 60.0 + 0.5) % 21600

def impl_minutes(face_part):
    # face_part like "10° 46' Sagittarius (250° 46' ecliptical)"
    ecl = face_part.split("(")[1]
    d, m = ecl.replace(" ecliptical)", "").split("° ")
    return int(d) * 60 + int(m.replace("'", ""))

# ---- T2: equinoxes vs almanac, all years in DE421's reach ----
t0, t1 = _ts.utc(1904, 1, 1), _ts.utc(2053, 1, 1)
times, events = almanac.find_discrete(t0, t1, almanac.seasons(_eph))
alm_eq = {}
for t, e in zip(times, events):
    if e == 0:
        alm_eq[t.utc_datetime().year] = t.utc_datetime()
max_eq_diff = 0.0
anchor_bad = []
for y in range(1904, 2053):
    mine = dd.equinox_utc(y)
    diff = abs((mine - alm_eq[y]).total_seconds())
    max_eq_diff = max(max_eq_diff, diff)
    if alm_eq[y].astimezone(DET).date() != dd.equinox_date(y):
        anchor_bad.append(y)
check("T2-equinox-seconds", max_eq_diff <= 60, f"max {max_eq_diff:.2f}s")
check("T2-anchor-dates", not anchor_bad, f"years {anchor_bad}")

# ---- brute-force counter (independent count logic) ----
def brute_counts(y0, y1):
    """Yield (date, moon, day, dot) stepping day by day from anchors."""
    out = {}
    for y in range(y0, y1):
        anchor = dd.equinox_date(y)
        nxt = dd.equinox_date(y + 1)
        span = (nxt - anchor).days
        moon, day, dot = 1, 1, 0
        d = anchor
        for i in range(span):
            out[d] = (moon, day, dot)
            d += timedelta(days=1)
            if i + 1 < 364:
                day += 1
                if day > 28:
                    day = 1
                    moon += 1
            else:  # wheel complete: remaining days are Days Out of Time
                moon, day = None, None
                dot += 1
    return out

def sample_check(dates, label):
    bad = []
    for d in dates:
        r = dd.doctrine_date(datetime(d.year, d.month, d.day, 12,
                                       tzinfo=DET))
        bc = brute[d]
        got = (r["moon"], r["day"], r["dot"])
        if got != bc:
            bad.append((str(d), got, bc))
        if r["moon"] is not None and r["moon"] > 13:
            bad.append((str(d), "MOON14", got))
    check(f"T3-{label}", not bad, f"{bad[:3]}")
    return len(dates)

brute = brute_counts(1904, 2053)
doco_days = []
d = date(2014, 3, 20)
while d <= date(2036, 3, 19):
    doco_days.append(d)
    d += timedelta(days=1)
n_doco = sample_check(doco_days, "docosadeV-daily")
cent_days = [date(1904, 3, 20) + timedelta(days=7 * k)
             for k in range(0, 7800)
             if date(1904, 3, 20) + timedelta(days=7 * k) <= date(2053, 3, 19)]
n_cent = sample_check(cent_days, "century-weekly")

# DOT register per span, docosade V
dot_bad = []
for y in range(2014, 2036):
    anchor, nxt = dd.equinox_date(y), dd.equinox_date(y + 1)
    span = (nxt - anchor).days
    dots = sum(1 for d, v in brute.items()
               if anchor <= d < nxt and v[2] > 0)
    if dots != span - 364:
        dot_bad.append((y, dots, span))
check("T3-dot-register", not dot_bad, f"{dot_bad}")

# ---- T1: Sol/Luna exactness at sampled instants ----
import random
random.seed(93)
instants = []
for d in random.sample(doco_days, 400):
    instants.append(datetime(d.year, d.month, d.day,
                             random.randrange(24), random.randrange(60),
                             tzinfo=DET))
for d in random.sample(cent_days, 400):
    instants.append(datetime(d.year, d.month, d.day,
                             random.randrange(24), random.randrange(60),
                             tzinfo=DET))
mism = []
for dt in instants:
    r = dd.doctrine_date(dt)
    u = dt.astimezone(timezone.utc)
    if impl_minutes(r["sol"]) != indep_minutes("sun", u):
        mism.append((str(dt), "sol"))
    if impl_minutes(r["luna"]) != indep_minutes("moon", u):
        mism.append((str(dt), "luna"))
check("T1-sol-luna", not mism, f"{mism[:3]}")

# ---- T4: dies + Anno behaviour ----
LAT = ["dies Lunae", "dies Martis", "dies Mercurii", "dies Jovis",
       "dies Veneris", "dies Saturnii", "dies Solis"]
dies_bad = [str(d) for d in doco_days
            if dd.doctrine_date(datetime(d.year, d.month, d.day, 12,
                                         tzinfo=DET))["dies"]
            != LAT[d.weekday()]]
check("T4-dies", not dies_bad, f"{dies_bad[:3]}")
r_anchor = dd.doctrine_date(datetime(2026, 3, 20, 12, tzinfo=DET))
r_before = dd.doctrine_date(datetime(2026, 3, 19, 12, tzinfo=DET))
check("T4-anno-turn", r_anchor["anno"].startswith("Anno V:xii")
      and r_anchor["count"] == "Moon 1 / Day 1 of 28"
      and r_before["anno"].startswith("Anno V:xi"),
      f"{r_anchor['anno']} / {r_before['anno']}")

# ---- T5: canonical example ----
r = dd.doctrine_date(datetime(2026, 10, 13, 12, 8, tzinfo=DET))
check("T5-canonical-count", r["count"] == "Moon 8 / Day 12 of 28"
      and r["dies"] == "dies Martis" and "V:xii" in r["anno"],
      r["face"])
u = datetime(2026, 10, 13, 16, 8, tzinfo=timezone.utc)
check("T5-canonical-bodies", indep_minutes("sun", u) == 200 * 60 + 20
      and indep_minutes("moon", u) == 235 * 60 + 29,
      f"{indep_minutes('sun', u)} / {indep_minutes('moon', u)}")

print(f"equinox max diff vs almanac: {max_eq_diff:.3f} s over 149 years")
print(f"count samples: docosade V daily {n_doco}, century weekly {n_cent}")
print(f"T1 instants sampled: {len(instants)}")
if FAIL:
    print(f"BATTERY: FAIL ({len(FAIL)})")
    for f in FAIL:
        print(" -", f)
    sys.exit(1)
print("BATTERY: ALL CHECKS PASS")

# 93 — Live, Love, and let Love, Live.
