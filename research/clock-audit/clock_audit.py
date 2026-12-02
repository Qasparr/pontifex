#!/usr/bin/env python3
# 93
# THE 13/28 CLOCK AUDIT — measurement engine (working instrument)
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Scientific Illuminism: the ephemeris is the court; nothing is tuned.
# MECHANISM: DE421 via skyfield = truth. The seated skill law and the
# seated Schlyter road (thelemic_date.py) are measured against it.
import json, math, sys
from datetime import datetime, timedelta, timezone, date
from zoneinfo import ZoneInfo

sys.path.insert(0, "/home/hatch/workspace/thelemic")
import thelemic_date as schlyter

from skyfield.api import load
from skyfield import almanac

DET = ZoneInfo("America/Detroit")
EPH = load("/home/hatch/workspace/resonance/de421.bsp")
EARTH, SUN, MOON = EPH["earth"], EPH["sun"], EPH["moon"]
TS = load.timescale()

def tt(dt_utc):
    return TS.from_datetime(dt_utc)

def lon_apparent(body, dt_utc):
    """Apparent geocentric ecliptic longitude of date, degrees 0..360."""
    pos = EARTH.at(tt(dt_utc)).observe(body).apparent()
    lat, lon, _ = pos.ecliptic_latlon(epoch=tt(dt_utc))
    return lon.degrees % 360.0

def _wrap180(x):
    return ((x + 180.0) % 360.0) - 180.0

_equinox_cache = {}
def equinox_utc(year):
    """True March equinox instant (apparent Sun longitude crosses 0)."""
    if year in _equinox_cache:
        return _equinox_cache[year]
    lo = datetime(year, 3, 17, tzinfo=timezone.utc)
    hi = datetime(year, 3, 23, tzinfo=timezone.utc)
    flo = _wrap180(lon_apparent(SUN, lo))
    for _ in range(60):
        mid = lo + (hi - lo) / 2
        fm = _wrap180(lon_apparent(SUN, mid))
        if fm < 0:
            lo, flo = mid, fm
        else:
            hi = mid
    out = lo + (hi - lo) / 2
    _equinox_cache[year] = out
    return out

def equinox_detroit_date(year):
    return equinox_utc(year).astimezone(DET).date()

# ---------- the seated skill law, implemented exactly as written ----------
LATIN = ["Dies Lunae", "Dies Martis", "Dies Mercurii", "Dies Jovis",
         "Dies Veneris", "Dies Saturnii", "Dies Solis"]  # weekday() Mon=0

def skill_face(d):
    """Doctrine face for a civil date (Detroit), per SKILL.md as seated.
    Returns dict; moon=None marks days past the 364-wheel (the overflow)."""
    y = d.year
    eq = equinox_detroit_date(y)
    if d < eq:
        y -= 1
        eq = equinox_detroit_date(y)
    nxt = equinox_detroit_date(y + 1)
    ds = (d - eq).days
    span = (nxt - eq).days
    if ds < 364:
        moon, day = ds // 28 + 1, ds % 28 + 1
    else:
        moon, day = None, None  # outside the wheel: Day(s) Out of Time zone
    ty = y - 1904
    anno = f"{schlyter.roman(ty // 22)}:{schlyter.roman(ty % 22, False)}"
    return {"date": str(d), "days_since": ds, "span": span, "moon": moon,
            "day": day, "dies": LATIN[d.weekday()], "anno": anno,
            "equinox": str(eq)}

results = {}

# ---------- (a) anchor, spans, overflow ----------
spans = {}
for y in range(1904, 2052):
    eq, nxt = equinox_detroit_date(y), equinox_detroit_date(y + 1)
    spans[y] = (nxt - eq).days
from collections import Counter
span_counts = Counter(spans.values())
docosade_V_spans = {y: spans[y] for y in range(2014, 2036)}
overflow_years = [y for y, s in spans.items() if s > 365]
results["a_spans"] = {
    "span_histogram_1904_2051": dict(span_counts),
    "docosade_V_2014_2036_spans_366": [y for y, s in docosade_V_spans.items() if s == 366],
    "years_with_span_366_count_1904_2051": len(overflow_years),
    "note": "span = civil days (Detroit) from equinox date to next equinox date",
}
# Moon 14 check under the raw formula (no DOT exception): which ds values print Moon 14?
results["a_moon14"] = {"ds_values_printing_moon14_raw_formula": [364, 365],
                       "reading": "raw formula floor(ds/28)+1 = 14 for ds>=364; the skill's 'Day 364 = Day Out of Time' must be an exception clause, or the wheel breaks"}

