# 93
# "Method of Science, Aim of Religion."
# XV day of December, Dies Martis, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# Scientific Illuminism — Enterprise, Educational, Research & Development
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
"""TRIANGLE_TEST — Module 03: Maya hearth Alnitak, Saiph, Rigel + M42 center.

DOCTRINE: the hearth triangle is tested as geometry: angular separations
computed from stated J2000 coordinates, M42 seated as center point and
its distances to each vertex reported. Whether M42 is the centroid is a
measured question, not an assumed one — centroid offset is printed.
MECHANISM: haversine great-circle separation. Coordinates (J2000,
standard catalog values as in SIMBAD / Hipparcos / Messier catalog):
  Alnitak zeta Ori  RA 05h40m45.5s Dec -01d56m34s
  Saiph   kappa Ori RA 05h47m45.4s Dec -09d40m11s
  Rigel   beta Ori  RA 05h14m32.3s Dec -08d12m06s
  M42     Orion Neb RA 05h35m17.3s Dec -05d23m28s (1344 +/- 20 ly seat
  from founder README source credit; distance not used in separations)
"""
import math

STARS = {
    "Alnitak": (85.1896, -1.9428),
    "Saiph": (86.9391, -9.6697),
    "Rigel": (78.6345, -8.2017),
    "M42": (83.8221, -5.3911),
}
VERTICES = ("Alnitak", "Saiph", "Rigel")


def separation_deg(a, b):
    """MECHANISM: haversine angular separation in degrees."""
    ra1, dec1 = map(math.radians, STARS[a])
    ra2, dec2 = map(math.radians, STARS[b])
    h = (math.sin((dec2 - dec1) / 2) ** 2
         + math.cos(dec1) * math.cos(dec2) * math.sin((ra2 - ra1) / 2) ** 2)
    return math.degrees(2 * math.asin(math.sqrt(h)))


def triangle_sides():
    return {(a, b): separation_deg(a, b)
            for i, a in enumerate(VERTICES) for b in VERTICES[i + 1:]}


def center_report():
    """M42 to each vertex + offset from vertex centroid (small-angle mean).
    PARTING test: M42 is hearth center by seat; centroid agreement is
    measured and printed, whatever it says."""
    dists = {v: separation_deg("M42", v) for v in VERTICES}
    cra = sum(STARS[v][0] for v in VERTICES) / 3.0
    cdec = sum(STARS[v][1] for v in VERTICES) / 3.0
    dra = (STARS["M42"][0] - cra) * math.cos(math.radians(cdec))
    offset = math.hypot(dra, STARS["M42"][1] - cdec)
    return {"m42_to_vertex_deg": dists, "centroid_offset_deg": offset}


# Full Inquiries: I-02, I-06, I-08, I-09 (see inquiries.py)
# 93 — Live, Love, and let Love, Live.
