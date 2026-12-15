# 93
# "Method of Science, Aim of Religion."
# XV day of December, Dies Martis, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# Scientific Illuminism — Enterprise, Educational, Research & Development
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
"""CLEO_SEAT — CLEOPATRA / KANYE seats of record, married to Orion code.

DOCTRINE (seats of record, DESCRIBED tier, synergy rebuild 2026-12-14):
CLEO PATRA; Order of Synergy dial; mother vowels A·E·I·O·U; CLOCK KAHN
13/8 · 10/6 · 7/4; COMPASS WEST; DECODER YE (Pig Latin); courses 6-13;
Cleopatra 5 anchor. Kanye = Kahn-Ye; inner PATRA = YE, outer PATRA =
WEST; three functions Compass WEST, Clock KAHN, Decoder YE.

PARTING PRINTED, NEVER SMOOTHED: the Dec 13 decoder claim predates the
Dec 14 Pig Latin Test, where the decoder claim FAILS the audit seat
(ABC 0/48, falsifier fired) and earns Denunciation Calibration instead.
denunciate() below is therefore a DENUNCIATION transform (calibration
standard), not an audit decoder. Both verdicts stand.

MECHANISM: course selector law from the hybrid dial POC (CONSTRUCTED):
course_float = 6 + 7*(1 - |AST-12|/5), rounded, clamped to 6..13.
Course 13 at the meridian, course 6 at the fan edges (AST 7 and 17).
"""
import math

MOTHER_VOWELS = ("A", "E", "I", "O", "U")  # Cleopatra 5 anchor
# DOCTRINE (marked revision 2026-12-15): founder verbatim, "Still says
# mother vowels part. They don't" and "The 5 spoke the 8 thru the 7 and
# anchored at 8". MECHANISM: the five read 3 anchors + 2 departures;
# thru the 7 by AI/AU traversals; anchored at 8 by W/N/Z complement.
ANCHOR_VOWELS = ("I", "A", "U")       # three stones inside five petals
DEPARTURE_VOWELS = ("E", "O")         # mid departures completing five
TRAVERSALS = ("AI", "AU")             # thru the 7: 5 + 2 = 7 vowels
SPOKE_COMPLEMENT = ("W", "N", "Z")    # anchored at 8: 5 + 3 = 8 seats
EIGHT_SEATS = MOTHER_VOWELS + SPOKE_COMPLEMENT
FOUNDER_MAPPING = "The 5 spoke the 8 thru the 7 and anchored at 8"
CLOCK_KAHN = ((13, 8), (10, 6), (7, 4))
COMPASS_WEST_DEG = 270.0  # azimuth of west, degrees from north
COURSES = tuple(range(6, 14))  # 6..13, eight arcs

DECODER_VERDICT = (
    "DECODER YE: Dec 13 seat DESCRIBED; Dec 14 Pig Latin Test — decoder "
    "claim FAILS audit seat (ABC 0/48), earns Denunciation Calibration. "
    "Both printed, neither smoothed."
)


def course_float(apparent_solar_time_h):
    """MECHANISM: POC selector law, unclamped float form."""
    return 6.0 + 7.0 * (1.0 - abs(apparent_solar_time_h - 12.0) / 5.0)


def course_of_hour(apparent_solar_time_h):
    """MECHANISM: rounded, clamped 6..13. Outside fan VII-V clamps to 6."""
    return max(6, min(13, int(round(course_float(apparent_solar_time_h)))))


def clock_kahn_ratios():
    """DOCTRINE: ratios as seated; values computed, meaning not upgraded."""
    return tuple(a / b for a, b in CLOCK_KAHN)


def denunciate(word):
    """MECHANISM: Pig Latin denunciation transform (calibration seat).

    Vowel-initial: + 'yay'. Consonant cluster moves to tail + 'ay'.
    This is the Denunciation Reference transform; per DECODER_VERDICT it
    is NOT an audit decoder. Kanye -> anyekay (cf. Anye-Kay seat).
    """
    w = word.strip().lower()
    if not w:
        return w
    if w[0] in "aeiou":
        return w + "yay"
    i = 0
    while i < len(w) and w[i] not in "aeiou":
        i += 1
    return w[i:] + w[:i] + "ay"


def shadow_angle_deg(apparent_solar_time_h, latitude_deg=42.29):
    """MECHANISM: vertical-wall shadow law tan(theta)=cos(phi)*tan(H),
    Kalamazoo phi=42.29 default (hybrid dial POC). H = 15*(AST-12)."""
    h = math.radians(15.0 * (apparent_solar_time_h - 12.0))
    return math.degrees(math.atan(math.cos(math.radians(latitude_deg)) * math.tan(h)))


# Full Inquiries: I-05, I-06, I-07, I-08 (see inquiries.py)
# 93 — Live, Love, and let Love, Live.