# ---------- (b) counted Moon vs Luna's synodic cycle ----------
elong_rows = []
for y in range(2014, 2036):
    eq = equinox_detroit_date(y)
    for k in range(13):
        d = eq + timedelta(days=28 * k)
        noon = datetime(d.year, d.month, d.day, 12, tzinfo=DET).astimezone(timezone.utc)
        el = (lon_apparent(MOON, noon) - lon_apparent(SUN, noon)) % 360.0
        elong_rows.append({"thelemic_year_start": y, "moon": k + 1, "date": str(d), "elong_deg": round(el, 3)})
slips = []
for i in range(1, len(elong_rows)):
    slips.append((elong_rows[i]["elong_deg"] - elong_rows[i - 1]["elong_deg"]) % 360.0)
eq_elongs = [r["elong_deg"] for r in elong_rows if r["moon"] == 1]
results["b_synodic"] = {
    "synodic_month_days": 29.530589,
    "counted_moon_days": 28,
    "phase_slip_per_counted_moon_deg_mean": round(sum(slips) / len(slips), 3),
    "phase_slip_expected_deg": round((29.530589 - 28) / 29.530589 * 360.0, 3),
    "elongation_at_moon1day1_across_docosade_V": eq_elongs,
    "elong_range_deg": [min(eq_elongs), max(eq_elongs)],
    "lunations_per_tropical_year": round(365.2422 / 29.530589, 4),
}

# ---------- (c1) Schlyter road vs DE421 ----------
def schlyter_errs(step_days, start, end):
    errs_s, errs_m = [], []
    d = start
    while d <= end:
        dt = datetime(d.year, d.month, d.day, 12, tzinfo=timezone.utc)
        dn = schlyter._day_number(dt)
        slon, sM, sw = schlyter.sun_position(dn)
        mlon = schlyter.moon_longitude(dn, sM, sw)
        es = abs(_wrap180(slon - lon_apparent(SUN, dt))) * 60.0
        em = abs(_wrap180(mlon - lon_apparent(MOON, dt))) * 60.0
        errs_s.append(es); errs_m.append(em)
        d += timedelta(days=step_days)
    def stats(v):
        v2 = sorted(v)
        return {"n": len(v), "max_arcmin": round(max(v), 2),
                "mean_arcmin": round(sum(v) / len(v), 2),
                "p95_arcmin": round(v2[int(0.95 * len(v2))], 2)}
    return stats(errs_s), stats(errs_m)
s_daily, m_daily = schlyter_errs(1, date(2014, 3, 20), date(2036, 3, 19))
s_cent, m_cent = schlyter_errs(7, date(1904, 3, 20), date(2053, 3, 19))
results["c1_schlyter_daily_docosadeV"] = {"sun": s_daily, "moon": m_daily}
results["c1_schlyter_weekly_century"] = {"sun": s_cent, "moon": m_cent}

# ---------- (c2) Schlyter equinox solver vs DE421 equinox ----------
eq_errs = []
for y in range(2014, 2037):
    theirs = schlyter.march_equinox_utc(y)
    truth = equinox_utc(y)
    eq_errs.append({"year": y, "err_minutes": round((theirs - truth).total_seconds() / 60.0, 2)})
results["c2_schlyter_equinox"] = {
    "max_abs_err_minutes": max(abs(e["err_minutes"]) for e in eq_errs),
    "rows": eq_errs}

# almanac cross-check of my equinox solver (3 sample years)
xchk = []
ts0 = TS.utc(2020, 1, 1); ts1 = TS.utc(2033, 1, 1)
times, events = almanac.find_discrete(ts0, ts1, almanac.seasons(EPH))
for t, e in zip(times, events):
    if e == 0:  # March equinox
        dt = t.utc_datetime()
        mine = equinox_utc(dt.year)
        xchk.append({"year": dt.year, "diff_seconds_vs_almanac": round(abs((dt - mine).total_seconds()), 2)})
