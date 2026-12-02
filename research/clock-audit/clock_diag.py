#!/usr/bin/env python3
# 93 — diagnostics for the 7 non-matching issued faces + canonical example.
import sys, math
sys.path.insert(0, "/home/hatch/workspace/thelemic")
import clock_audit as A
from datetime import datetime, timedelta, timezone, date
import thelemic_date as schlyter

FAILS = [
    ("axoneme-plate", date(2026, 11, 29), 247*60+38, 139*60+31),
    ("sigil-plate", date(2026, 11, 30), 248*60+8, 151*60+23),
    ("owners-install", date(2026, 12, 1), 249*60+7, 164*60+36),
    ("euler-annex", date(2026, 12, 1), 249*60+45, 168*60+27),
    ("twin-rails-xref", date(2026, 12, 1), 249*60+53, 169*60+52),
    ("h-interlace", date(2026, 12, 1), 249*60+25, 168*60+28),
    ("vector-calculus", date(2026, 12, 2), 249*60+47, 173*60+11),
    ("seven-princes", date(2026, 12, 2), 250*60+22, 180*60+47),
]

def scan(d, road="de421"):
    start = datetime(d.year, d.month, d.day, 0, 0, tzinfo=A.DET).astimezone(timezone.utc)
    rows = []
    for k in range(0, 24 * 60 + 1):
        dt = start + timedelta(minutes=k)
        if road == "de421":
            s = A.lon_apparent(A.SUN, dt) * 60.0
            m = A.lon_apparent(A.MOON, dt) * 60.0
        else:
            dn = schlyter._day_number(dt)
            slon, sM, sw = schlyter.sun_position(dn)
            s = slon * 60.0
            m = schlyter.moon_longitude(dn, sM, sw) * 60.0
        rows.append((dt, s, m))
    return rows

for name, d, ps, pm in FAILS:
    rows = scan(d)
    def best(key_idx, target):
        b = min(rows, key=lambda r: abs(round(r[key_idx]) - target))
        return b[0], round(b[key_idx]) - target
    bs = best(1, ps); bm = best(2, pm)
    joint = min(rows, key=lambda r: max(abs(round(r[1]) - ps), abs(round(r[2]) - pm)))
    jerr = (round(joint[1]) - ps, round(joint[2]) - pm)
    print(f"{name} {d}: SOL alone -> {bs[0].isoformat()} err {bs[1]:+d}' | "
          f"LUNA alone -> {bm[0].isoformat()} err {bm[1]:+d}' | "
          f"best joint {joint[0].isoformat()} errs {jerr}")
    if name in ("axoneme-plate", "sigil-plate"):
        rows2 = scan(d, road="schlyter")
        joint2 = min(rows2, key=lambda r: max(abs(round(r[1]) - ps), abs(round(r[2]) - pm)))
        print(f"   schlyter road best joint {joint2[0].isoformat()} errs "
              f"({round(joint2[1]) - ps:+d}', {round(joint2[2]) - pm:+d}')")

# canonical example: Moon 8 Day 12 -> ds = 7*28+11 = 207 from equinox date 2026
eq = A.equinox_detroit_date(2026)
d = eq + timedelta(days=207)
print("canonical: equinox 2026 Detroit date", eq, "-> Moon8/Day12 date", d,
      "weekday", d.strftime("%A"))
rows = scan(d)
hits = [r for r in rows if round(r[1]) == 200*60+20 and round(r[2]) == 235*60+29]
print("canonical joint instants:", [h[0].isoformat() for h in hits[:3]], "count", len(hits))

# Schlyter equinox Detroit-date flips vs DE421, 1904..2052
flips = []
for y in range(1904, 2053):
    a = schlyter.march_equinox_utc(y).astimezone(A.DET).date()
    b = A.equinox_detroit_date(y)
    if a != b:
        flips.append((y, str(a), str(b)))
print("schlyter equinox date flips 1904-2052:", flips)
