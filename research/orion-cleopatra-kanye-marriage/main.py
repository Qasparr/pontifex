# 93
# "Method of Science, Aim of Religion."
# XV day of December, Dies Martis, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# Scientific Illuminism — Enterprise, Educational, Research & Development
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
"""MAIN — CLI for the Orion x CLEO/KANYE code marriage.

DOCTRINE: CHAIN MEASURE -> SIGN -> VERIFY. Code BUILT; sky observation
UNBUILT until a real night is logged. --audit logs a measure under a
supplied date with a LOW-PRECISION face labeled as such, never DE421.
MECHANISM: argparse; --demo prints every plate; --audit signs+verifies.
"""
import argparse
import json
from datetime import datetime, timezone

import belt_variance
import cleo_seat
import hub_plate
import inquiries
import sky_clock
import triangle_test
import wells


def demo():
    out = {}
    out["hub_spokes"] = dict(hub_plate.SPOKES)
    out["compass_west"] = hub_plate.compass_west_spoke()
    out["procyon_correction_deg"] = round(hub_plate.procyon_correction_deg(), 4)
    out["course_display"] = [hub_plate.course_display_spoke(c) for c in cleo_seat.COURSES]
    out["triangle_sides_deg"] = {f"{a}-{b}": round(v, 4)
                                 for (a, b), v in triangle_test.triangle_sides().items()}
    cr = triangle_test.center_report()
    out["m42_center"] = {"to_vertex_deg": {k: round(v, 4) for k, v in cr["m42_to_vertex_deg"].items()},
                         "centroid_offset_deg": round(cr["centroid_offset_deg"], 4)}
    out["belt_plate_ly"] = belt_variance.plate()
    out["belt_variance"] = {k: {kk: (round(vv, 4) if isinstance(vv, float) else vv)
                                for kk, vv in v.items()}
                            for k, v in belt_variance.variance_report().items()}
    out["clock_kahn"] = {"ratios_seated": cleo_seat.CLOCK_KAHN,
                         "values": [round(r, 6) for r in cleo_seat.clock_kahn_ratios()]}
    out["mother_vowels"] = cleo_seat.MOTHER_VOWELS
    out["mother_spoke_mapping"] = hub_plate.mother_spoke_mapping()
    out["course_by_ast"] = {str(h): cleo_seat.course_of_hour(h) for h in range(7, 18)}
    out["shadow_angle_deg_kalamazoo"] = {str(h): round(cleo_seat.shadow_angle_deg(h), 2)
                                         for h in range(7, 18)}
    out["denunciation"] = {"kanye": cleo_seat.denunciate("kanye"),
                           "cleopatra": cleo_seat.denunciate("cleopatra"),
                           "verdict": cleo_seat.DECODER_VERDICT}
    out["wells"] = list(wells.WELLS)
    out["inquiries_tier"] = inquiries.TIER
    out["inquiries_original"] = inquiries.ORIGINAL_TEXT
    log = sky_clock.SkyClockLog()
    dt = datetime(2026, 12, 15, 12, 0, tzinfo=timezone.utc)
    e = log.measure("demo measure — no sky claimed", dt.isoformat(),
                    sky_clock.low_precision_face(dt))
    out["sky_clock_demo"] = {"signature": e.signature, "verify": e.verify(),
                             "chain": log.verify_chain(),
                             "face_provenance": e.face.provenance,
                             "sol_longitude_deg": e.face.sol_longitude_deg}
    out["built_vs_unbuilt"] = ("Code BUILT. Sky observation UNBUILT until a real "
                               "night is logged and verified. Belt single distance UNBUILT.")
    return out


def main():
    p = argparse.ArgumentParser(
        description="Orion Estate Arsenal x CLEOPATRA/KANYE marriage — MEASURE -> SIGN -> VERIFY")
    p.add_argument("--demo", action="store_true", help="print all plates as JSON")
    p.add_argument("--audit", metavar="TEXT", help="log a measure, hash-sign, verify")
    p.add_argument("--date", metavar="YYYY-MM-DD", help="date anchor for --audit")
    args = p.parse_args()
    if args.demo:
        print(json.dumps(demo(), indent=2))
    elif args.audit:
        date = args.date or datetime.now(timezone.utc).date().isoformat()
        dt = datetime.fromisoformat(date).replace(hour=12, tzinfo=timezone.utc)
        log = sky_clock.SkyClockLog()
        e = log.measure(args.audit, dt.isoformat(), sky_clock.low_precision_face(dt))
        print(json.dumps({"measure": e.measure, "timestamp_iso": e.timestamp_iso,
                          "sol_longitude_deg": e.face.sol_longitude_deg,
                          "face_provenance": e.face.provenance,
                          "signature": e.signature, "verify": e.verify(),
                          "chain": log.verify_chain(),
                          "note": "UNBUILT sky: a logged measure, not a verified night, "
                                  "until the founder seats the observation."}, indent=2))
    else:
        p.print_help()


if __name__ == "__main__":
    main()

# Full Inquiries: I-01..I-14 (see inquiries.py, CONSTRUCTED tier)
# 93 — Live, Love, and let Love, Live.