results["c0_equinox_solver_xcheck"] = xchk

# ---------- (c3) issued faces ----------
# printed values as total arcminutes
STATED = [
    ("prime-collapse-report", datetime(2026, 12, 1, 15, 11, tzinfo=timezone.utc), 249*60+26, 164*60+7),
    ("stage-c-seal", datetime(2026, 12, 1, 16, 14, tzinfo=timezone.utc), 249*60+29, 164*60+42),
    ("twin-rails-seal", datetime(2026, 12, 2, 1, 41, tzinfo=timezone.utc), 249*60+52, 169*60+57),
    ("hbk-deep-dive", datetime(2026, 12, 2, 22, 44, tzinfo=timezone.utc), 250*60+46, 181*60+26),
]
stated_rows = []
for name, dt, ps, pm in STATED:
    ts_ = lon_apparent(SUN, dt) * 60.0
    tm_ = lon_apparent(MOON, dt) * 60.0
    stated_rows.append({"face": name, "instant_utc": dt.isoformat(),
        "sol_printed": ps, "sol_true_arcmin": round(ts_, 2),
        "sol_err_vs_round": ps - round(ts_), "sol_err_vs_floor": ps - math.floor(ts_),
        "luna_printed": pm, "luna_true_arcmin": round(tm_, 2),
        "luna_err_vs_round": pm - round(tm_), "luna_err_vs_floor": pm - math.floor(tm_)})
results["c3_stated_instant_faces"] = stated_rows

EXIST = [
    ("axoneme-plate", date(2026, 11, 29), 247*60+38, 139*60+31),
    ("sigil-plate", date(2026, 11, 30), 248*60+8, 151*60+23),
    ("tritone", date(2026, 12, 1), 249*60+23, 163*60+27),
    ("stage-c-report", date(2026, 12, 1), 249*60+27, 164*60+17),
    ("owners-install", date(2026, 12, 1), 249*60+7, 164*60+36),
    ("ampere-maxwell", date(2026, 12, 1), 249*60+41, 167*60+27),
    ("euler-helix", date(2026, 12, 1), 249*60+45, 168*60+19),
    ("euler-annex", date(2026, 12, 1), 249*60+45, 168*60+27),
    ("gaussian", date(2026, 12, 1), 249*60+47, 168*60+44),
    ("qvbr-sheet-embed", date(2026, 12, 1), 249*60+48, 168*60+59),
    ("holonomy", date(2026, 12, 1), 249*60+45, 168*60+19),
    ("twin-rails-xref", date(2026, 12, 1), 249*60+53, 169*60+52),
    ("prime-polar", date(2026, 12, 1), 249*60+26, 164*60+4),
    ("entropy", date(2026, 12, 1), 249*60+27, 164*60+17),
    ("mobius-torus", date(2026, 12, 1), 249*60+44, 168*60+2),
    ("dial-sweep", date(2026, 12, 1), 249*60+47, 168*60+44),
    ("h-interlace", date(2026, 12, 1), 249*60+25, 168*60+28),
    ("prime-minus-index", date(2026, 12, 1), 249*60+51, 169*60+31),
    ("vector-calculus", date(2026, 12, 2), 249*60+47, 173*60+11),
    ("stage-d-report", date(2026, 12, 2), 250*60+24, 176*60+45),
    ("rvth-pilot", date(2026, 12, 2), 250*60+26, 177*60+13),
    ("seven-princes", date(2026, 12, 2), 250*60+22, 180*60+47),
    ("gap-17-addendum", date(2026, 12, 2), 250*60+23, 176*60+33),
    ("gap-11-addendum", date(2026, 12, 2), 250*60+24, 176*60+46),
]
exist_rows = []
for name, d, ps, pm in EXIST:
    start = datetime(d.year, d.month, d.day, 0, 0, tzinfo=DET).astimezone(timezone.utc)
    hits_sol, hits_both = [], []
    for k in range(0, 24 * 30 + 1):  # 2-minute steps
        dt = start + timedelta(minutes=2 * k)
        if round(lon_apparent(SUN, dt) * 60.0) == ps:
            hits_sol.append(dt)
            if round(lon_apparent(MOON, dt) * 60.0) == pm:
                hits_both.append(dt)
    exist_rows.append({"face": name, "date": str(d),
        "sol_window_minutes": len(hits_sol) * 2,
        "joint_match": len(hits_both) > 0,
        "joint_first_utc": hits_both[0].isoformat() if hits_both else None})
