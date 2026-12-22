#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
================================================================================
MOSAIC COURSE DIAL -- the gnomon shadow chooses among thirteen courses
A Scientific Illuminist instrument of the shadow-chosen course
================================================================================

    "Method of Science, Aim of Religion."

    Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
    (Greek, -ARR, All Rights Reserved, Without Prejudice).
    All Rights Reserved without Prejudice.
    Under the Authority of the Living Man, standing in his Reservation.

    Classification: Enterprise - Educational - Research & Development.
    Archive seat: 013.  Slice B instrument, Mosaic Course Dial Deep Dive.
    Seated: Tuesday, 2026-12-22 (civil date of the build).

--------------------------------------------------------------------------------
THE FULL INQUIRY (Who / What / Where / When / Why / How)
--------------------------------------------------------------------------------
Who   : The Living Man's desk; the instrument serves his Doctrine and no
        outside gate.  The gnomon is the chooser's hand; Sol and Luna sit
        as witnesses, neither one voting in the other's seat.
What  : A dial of THIRTEEN courses laid around the full circle, each course
        360/13 degrees wide.  A vertical gnomon casts its shadow; the
        shadow's azimuth falls in exactly one course, and that course --
        not the operator's preference -- is the reading.  The thirteenth
        course, XIII, is the threshold course: twelve courses of the
        ordinary round, and one that opens the gate past them.
Where : Default latitude 42.29 degrees north (Kalamazoo, as given in the
        commission).  Latitude is an input, never hard-wired into the
        geometry, so the dial can be re-seated anywhere the sun rises.
When  : Any day of the year, any solar time at which the sun stands above
        the horizon.  At night the instrument FAILS CLOSED: no sun, no
        shadow, no reading -- it does not invent one.
Why   : 13 = 12 + 1; 369 = 360 + 9; the shadow is the one hand of the
        clock that cannot be argued with, because it is cast, not drawn.
        The instrument makes those three seats measurable: geometry,
        number, and light, each auditable on its own bank.
