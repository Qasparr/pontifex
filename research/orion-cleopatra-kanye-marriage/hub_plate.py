# 93
# "Method of Science, Aim of Religion."
# XV day of December, Dies Martis, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# Scientific Illuminism — Enterprise, Educational, Research & Development
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
"""HVB_PLATE — Module 02: 8 spokes, direction only, plus Procyon correction.

DOCTRINE: spokes carry DIRECTION ONLY — no distance, no magnitude claim.
Marriage seats, with partings printed:
- COMPASS WEST seats honestly on the W spoke (azimuth 270 deg): west is
  west in both instruments. AGREEMENT, exact.
- CLEO courses 6-13 are eight arcs; spokes are eight. Count agrees.
  PARTING at the office coordinate: a course is selected by TIME
  (apparent solar hour, cleo_seat.course_of_hour); a spoke is selected
  by AZIMUTH. Mapping course->spoke by index is CONSTRUCTED display
  only, never identity. The code returns it labeled as such.
- Mother vowels A·E·I·O·U (five) do NOT seat on eight spokes; no
  mapping is offered. PARTING: 5 != 8, printed, not smoothed.
MECHANISM: Procyon correction = position-angle offset of Procyon
(alpha CMi, J2000 RA 07h39m18s Dec +05d13m) from the Orion hub center
(Betelgeuse alpha Ori J2000 RA 05h55m10s Dec +07d24m), computed, so the
E/NE spokes can be corrected toward the Winter Triangle vertex.
"""
import math

SPOKES = (("N", 0.0), ("NE", 45.0), ("E", 90.0), ("SE", 135.0),
          ("S", 180.0), ("SW", 225.0), ("W", 270.0), ("NW", 315.0))

# J2000 coordinates, degrees (standard catalog values, e.g. SIMBAD/Hipparcos)
BETELGEVSE = (88.7929, 7.4070)    # alpha Orionis — hub center seat
PROCYON = (114.8255, 5.2249)      # alpha Canis Minoris


def spoke(name):
    for n, az in SPOKES:
        if n == name:
            return az
    raise KeyError(name)


def compass_west_spoke():
    """AGREEMENT seat: COMPASS WEST == W spoke, 270 deg."""
    return ("W", spoke("W"))


def course_display_spoke(course):
    """CONSTRUCTED display mapping by index (course 6->N ... 13->NW).
    PARTING: temporal selector != azimuthal spoke; label travels."""
    if course not in range(6, 14):
        raise ValueError("course outside 6..13")
    name, az = SPOKES[course - 6]
    return {"course": course, "spoke": name, "azimuth_deg": az,
            "tier": "CONSTRUCTED display only — course is temporal, spoke azimuthal"}


def position_angle_deg(from_radec, to_radec):
    """MECHANISM: great-circle position angle, degrees east of north."""
    ra1, dec1 = map(math.radians, from_radec)
    ra2, dec2 = map(math.radians, to_radec)
    dra = ra2 - ra1
    y = math.sin(dra)
    x = math.cos(dec1) * math.tan(dec2) - math.sin(dec1) * math.cos(dra)
    return math.degrees(math.atan2(y, x)) % 360.0


def procyon_correction_deg():
    """MECHANISM: PA Betelgeuse->Procyon minus E spoke (90 deg)."""
    return position_angle_deg(BETELGEVSE, PROCYON) - 90.0


# Full Inquiries: I-02, I-05, I-07, I-08 (see inquiries.py)
# 93 — Live, Love, and let Love, Live.