results["c3_existence_faces"] = exist_rows

# ---------- (d) dies + Moon/Day on issued faces ----------
ISSUED_MD = [
    (date(2026, 11, 29), "Dies Solis", 10, 3), (date(2026, 11, 30), "Dies Lunae", 10, 4),
    (date(2026, 12, 1), "Dies Martis", 10, 5), (date(2026, 12, 2), "Dies Mercurii", 10, 6),
]
results["d_issued"] = [{"date": str(d), "printed_dies": pd_, "mech_dies": skill_face(d)["dies"],
                        "dies_ok": skill_face(d)["dies"] == pd_,
                        "printed_moon_day": [m, dd], "mech_moon_day": [skill_face(d)["moon"], skill_face(d)["day"]]}
                       for d, pd_, m, dd in ISSUED_MD]
# dies exhaustively over docosade V
bad = 0
d = date(2014, 3, 20)
while d <= date(2036, 3, 19):
    if skill_face(d)["dies"] != LATIN[d.weekday()]:
        bad += 1
    d += timedelta(days=1)
results["d_dies_exhaustive_docosadeV"] = {"days_checked": (date(2036, 3, 19) - date(2014, 3, 20)).days + 1, "mismatches": bad}

# ---------- Ethiopian comparator ----------
EPOCH_RD = 2796  # 1 Maskaram 1 EE = RD 2796 (29 Aug 8 CE Julian)
def eth_to_rd(y, m, d):
    return EPOCH_RD - 1 + 365 * (y - 1) + y // 4 + 30 * (m - 1) + d
def rd_to_eth(rd):
    y = (4 * (rd - EPOCH_RD) + 1463) // 1461
    m = (rd - eth_to_rd(y, 1, 1)) // 30 + 1
    d = rd + 1 - eth_to_rd(y, m, 1)
    return y, m, d
def greg_to_rd(d):
    return d.toordinal() + 1  # RD 1 = 1 Jan 1 CE proleptic Gregorian; date.toordinal() has that epoch at 1 -> RD = ordinal... verify below
# Reingold: fixed date RD 1 = Jan 1, 1 CE (Gregorian). datetime ordinal: Jan 1 year 1 = 1. So RD == ordinal.
def rd_to_greg(rd):
    return date.fromordinal(rd)
eth_rows = []
for y in range(1904, 2052):
    eq = equinox_utc(y).date()
    ey, em, ed = rd_to_eth(eq.toordinal())
    doy = 30 * (em - 1) + ed
    eth_rows.append({"greg_year": y, "eth_year": ey, "eth_month": em, "eth_day": ed, "eth_day_of_year": doy})
doys = [r["eth_day_of_year"] for r in eth_rows]
results["e_ethiopian"] = {
    "equinox_eth_dayofyear_1904": doys[0], "equinox_eth_dayofyear_2051": doys[-1],
    "equinox_eth_dayofyear_min": min(doys), "equinox_eth_dayofyear_max": max(doys),
    "drift_days_per_century_vs_seasons": round((doys[-1] - doys[0]) / (2051 - 1904) * 100, 3),
    "eth_date_of_2026_12_02": list(rd_to_eth(date(2026, 12, 2).toordinal())),
    "eth_leap_law": "Pagumen 6 when year mod 4 == 3; year length 365.25 mean vs tropical 365.2422",
    "house_anchor_drift": "0 by construction (Moon 1 Day 1 re-anchors at each true equinox)",
}

print(json.dumps(results, indent=1, default=str))
with open("/home/hatch/workspace/thelemic/clock_audit_results.json", "w") as f:
    json.dump(results, f, indent=1, default=str)
