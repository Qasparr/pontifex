#!/usr/bin/env python3
# =============================================================================
# "Strength in difficulties." — the motto on the stone, VIGOR IN ARDUIS
#
# Thelemic date: VII day of December, Dies Lunae, Sol in 15° 55' Sagittarius,
# Luna in 4° 51' Sagittarius, Moon 10 / Day 11 of 28, Anno V:xii e.n.
#
# 93.
#
# network_is_live.py — the Vestigator's arithmetic battery for the audit of
# "THE NETWORK IS LIVE — FINDINGS REPORT" (Marchesi / Victorist Collective).
#
# By Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice.
#
# METHOD (Scientific Illuminism): every number the audit spends is struck
# here, from stated inputs, and printed with its inputs beside it. The
# battery weighs arithmetic and dates only; the heraldic record, the live
# site, and the post's own words are weighed in the audit's courts, not in
# code. A number without its reasoning is not shippable: each block below
# states what it counts and why the count is the claim's own.
#
# MECHANISM: pure stdlib (datetime arithmetic, integer sums). Self-tests
# run first and must pass before any figure is struck; a failed test stops
# the battery rather than letting a wrong figure through.
#
# Live, Love, and let Love, Live. — 93.
# All Rights Reserved, Without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# =============================================================================

from datetime import date, datetime

FAILURES = []


def check(name, got, want):
    """DOCTRINE: a self-test is a gate, not a decoration. Failures are
    collected and printed, and the battery exits nonzero if any stands."""
    ok = got == want
    print(f"  [{'PASS' if ok else 'FAIL'}] {name}: got {got!r}, want {want!r}")
    if not ok:
        FAILURES.append(name)


def main():
    print("SELF-TESTS")
    # The tassel rows are the claim's own arithmetic (V11): a triangular
    # sum. The test pins the formula before it is spent on any rank.
    check("triangular sum 1+2+3+4+5", sum(range(1, 6)), 15)
    check("triangular sum 1+2+3+4", sum(range(1, 5)), 10)
    check("triangular sum 1+2+3", sum(range(1, 4)), 6)
    check("tenure span 1944-1907", 1944 - 1907, 37)
    if FAILURES:
        print(f"BATTERY STOPPED: {len(FAILURES)} self-test(s) failed.")
        return 1

    print("\n1. THE GALERO COUNTS (V11, V12) — rows of tassels per side")
    # Catholic Encyclopedia, 'Ecclesiastical Heraldry': cardinal scarlet,
    # 15 a side in rows 1,2,3,4,5; patriarch 15 (green, gold-interwoven);
    # archbishop 10 in rows 1,2,3,4; bishop 6 in rows 1,2,3.
    for rank, rows in [("cardinal", 5), ("patriarch", 5),
                       ("archbishop", 4), ("bishop", 3)]:
        per_side = sum(range(1, rows + 1))
        print(f"  {rank:11s} rows 1..{rows} -> {per_side} per side, "
              f"{2 * per_side} in the whole achievement")

    print("\n2. THE TENURE (V16) — O'Connell at Boston")
    # Installed 30 Aug 1907; died in office 22 Apr 1944 (record).
    start, end = date(1907, 8, 30), date(1944, 4, 22)
    days = (end - start).days
    print(f"  {start} -> {end}: {days} days = {days / 365.2425:.2f} years; "
          f"the post's '(1907-1944)' spans {1944 - 1907} calendar years")
    print(f"  created cardinal 27 Nov 1911 -> {1911 - 1907} years into the "
          f"tenure; a carving bearing a cardinal's galero dates to 1911 "
          f"at the earliest")

    print("\n3. THE AGE OF THE 'ANCIENT' CARVING (V18)")
    post = date(2026, 12, 7)
    earliest = date(1911, 11, 27)  # the cardinalate: galero's first day
    print(f"  earliest possible carving date (cardinalate): {earliest}; "
          f"age at the post: {(post - earliest).days / 365.2425:.1f} years "
          f"at most")

    print("\n4. THE IMAGE CLOCK AGAINST THE POST CLOCK (V10)")
    # The attached interface image's internal timestamps run 02:14:01 to
    # 02:14:08; the post is stamped 01:48:19 EST. Zones are unstated in
    # the image, so the battery prints the raw delta and no more.
    img = datetime(2026, 12, 7, 2, 14, 8)
    pst = datetime(2026, 12, 7, 1, 48, 19)
    delta = (img - pst).total_seconds()
    print(f"  image clock 02:14:08 - post stamp 01:48:19 = {delta:.0f} s "
          f"({delta / 60:.1f} min) — the image's minute is LATER than the "
          f"post's, zones unstated; printed as a coordinate, not a verdict")

    print("\n5. THE SITE'S INDEXED LOG AGAINST THE POST (V5)")
    # The search-index cache of sovereign-dominion.com/bridge (crawled
    # ~2026-11-28/29) carries event entries timestamped 2026-11-28.
    latest_indexed = date(2026, 11, 28)
    print(f"  latest indexed Bridge entry: {latest_indexed}; post date: "
          f"{post}; gap = {(post - latest_indexed).days} days")

    print("\n6. THE DOMAIN'S AGE (Vestigator, live-state court)")
    # sovereign-dominion.com appears in a newly-registered-domains list
    # dated 2026-10-15.
    registered = date(2026, 10, 15)
    print(f"  registration list date: {registered}; days to the post: "
          f"{(post - registered).days}")

    print("\n7. THE FOUR LOG LABELS OF FINDING 3 (V5)")
    # Exact-string site searches for the post's four log entry types,
    # run 2026-12-07: each returned no results at the domain.
    labels = ["[NODE ACTIVATED]", "[QUESTION ASKED]", "[NODE ONLINE]",
              "[SYNC] — Mothership Link Stable"]
    for lab in labels:
        print(f"  site search {lab!r}: 0 results at sovereign-dominion.com")

    print("\nBATTERY COMPLETE — all figures above are the audit's to spend.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