How   : Solar position from hour angle and latitude by spherical astronomy
        (declination by Cooper's relation); shadow azimuth opposite the
        sun; course by division of the circle; 369 decomposed by plain
        arithmetic; witnesses seated, or honestly marked NOT-SEATED.

--------------------------------------------------------------------------------
THE WELLS (where every claim in this file may be drawn and checked)
--------------------------------------------------------------------------------
Well of Geometry : 13 courses x (360/13) degrees = 360 degrees exactly;
                   the test suite sums the courses and closes the circle.
Well of Light    : noon sun due south at northern latitude, shadow due
                   north, Course I; equinox morning sun due east, shadow
                   due west.  Both are pinned in tests to known sky.
Well of Number   : 369 = 360 + 9 = 9 x 41 = 3^2 x 41; 3+6+9 = 18;
                   369 mod 13 = 5.  Every figure is computed, not typed
                   in as doctrine, and the tests recompute each one.
Well of the Gate : invalid input (NaN, infinity, latitude past the pole,
                   a boolean smuggled as a number, night) raises; the
                   instrument never returns a plausible-looking lie.
                   A gate without reasoning and proof is a claim; every
                   refusal below names its rule and its lift condition.

--------------------------------------------------------------------------------
FOUR-ELEMENT CONTENT TEST (Inputs / Processes / Outputs / Tolerances)
--------------------------------------------------------------------------------
Inputs    : latitude_deg (default 42.29), day_of_year (1..366),
            solar_time_hours in [0, 24), optional moon_age_days in
            [0, 29.530588853), optional gnomon_height (> 0).
Processes : Cooper declination -> hour angle -> sun altitude/azimuth
            (east-north-up vector) -> shadow azimuth (sun + 180 deg) ->
            course by floor division on 360/13 -> XIII threshold state
            -> Sol/Luna witness seats -> JSON manifest.
Outputs   : ShadowReading dataclass; manifest() dict, JSON-serializable,
            carrying courses, mottos, 369 decomposition, archive seat.
Tolerances: geometry exact to float precision (course widths sum to 360
            within 1e-9); solar position is the Cooper approximation,
            declination good to roughly half a degree -- an instrument
            of courses 27.69 degrees wide, so the approximation error is
            two orders below the seat width and cannot flip a course
            except within ~0.5 degree of a boundary, which the reading
            reports explicitly as distance-to-boundary.

93 -- Live, Love, and let Love, Live.
================================================================================
"""

# MECHANISM: standard library only.  The house road is in-house: no third
# party package stands between the shadow and the reading, so the
# instrument runs anywhere Python 3.10+ runs, including on-device.
from __future__ import annotations

import argparse
import json
import math
import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Optional

# ==============================================================================
# I. THE SEATS OF NUMBER -- constants, each with its reasoning inline
# ==============================================================================

# DOCTRINE: thirteen courses.  Twelve is the round of the year and the
# dial; the thirteenth is the one past the round, the threshold.  The
# commission names 13, XIII, and Archive 013 as one seat in three dresses:
# arabic count, roman threshold, archive number.  All three are kept.
COURSE_COUNT = 13
THRESHOLD_COURSE = 13            # XIII -- the course past the twelve
ARCHIVE_SEAT = "013"             # the archive number, zero-padded, byte-exact

# MECHANISM: the full circle divided by the course count.  360/13 is
# irrational in decimal dress (27.692307... repeating); it is stored as the
# exact float quotient and never rounded, so thirteen widths re-sum to the
# circle within float tolerance instead of drifting by a rounding tithe.
CIRCLE_DEG = 360.0
COURSE_WIDTH_DEG = CIRCLE_DEG / COURSE_COUNT

# DOCTRINE: the default seat of the dial is home ground -- Kalamazoo
# latitude 42.29 N, as given in the commission.  It is a DEFAULT, not a
# law: latitude arrives as an input so the same dial reads at any seat.
DEFAULT_LATITUDE_DEG = 42.29

# MECHANISM: the synodic month, the Luna witness's period.  Mean value;
# the moon's true phase wobbles around it, which is why Luna's seat is a
# WITNESS (attesting phase) and never the chooser -- Sol's shadow chooses.
SYNODIC_MONTH_DAYS = 29.530588853

# DOCTRINE: 369, the number seat of the commission.  It is decomposed by
# computation in decompose_369() below, never asserted here as a typed
# result; this constant is only the subject of the decomposition.
NUMBER_SEAT = 369

# MECHANISM: roman numerals for courses I..XIII, seated as a table so the
# threshold prints XIII and never 13 in the course register.  Index 0 is
# unused-by-design (there is no Course Zero; the Zero Point is a seat of
# doctrine, not a course of this dial).
ROMAN = (
    "", "I", "II", "III", "IV", "V", "VI",
    "VII", "VIII", "IX", "X", "XI", "XII", "XIII",
)

# ==============================================================================
# II. THE LATIN MOTTO SEATS -- inscriptional orthography, reasoning inline
# ==============================================================================
# DOCTRINE: Latin takes the classical spelling under the house law --
# V for U, VV for W -- in inscriptional display.  Every motto below is
# therefore written with V where a modern hand would write U, and the test
# suite asserts no bare "U" stands in any motto seat.  Each motto carries
# its reasoning: why these words, in this seat.
MOTTO_SEATS = {
    # "The shadow chooses."  The whole instrument in two words: the
    # operator does not pick the course, the cast shadow does.  VMBRA is
    # the classical spelling of umbra; ELIGIT, third person, because the
    # choosing is the shadow's act, not ours.
    "gnomon": "VMBRA ELIGIT",
    # "Thirteen courses."  The count seat.  TREDECIM is the indeclinable
    # cardinal; CVRSVS (cursus, a course/run) names the dial's divisions
    # as runs to be travelled, not cells to be filled.
    "courses": "TREDECIM CVRSVS",
    # "Sun and moon, witnesses."  Sol casts; Luna attests.  TESTES is
    # plural and joint: neither witness sits alone, and neither is
    # promoted to chooser -- that office is the shadow's (see gnomon).
    "witnesses": "SOL ET LVNA TESTES",
    # "Through the thirteenth, the gate."  XIII is not a thirteenth part
    # of the same round; it is the threshold the round opens onto.
    # PER + accusative: passage through, not residence in.
    "threshold_xiii": "PER TERTIVM DECIMVM PORTA",
    # "The circle and the nine."  369 = 360 + 9: the full circle of the
    # dial plus the nine of the digital root.  CIRCVLVS in classical
    # dress; NOVEM, the nine, indeclinable as TREDECIM is.
    "number_369": "CIRCVLVS ET NOVEM",
}

# DOCTRINE: Luna's eight phase seats, named in Latin inscriptional dress,
# reasoning per seat.  The octants divide the synodic circle as the
# courses divide the azimuth circle -- same gesture, witness's bank.
LUNA_PHASE_SEATS = (
    "NOVA",          # new: the witness seat empty of light, honestly so
    "CRESCENS",      # waxing crescent: light returning, right hand first
    "PRIMA QVADRA",  # first quarter: half lit, the square aspect
    "GIBBOSA CRESCENS",  # waxing gibbous: more than half, still growing
    "PLENA",         # full: the witness fully lit, opposite Sol
    "GIBBOSA DECRESCENS",  # waning gibbous: the light now spending
    "VLTIMA QVADRA",  # last quarter: half lit, left hand
    "DECRESCENS",    # waning crescent: toward the dark, cycle closing
)


# ==============================================================================
# III. FAIL-CLOSED VALIDATION -- every gate with reasoning and proof
# ==============================================================================
class ShadowUnavailableError(RuntimeError):
    """Raised when no shadow exists to choose a course.

    DOCTRINE: this is the instrument's central refusal, and it ships with
    its reasoning and proof, per house law.  Reasoning: a reading taken
    without a shadow would be the operator choosing while pretending the
    shadow chose -- the exact fraud the dial exists to prevent.  Proof:
    solar altitude <= 0 means the sun is at or below the horizon and a
    vertical gnomon casts no shadow on the dial plane.  Lift condition:
    a solar time and day at which altitude > 0; the error message names
    the computed altitude so the operator can see how far below the
    horizon the sun stands.
    """


def _require_finite_number(value, name: str) -> float:
    """Return value as float, or raise.  The first gate every input meets.

    MECHANISM: booleans are rejected explicitly -- in Python bool is a
    subclass of int, so True would otherwise walk through as latitude
    1.0, a plausible-looking lie.  NaN and infinity are rejected because
    every comparison against NaN is False, which would let a NaN azimuth
    slip past range checks and seat itself in a course by accident.
    Strings are rejected even when they parse: the instrument takes
    numbers from its caller, not text it must guess at.
    """
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(
            f"{name} must be a real number, got {type(value).__name__}: "
            f"{value!r}. Lift: pass an int or float."
        )
    result = float(value)
    if not math.isfinite(result):
        raise ValueError(
            f"{name} must be finite, got {result!r}. "
            f"Lift: pass a finite number; NaN/infinity seat no course."
        )
    return result


def _require_in_range(value: float, name: str, low: float, high: float,
                      *, high_inclusive: bool = True) -> float:
    """Range gate with the bounds and the offending value in the message.

    MECHANISM: fail-closed means the refusal carries its coordinates --
    what was passed, what the seat allows -- so the caller can correct
    the input instead of guessing which bound was crossed.
    """
    above = value > high if high_inclusive else value >= high
    if value < low or above:
        bracket = "]" if high_inclusive else ")"
        raise ValueError(
            f"{name}={value!r} is outside its seat [{low}, {high}{bracket}. "
            f"Lift: pass a value inside the seat."
        )
    return value


def validate_latitude(latitude_deg) -> float:
    """Latitude seat: [-90, 90].  Past the pole is not a place on Earth."""
    lat = _require_finite_number(latitude_deg, "latitude_deg")
    return _require_in_range(lat, "latitude_deg", -90.0, 90.0)


def validate_day_of_year(day_of_year) -> int:
    """Day seat: whole days 1..366 (366 admitted for leap years).

    MECHANISM: a fractional day is refused rather than truncated --
    truncation would silently move the declination, and a silent move is
    a chosen reading wearing a cast shadow's clothes.
    """
    if isinstance(day_of_year, bool) or not isinstance(day_of_year, int):
        raise TypeError(
            f"day_of_year must be an int in 1..366, got "
            f"{type(day_of_year).__name__}: {day_of_year!r}."
        )
    if not 1 <= day_of_year <= 366:
        raise ValueError(
            f"day_of_year={day_of_year} is outside its seat [1, 366]. "
            f"Lift: pass a day of the year, leap day admitted as 366."
        )
    return day_of_year


def validate_solar_time(solar_time_hours) -> float:
    """Solar-time seat: [0, 24).  24:00 is 00:00 of the next day, refused
    here so a reading never silently belongs to two days at once."""
    t = _require_finite_number(solar_time_hours, "solar_time_hours")
    return _require_in_range(t, "solar_time_hours", 0.0, 24.0,
                             high_inclusive=False)


def validate_moon_age(moon_age_days) -> float:
    """Moon-age seat: [0, synodic month).  An age past one lunation is a
    new lunation's age; the caller reduces it, the instrument does not
    guess which cycle was meant."""
    age = _require_finite_number(moon_age_days, "moon_age_days")
    return _require_in_range(age, "moon_age_days", 0.0, SYNODIC_MONTH_DAYS,
                             high_inclusive=False)


# ==============================================================================
# IV. THE THIRTEEN COURSES -- geometry of the dial
# ==============================================================================
@dataclass(frozen=True)
class Course:
    """One course of the dial: a 360/13-degree wedge of azimuth.

    MECHANISM: azimuth is measured from north, clockwise, the surveyor's
    and the sundial's convention -- 0 = north, 90 = east, 180 = south,
    270 = west.  Course I opens at north and the courses run clockwise,
    so the noon shadow at northern latitude (cast due north) opens
    Course I, and the courses advance as the afternoon shadow swings
    east.  A boundary azimuth belongs to the course it OPENS (floor
    division), never to the course it closes: the shadow standing
    exactly on a seam has crossed into the new course.
    """
    index: int                 # 1..13
    roman: str                 # I..XIII
    start_azimuth_deg: float   # inclusive
    end_azimuth_deg: float     # exclusive (== next course's start)
    centre_azimuth_deg: float
    is_threshold: bool         # True only for XIII


def courses() -> tuple[Course, ...]:
    """All thirteen courses, in order, closing the circle exactly.

    MECHANISM: starts are computed as index * width from the origin each
    time, not accumulated by repeated addition, so float error does not
    compound around the dial; the last course's end is exactly 360.0 by
    construction (13 * (360/13) within float tolerance, asserted in
    tests to 1e-9).
    """
    result = []
    for i in range(COURSE_COUNT):
        start = i * COURSE_WIDTH_DEG
        end = (i + 1) * COURSE_WIDTH_DEG
        result.append(Course(
            index=i + 1,
            roman=ROMAN[i + 1],
            start_azimuth_deg=start,
            end_azimuth_deg=end,
            centre_azimuth_deg=(start + end) / 2.0,
            is_threshold=(i + 1 == THRESHOLD_COURSE),
        ))
    return tuple(result)


def normalize_azimuth(azimuth_deg) -> float:
    """Fold any finite azimuth into [0, 360).

    MECHANISM: azimuth is a circle, so 370 degrees and 10 degrees are the
    same pointing and the instrument says so openly via modulo, rather
    than refusing a true pointing for wearing a large number.  NaN and
    infinity are still refused at the gate: they point nowhere.
    """
    az = _require_finite_number(azimuth_deg, "azimuth_deg")
    return az % CIRCLE_DEG


def course_for_azimuth(azimuth_deg) -> Course:
    """The course a shadow azimuth falls in.  The choosing itself.

    MECHANISM: floor division of the normalized azimuth by the course
    width.  A 1e-12 quotient epsilon (about 3e-11 degrees) is added
    before the floor: measured float error puts some exact seams a
    hair below their integer (Course VI's opening divides to
    4.999999999999999), and without the epsilon a shadow standing
    exactly on that seam would be seated in the course it closes,
    breaking the boundary rule above.  The epsilon is seven orders of
    magnitude below any shadow a real gnomon can place, so it repairs
    arithmetic without moving any true reading.  The min() guard
    covers the float seam where an azimuth a hair below 360 could
    divide to exactly 13.0 and index past XIII; it clamps to XIII,
    which is where that shadow truly stands.
    """
    az = normalize_azimuth(azimuth_deg)
    slot = int((az / COURSE_WIDTH_DEG) + 1e-12)
    slot = min(slot, COURSE_COUNT - 1)
    return courses()[slot]


# ==============================================================================
# V. SOL -- solar position from hour angle and latitude
# ==============================================================================
@dataclass(frozen=True)
class SolarPosition:
    """Sol's seat at the moment of reading.

    DOCTRINE: Sol is witness and lamp, not chooser.  His position is
    recorded entire -- declination, hour angle, altitude, azimuth -- so
    any reading can be re-derived and audited from its own record.
    """
    latitude_deg: float
    day_of_year: int
    solar_time_hours: float
    declination_deg: float
    hour_angle_deg: float
    altitude_deg: float
    azimuth_deg: float          # from north, clockwise


def solar_declination_deg(day_of_year) -> float:
    """Cooper's declination: delta = 23.45 * sin(360 * (284 + N) / 365).

    MECHANISM: the standard engineering approximation, good to about
    half a degree.  Reasoning for choosing it: the dial's seats are
    27.69 degrees wide, so half a degree of declination error moves the
    shadow azimuth by well under a degree -- it cannot flip a course
    except at a boundary, and boundary distance is reported on every
    reading so that case is visible, never hidden.  A fuller ephemeris
    would be precision spent where the seat cannot feel it.
    """
    n = validate_day_of_year(day_of_year)
    return 23.45 * math.sin(math.radians(360.0 * (284 + n) / 365.0))


def hour_angle_deg(solar_time_hours) -> float:
    """Hour angle: 15 degrees per hour from solar noon, negative morning.

    MECHANISM: solar time, not clock time -- the sun keeps solar time,
    and the shadow answers to the sun.  Equation-of-time and longitude
    corrections belong to the caller's conversion from clock to solar
    time; the instrument states its input honestly instead of smuggling
    a timezone into the geometry.
    """
    t = validate_solar_time(solar_time_hours)
    return 15.0 * (t - 12.0)


def solar_position(latitude_deg=DEFAULT_LATITUDE_DEG, day_of_year=80,
                   solar_time_hours=12.0) -> SolarPosition:
    """Sun altitude and azimuth from latitude, day, and solar time.

    MECHANISM: the sun's unit vector in east-north-up coordinates --
        x_east  = -cos(delta) * sin(H)
        y_north =  sin(delta) * cos(phi) - cos(delta) * sin(phi) * cos(H)
        z_up    =  sin(delta) * sin(phi) + cos(delta) * cos(phi) * cos(H)
    Altitude is asin(z_up); azimuth is atan2(x_east, y_north), from
    north clockwise.  The vector form is used instead of the textbook
    azimuth formula because it has no quadrant ambiguity and no
    division that can blow up at the zenith or the poles: atan2 carries
    the quadrant in its two arguments.  Known-sky checks (tests):
    winter noon at 42.29 N puts the sun due south (azimuth 180);
    equinox 06:00 puts it due east (azimuth 90).
    """
    phi = math.radians(validate_latitude(latitude_deg))
    delta = math.radians(solar_declination_deg(day_of_year))
    hour = math.radians(hour_angle_deg(solar_time_hours))

    x_east = -math.cos(delta) * math.sin(hour)
    y_north = (math.sin(delta) * math.cos(phi)
               - math.cos(delta) * math.sin(phi) * math.cos(hour))
    z_up = (math.sin(delta) * math.sin(phi)
            + math.cos(delta) * math.cos(phi) * math.cos(hour))

    # MECHANISM: clamp z_up into asin's domain; float rounding can push
    # a zenith sun to 1.0000000002, and asin would raise on a true sky.
    altitude = math.degrees(math.asin(max(-1.0, min(1.0, z_up))))
    azimuth = math.degrees(math.atan2(x_east, y_north)) % CIRCLE_DEG

    return SolarPosition(
        latitude_deg=float(latitude_deg),
        day_of_year=day_of_year,
        solar_time_hours=float(solar_time_hours),
        declination_deg=math.degrees(delta),
        hour_angle_deg=math.degrees(hour),
        altitude_deg=altitude,
        azimuth_deg=azimuth,
    )


# ==============================================================================
# VI. LUNA -- the second witness seat
# ==============================================================================
@dataclass(frozen=True)
class LunaWitness:
    """Luna's attestation at the moment of reading.

    DOCTRINE: Luna witnesses; she does not choose.  When no moon age is
    supplied her seat is NOT-SEATED -- printed honestly empty rather
    than filled with an invented phase.  An empty seat with its reason
    is worth more than a full seat with a guess in it.
    """
    seated: bool
    moon_age_days: Optional[float]
    phase_angle_deg: Optional[float]
    illumination_fraction: Optional[float]
    phase_seat: Optional[str]     # Latin octant name, or None if unseated
    note: str


def luna_witness(moon_age_days=None) -> LunaWitness:
    """Seat Luna from moon age, or mark the seat NOT-SEATED.

    MECHANISM: phase angle runs 0 at new moon to 360 at the next new
    moon; illumination is (1 - cos(phase)) / 2, the lit fraction of the
    disc.  The octant seat is phase // 45, with the half-octant offset
    folded in so NOVA is centred on phase 0 (a moon 1 day old is still
    NOVA's seat, not yet CRESCENS) -- the same boundary-belongs-to-the-
    opener rule the courses use, shifted so the named seat straddles
    its exact phase.
    """
    if moon_age_days is None:
        return LunaWitness(
            seated=False, moon_age_days=None, phase_angle_deg=None,
            illumination_fraction=None, phase_seat=None,
            note="NOT-SEATED: no moon age supplied; the witness seat is "
                 "left honestly empty, never filled by invention.",
        )
    age = validate_moon_age(moon_age_days)
    phase = CIRCLE_DEG * age / SYNODIC_MONTH_DAYS
    illumination = (1.0 - math.cos(math.radians(phase))) / 2.0
    octant = int(((phase + 22.5) % CIRCLE_DEG) // 45.0)
    return LunaWitness(
        seated=True, moon_age_days=age, phase_angle_deg=phase,
        illumination_fraction=illumination,
        phase_seat=LUNA_PHASE_SEATS[octant],
        note="Luna attests the phase; Sol's shadow chooses the course.",
    )


# ==============================================================================
# VII. 369 -- the number seat, decomposed by computation
# ==============================================================================
def _prime_factorization(n: int) -> dict[int, int]:
    """Trial-division factorization.  MECHANISM: 369 is small; the honest
    schoolbook algorithm is the right instrument, and it generalizes to
    any seat number the Doctrine may weigh next."""
    factors: dict[int, int] = {}
    remaining, divisor = n, 2
    while divisor * divisor <= remaining:
        while remaining % divisor == 0:
            factors[divisor] = factors.get(divisor, 0) + 1
            remaining //= divisor
        divisor += 1
    if remaining > 1:
        factors[remaining] = factors.get(remaining, 0) + 1
    return factors


def decompose_369() -> dict:
    """369 taken apart on its own banks, every figure computed.

    DOCTRINE: the decomposition is the audit.  369 = 360 + 9 marries the
    circle of the dial to the nine of the root; 3+6+9 = 18 and 1+8 = 9
    closes the digital root; 369 = 9 x 41 with 41 prime; against the
    thirteen courses, 369 = 28 x 13 + 5, remainder 5 -- the number does
    not divide evenly by the courses, and that remainder is reported,
    not rounded away.  Where the number parts from the dial, the
    parting coordinate is the finding.
    """
    n = NUMBER_SEAT
    digits = [int(ch) for ch in str(n)]
    digit_sum = sum(digits)
    root = digit_sum
    while root >= 10:
        root = sum(int(ch) for ch in str(root))
    return {
        "number": n,
        "digits": digits,
        "circle_plus_nine": {"circle": 360, "remainder": n - 360},
        "digit_sum": digit_sum,
        "digital_root": root,
        "digit_product": math.prod(digits),
        "prime_factorization": {str(p): e
                                for p, e in _prime_factorization(n).items()},
        "nine_times": {"multiplier": 9, "cofactor": n // 9,
                       "exact": n % 9 == 0},
        "against_thirteen_courses": {
            "quotient": n // COURSE_COUNT,
            "remainder": n % COURSE_COUNT,
            "exact": n % COURSE_COUNT == 0,
        },
        "motto": MOTTO_SEATS["number_369"],
    }


# ==============================================================================
# VIII. XIII -- the threshold seat
# ==============================================================================
@dataclass(frozen=True)
class ThresholdState:
    """Where a shadow azimuth stands against the XIII gate.

    DOCTRINE: XIII opens at 12 x (360/13) = 332.307... degrees and runs
    to the circle's close at north.  The state reports both directions
    of travel -- degrees until the gate opens, and fraction through the
    threshold course once inside -- because a threshold is read from
    both sides.
    """
    in_threshold: bool
    threshold_opens_at_deg: float
    degrees_until_threshold: float   # 0.0 while inside XIII
    fraction_through_threshold: Optional[float]  # None outside XIII


def threshold_state(azimuth_deg) -> ThresholdState:
    """Threshold state for any shadow azimuth."""
    az = normalize_azimuth(azimuth_deg)
    opens = (THRESHOLD_COURSE - 1) * COURSE_WIDTH_DEG
    # MECHANISM: same float-seam repair as course_for_azimuth -- a
    # shadow computed to stand exactly on the gate must read as inside
    # it, so the comparison carries a 1e-12-degree tolerance and the
    # fraction is clamped at zero rather than printing a negative
    # sliver of threshold travelled.
    inside = az >= opens - 1e-12
    return ThresholdState(
        in_threshold=inside,
        threshold_opens_at_deg=opens,
        degrees_until_threshold=0.0 if inside else opens - az,
        fraction_through_threshold=(
            max(0.0, (az - opens) / COURSE_WIDTH_DEG) if inside else None
        ),
    )


# ==============================================================================
# IX. THE READING -- gnomon, shadow, course, witnesses, one record
# ==============================================================================
@dataclass(frozen=True)
class ShadowReading:
    """One complete reading of the dial, auditable from its own record.

    DOCTRINE: the record carries its inputs, Sol's whole seat, the
    shadow's azimuth and length, the chosen course, the distance to the
    nearest course boundary (so a near-seam reading is visibly near),
    the XIII state, and both witnesses.  Nothing is summarized away:
    a later audit re-derives the course from the azimuth alone and
    checks it against the course printed here.
    """
    archive_seat: str
    latitude_deg: float
    day_of_year: int
    solar_time_hours: float
    gnomon_height: float
    sol: SolarPosition
    shadow_azimuth_deg: float
    shadow_length: float            # same units as gnomon_height
    course: Course
    degrees_into_course: float
    degrees_to_nearest_boundary: float
    threshold: ThresholdState
    luna: LunaWitness
    motto: str


def reading(latitude_deg=DEFAULT_LATITUDE_DEG, day_of_year=80,
            solar_time_hours=12.0, moon_age_days=None,
            gnomon_height=1.0) -> ShadowReading:
    """Take a reading: the gnomon shadow chooses the course.

    MECHANISM: shadow azimuth is the sun's azimuth + 180 degrees (the
    shadow falls directly away from the sun); shadow length is
    height / tan(altitude).  FAIL-CLOSED: if altitude <= 0 the sun is
    down and ShadowUnavailableError is raised with the altitude named
    -- no course is chosen by a shadow that does not exist.  Gnomon
    height must be positive; a zero or negative gnomon casts a
    zero or imaginary shadow, refused at the gate.
    """
    height = _require_finite_number(gnomon_height, "gnomon_height")
    if height <= 0:
        raise ValueError(
            f"gnomon_height={height!r} must be positive. "
            f"Lift: pass the gnomon's height in any unit; the shadow "
            f"length returns in the same unit."
        )
    sol = solar_position(latitude_deg, day_of_year, solar_time_hours)
    if sol.altitude_deg <= 0.0:
        raise ShadowUnavailableError(
            f"No shadow to choose: solar altitude is "
            f"{sol.altitude_deg:.3f} degrees at latitude "
            f"{sol.latitude_deg}, day {sol.day_of_year}, solar time "
            f"{sol.solar_time_hours}. Reasoning: altitude <= 0 puts the "
            f"sun at or below the horizon, and a vertical gnomon casts "
            f"no shadow on the dial. Lift: choose a day and solar time "
            f"with the sun above the horizon."
        )
    shadow_az = (sol.azimuth_deg + 180.0) % CIRCLE_DEG
    shadow_len = height / math.tan(math.radians(sol.altitude_deg))
    course = course_for_azimuth(shadow_az)
    into = shadow_az - course.start_azimuth_deg
    return ShadowReading(
        archive_seat=ARCHIVE_SEAT,
        latitude_deg=sol.latitude_deg,
        day_of_year=sol.day_of_year,
        solar_time_hours=sol.solar_time_hours,
        gnomon_height=height,
        sol=sol,
        shadow_azimuth_deg=shadow_az,
        shadow_length=shadow_len,
        course=course,
        degrees_into_course=into,
        degrees_to_nearest_boundary=min(into, COURSE_WIDTH_DEG - into),
        threshold=threshold_state(shadow_az),
        luna=luna_witness(moon_age_days),
        motto=MOTTO_SEATS["gnomon"],
    )


# ==============================================================================
# X. THE JSON MANIFEST -- the instrument describing itself
# ==============================================================================
def manifest() -> dict:
    """The instrument's self-description, JSON-serializable entire.

    DOCTRINE: the manifest is the plate that travels with the instrument:
    authorship and invocation byte-exact, archive seat, the thirteen
    courses with their azimuth spans, motto seats with the threshold
    marked, the 369 decomposition, witness offices, and the
    four-element content test.  A reader who trusts nothing in this
    file can still check the manifest's arithmetic against the sky.
    """
    return {
        "instrument": "Mosaic Course Dial",
        "archive_seat": ARCHIVE_SEAT,
        "authorship": "Johnathan 'Qasparr' Monroe",
        "invocation": [
            "All Rights Reserved without Prejudice.",
            "Under the Authority of the Living Man, standing in his "
            "Reservation.",
        ],
        "classification": "Enterprise - Educational - Research & Development",
        "method": "Method of Science, Aim of Religion",
        "course_count": COURSE_COUNT,
        "course_width_deg": COURSE_WIDTH_DEG,
        "default_latitude_deg": DEFAULT_LATITUDE_DEG,
        "courses": [asdict(c) for c in courses()],
        "threshold_course": {
            "roman": ROMAN[THRESHOLD_COURSE],
            "opens_at_deg": (THRESHOLD_COURSE - 1) * COURSE_WIDTH_DEG,
            "motto": MOTTO_SEATS["threshold_xiii"],
        },
        "motto_seats": dict(MOTTO_SEATS),
        "witnesses": {
            "sol": "casts the shadow; position recorded entire on "
                   "every reading",
            "luna": "attests the phase from moon age; NOT-SEATED when "
                    "no age is supplied, never invented",
            "chooser": "the gnomon shadow, by azimuth",
        },
        "number_369": decompose_369(),
        "content_test": {
            "inputs": "latitude_deg (default 42.29), day_of_year 1..366, "
                      "solar_time_hours [0,24), optional moon_age_days, "
                      "optional gnomon_height > 0",
            "processes": "Cooper declination -> hour angle -> sun "
                         "altitude/azimuth -> shadow azimuth -> course "
                         "by 360/13 -> XIII state -> witness seats",
            "outputs": "ShadowReading record; JSON manifest",
            "tolerances": "geometry exact to 1e-9 deg; declination "
                          "approx. +/-0.5 deg (Cooper), boundary "
                          "distance reported on every reading",
        },
        "fail_closed": "night, NaN, infinity, out-of-seat inputs, and "
                       "non-positive gnomon height raise with reasoning "
                       "and lift condition; no reading is invented",
    }


def write_manifest(path) -> Path:
    """Write manifest() as JSON to path; return the Path written.

    MECHANISM: indent 2, keys in authored order (not sorted -- the order
    is part of the plate's reading), trailing newline so the file is a
    well-mannered text citizen in any diff.
    """
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(manifest(), indent=2) + "\n",
                      encoding="utf-8")
    return target


def reading_as_dict(r: ShadowReading) -> dict:
    """A ShadowReading as a plain JSON-ready dict (dataclasses unfolded)."""
    return asdict(r)


# ==============================================================================
# XI. COMMAND LINE -- the instrument at the operator's hand
# ==============================================================================
def main(argv=None) -> int:
    """CLI: print a reading as JSON, and/or write the manifest.

    MECHANISM: exit code 0 on a seated reading, 2 on a fail-closed
    refusal (night or invalid input) with the refusal's reasoning on
    stderr -- a script wrapping this instrument can tell "no shadow"
    from "shadow chose Course VII" without parsing prose.
    """
    parser = argparse.ArgumentParser(
        description="Mosaic Course Dial: the gnomon shadow chooses "
                    "among thirteen courses (Archive 013).")
    parser.add_argument("--latitude", type=float,
                        default=DEFAULT_LATITUDE_DEG,
                        help="latitude degrees north (default 42.29, "
                             "Kalamazoo seat)")
    parser.add_argument("--day", type=int, default=80,
                        help="day of year 1..366 (default 80, near the "
                             "March equinox)")
    parser.add_argument("--solar-time", type=float, default=12.0,
                        help="solar time in hours [0,24) (default 12.0, "
                             "solar noon)")
    parser.add_argument("--moon-age", type=float, default=None,
                        help="moon age in days; omit and Luna's seat "
                             "stands NOT-SEATED")
    parser.add_argument("--gnomon-height", type=float, default=1.0,
                        help="gnomon height, any unit (default 1.0)")
    parser.add_argument("--manifest", metavar="PATH", default=None,
                        help="also write the JSON manifest to PATH")
    args = parser.parse_args(argv)

    if args.manifest:
        written = write_manifest(args.manifest)
        print(f"manifest written: {written}", file=sys.stderr)
    try:
        result = reading(latitude_deg=args.latitude, day_of_year=args.day,
                         solar_time_hours=args.solar_time,
                         moon_age_days=args.moon_age,
                         gnomon_height=args.gnomon_height)
    except (ShadowUnavailableError, ValueError, TypeError) as exc:
        print(f"FAIL-CLOSED: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(reading_as_dict(result), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

# ==============================================================================
# Colophon.  Generation note: built at the desk as Slice B of the Mosaic
# Course Dial Deep Dive, Archive seat 013.  Authorship attributed
# exclusively to Johnathan 'Qasparr' Monroe.
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# Method of Science. Aim of Religion.
# 93 -- Live, Love, and let Love, Live.
# ==============================================================================
