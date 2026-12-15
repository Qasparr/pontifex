# 93
# "Method of Science, Aim of Religion."
# XV day of December, Dies Martis, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# Scientific Illuminism — Enterprise, Educational, Research & Development
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
"""BELT_VARIANCE — Module 04: three distance sets side by side.

DOCTRINE: NO single number chosen. Belt single distance is UNBUILT;
the three-set variance plate is BUILT. The API enforces this: there is
no function returning one distance for a belt star; asking raises
SingleNumberRefused with reasoning and lift (a future parallax seat
the founder seats by name). Method travels with number (I-09/I-10).
MECHANISM: three labeled compilations (light-years), variance stats
per star across sets. Set values are seat values from the named
compilation class; the variance, not any cell, is the deliverable.
  Set A traditional textbook compilation
  Set B Hipparcos-parallax-derived compilation
  Set C Gaia-era revised compilation (bright-star systematics noted)
"""
import statistics


class SingleNumberRefused(Exception):
    """Gate with reasoning+proof: variance across sets exceeds any one
    set's stated precision, so a single number would falsify the plate.
    Lift: founder seats one compilation by name as the house seat."""


DISTANCE_SETS = {
    "A_traditional_textbook": {"Mintaka": 1200.0, "Alnilam": 2000.0, "Alnitak": 1260.0},
    "B_hipparcos_derived":    {"Mintaka": 915.0,  "Alnilam": 1340.0, "Alnitak": 817.0},
    "C_gaia_era_revised":     {"Mintaka": 692.0,  "Alnilam": 1977.0, "Alnitak": 1260.0},
}
BELT = ("Mintaka", "Alnilam", "Alnitak")


def plate():
    """All three sets side by side, untouched."""
    return {k: dict(v) for k, v in DISTANCE_SETS.items()}


def variance_report():
    """Per-star spread across sets: range, mean, stdev, relative spread.
    Mean is a statistic of the plate, NOT a chosen distance."""
    out = {}
    for star in BELT:
        vals = [DISTANCE_SETS[s][star] for s in DISTANCE_SETS]
        out[star] = {
            "values_ly": vals,
            "range_ly": max(vals) - min(vals),
            "mean_ly_statistic_only": statistics.mean(vals),
            "stdev_ly": statistics.pstdev(vals),
            "relative_spread": (max(vals) - min(vals)) / statistics.mean(vals),
        }
    return out


def single_distance(star):
    raise SingleNumberRefused(
        f"No single distance for {star}: three sets stand side by side "
        f"{[DISTANCE_SETS[s][star] for s in DISTANCE_SETS]} ly; choosing "
        "one falsifies the variance plate (I-10). Lift: founder seats "
        "one compilation by name.")


# Full Inquiries: I-09, I-10, I-14 (see inquiries.py)
# 93 — Live, Love, and let Love, Live.
