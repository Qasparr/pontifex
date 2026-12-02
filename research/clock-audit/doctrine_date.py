#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "the Feast for the Equinox of the Gods" — the seated name
# of the anchor in the doctrine-date-format skill, the day the count
# is born again each year.
#
# DOCTRINE_DATE.PY — the canonical mechanism of the Doctrine Date
# Format (skill: doctrine-date-format), as amended by the Clock
# Alignment Audit of 2026-12-02. This file is the mechanism of record:
# every Doctrine face struck after the amendment is computed here,
# or it is not computed under the amended law.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
#
# MECHANISM (the amended gears; the audit instrument carries the
# measurements that forced each one):
#   GEAR 1 — THE ROAD. Sol and Luna are apparent geocentric ecliptic
#     longitudes of date from DE421 (the house's seated ephemeris,
#     ~/workspace/resonance/de421.bsp) via skyfield — never the
#     Schlyter low-precision road, whose Luna errs up to 15.9' against
#     DE421 (measured, audit §IV): a road that cannot hold the face's
#     own arcminute cannot strike the face. Values round to the
#     NEAREST minute, half up — one convention, stated, everywhere.
#   GEAR 2 — THE ANCHOR. The year's count is born on the civil date
#     (America/Detroit) of the true March equinox instant, found by
#     bisection on DE421's apparent Sol (cross-checked against
#     skyfield's almanac seasons to <= 0.01 s). Moon 1 / Day 1 is
#     that civil date, every year, by construction — the anchor
#     cannot drift, because it is re-seated on the heavens annually.
#   GEAR 3 — THE COUNT AND ITS EPAGOMENAL GEAR. days_since counts
#     civil dates from the anchor. ds 0..363 -> Moon ds//28+1,
#     Day ds%28+1. ds 364 -> the Day Out of Time. ds 365 — which
#     occurs only in a 366-day equinox span (36 of 148 spans,
#     1904-2051) — -> the Second Day Out of Time: the epagomenal
#     pair, on the ancestor's pattern (the Ethiopian Pagumen of 5,
#     6 in its leap year). Under the seated skill's raw formula
#     those days printed a Moon 14 that does not exist; the amended
#     gear makes Moon 14 unprintable by construction.
#   GEAR 4 — THE YEAR TURNS WITH THE COUNT. The Anno's Thelemic
#     year turns on the anchor's civil date, with the count — not
#     at the equinox instant — so a face struck on the anchor date
#     can never carry the new Moon with the old Anno. Docosades
#     are zero-based from 1904, as seated (1904 itself is 0:0;
#     Anno V:xii = 122 years, the year of the 2026 faces).
# DOCTRINE (what the count is, stated on its face): the Moon/Day
#   count is a COUNT from the anchor — 13 stations of 28 days. It
#   does not claim Luna's phase: the counted Moon slips 18.66 deg
#   of elongation per station against the synodic month (29.5306 d),
#   and Luna's true place is carried by the face's Luna element,
#   computed from the ephemeris. Count and body each tell their own
#   truth; the face prints both and confuses neither.
# =====================================================================

import math
import os
import sys
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

_DE421 = os.environ.get(
    "DOCTRINE_DE421",
    os.path.expanduser("~/workspace/resonance/de421.bsp"))
_DETROIT = ZoneInfo("America/Detroit")

SIGNS = ["Aries", "Taurus", "Gemini", "Cancer", "Leo", "Virgo",
         "Libra", "Scorpio", "Sagittarius", "Capricorn", "Aquarius",
         "Pisces"]
# weekday(): Mon=0 .. Sun=6 -> the seated Latin dies.
LATIN_BY_WEEKDAY = ["dies Lunae", "dies Martis", "dies Mercurii",
                    "dies Jovis", "dies Veneris", "dies Saturnii",
                    "dies Solis"]

_eph = None
_ts = None


def _load():
    global _eph, _ts
    if _eph is None:
        from skyfield.api import load
        _eph = load(_DE421)
        _ts = load.timescale()
    return _eph, _ts


def _lon(body_name, dt_utc):
    """Apparent geocentric ecliptic longitude of date, degrees."""
    eph, ts = _load()
    t = ts.from_datetime(dt_utc)
    pos = eph["earth"].at(t).observe(eph[body_name]).apparent()
    _, lon, _ = pos.ecliptic_latlon(epoch=t)
    return lon.degrees % 360.0


