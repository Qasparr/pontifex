# -*- coding: utf-8 -*-
"""
Core package of the Mosaic Course Dial (Archive 013), Slice B instrument.

    Authorship attributed exclusively to Johnathan 'Qasparr' Monroe.
    All Rights Reserved without Prejudice.
    Under the Authority of the Living Man, standing in his Reservation.
    Method of Science, Aim of Religion.

MECHANISM: the public seats are re-exported lazily (PEP 562 module
__getattr__) so ``from core import reading, manifest`` works without
eagerly importing the submodule -- eager import would make
``python3 -m core.mosaic_course_dial`` warn that the module was already
in sys.modules before execution.  DOCTRINE: the export list below is the
public plate; anything not named here is interior mechanism, revisable
by the desk under the Living Man's red pen.
"""

__all__ = [
    "ARCHIVE_SEAT", "COURSE_COUNT", "COURSE_WIDTH_DEG",
    "DEFAULT_LATITUDE_DEG", "MOTTO_SEATS", "ShadowUnavailableError",
    "course_for_azimuth", "courses", "decompose_369", "luna_witness",
    "manifest", "reading", "solar_position", "threshold_state",
    "write_manifest",
]


def __getattr__(name):
    # MECHANISM: resolve a public seat from the instrument module on
    # first touch; unknown names raise AttributeError as usual, so the
    # package never invents a seat it does not hold.
    if name in __all__:
        from . import mosaic_course_dial as _instrument
        return getattr(_instrument, name)
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")


def __dir__():
    return sorted(__all__)

# 93 -- Live, Love, and let Love, Live.