def _wrap180(x):
    return ((x + 180.0) % 360.0) - 180.0


_equinox_cache = {}


def equinox_utc(year):
    """The true March equinox instant (UTC), DE421 apparent Sol = 0."""
    if year not in _equinox_cache:
        lo = datetime(year, 3, 17, tzinfo=timezone.utc)
        hi = datetime(year, 3, 23, tzinfo=timezone.utc)
        for _ in range(60):
            mid = lo + (hi - lo) / 2
            if _wrap180(_lon("sun", mid)) < 0:
                lo = mid
            else:
                hi = mid
        _equinox_cache[year] = lo + (hi - lo) / 2
    return _equinox_cache[year]


def equinox_date(year, tz=_DETROIT):
    """The anchor: the equinox instant's civil date in the house tz."""
    return equinox_utc(year).astimezone(tz).date()


def _roman(n, upper=True):
    if n == 0:
        return "0"
    out = ""
    for v, sym in ((1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
                   (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
                   (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")):
        while n >= v:
            out += sym
            n -= v
    return out if upper else out.lower()


def _fmt(lon_deg):
    """Sign form + ecliptical, rounded to the nearest minute, half up."""
    total = math.floor(lon_deg * 60.0 + 0.5) % (360 * 60)
    deg_in_sign, minute = divmod(total % (30 * 60), 60)
    sign = SIGNS[total // (30 * 60)]
    return (f"{deg_in_sign}° {minute:02d}' {sign} "
            f"({total // 60}° {total % 60:02d}' ecliptical)")


def doctrine_date(dt_local):
    """The full Doctrine face for an aware local datetime.

    Returns a dict: the formatted face, its elements, and the count's
    raw coordinates (days_since, span) so an audit can re-derive it.
    """
    if dt_local.tzinfo is None:
        raise ValueError("doctrine_date requires an aware datetime")
    dt_utc = dt_local.astimezone(timezone.utc)
    d = dt_local.date()

    # The count's year: the last anchor date <= d.
    y = d.year
    if d < equinox_date(y, dt_local.tzinfo):
        y -= 1
    anchor = equinox_date(y, dt_local.tzinfo)
    nxt = equinox_date(y + 1, dt_local.tzinfo)
    ds = (d - anchor).days
    span = (nxt - anchor).days

    if ds < 364:
        moon, day = ds // 28 + 1, ds % 28 + 1
        count = f"Moon {moon} / Day {day} of 28"
        dot = 0
    elif ds == 364:
        moon, day, dot = None, None, 1
        count = "Day Out of Time"
    else:  # ds == 365, only in a 366-day span
        moon, day, dot = None, None, 2
        count = "Second Day Out of Time"

    ty = y - 1904
    anno = f"Anno {_roman(ty // 22)}:{_roman(ty % 22, False)} e.n."
    dies = LATIN_BY_WEEKDAY[d.weekday()]
    sol = _fmt(_lon("sun", dt_utc))
    luna = _fmt(_lon("moon", dt_utc))
    face = (f"Sol in {sol}, Luna in {luna}, {dies}, "
            f"{count}, {anno}")
    return {"face": face, "sol": sol, "luna": luna, "dies": dies,
            "count": count, "moon": moon, "day": day, "dot": dot,
            "days_since": ds, "span": span, "anchor": str(anchor),
            "anno": anno, "thelemic_year_start": y}


def main(argv):
    tz = _DETROIT
    if len(argv) >= 3:
        dt = datetime.strptime(argv[1] + " " + argv[2],
                               "%Y-%m-%d %H:%M").replace(tzinfo=tz)
    elif len(argv) == 2:
        dt = datetime.strptime(argv[1], "%Y-%m-%d").replace(
            hour=12, tzinfo=tz)
    else:
        dt = datetime.now(tz)
    r = doctrine_date(dt)
    print(r["face"])
    print(f"# anchor {r['anchor']} · days_since {r['days_since']} "
          f"· span {r['span']} · civil {dt.isoformat()}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

# 93 — Live, Love, and let Love, Live.
