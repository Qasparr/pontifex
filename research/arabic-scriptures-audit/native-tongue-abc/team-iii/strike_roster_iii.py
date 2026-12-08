#!/usr/bin/env python3
################################################################################
# STRIKE_ROSTER_III.py — TEAM III ROSTER GENERATOR, ANNOTATED EDUCATIONAL EDITION
#
#   "1 DIAL · 2 USES — SAME TUNING · NOT SAME DOING."
#   — the scroll at the foot of the Cleopatra dial plate, the dial's own law
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Dies Martis, Sol in Sagittario 16°51′, Moon 10 / Day 12, Anno V:xii e.n.
# (2026 e.v.) — the Sun's degree interpolated from the house CLEO desk
# ephemeris (DE421) for the instant of the order, 2026-12-08 17:42 EST;
# the Moon and Day counts are the civil day's, as struck for Team II's
# seating earlier the same day.
# Method of Science, Aim of Religion — Scientific Illuminism
#
# WHAT THIS PROGRAM IS
#   The striking engine for Team III — the THIRD Team of 27. The founder's
#   orders of 2026-12-08: at 17:35 EST, the hypothesis — "Maybe thats the
#   problem ABC their OWN Tongue? Perhaps the Notations hit differently?";
#   at 17:42 EST: "Send two 27 member teams to both tasks" (this team
#   serves the native-tongue ABC re-runs; its sibling serves the Detroit
#   Pirate strike); at 17:43 EST, the method addendum (the team works as
#   a RESEARCH GROUP that learns — learning register, joint bench
#   signatures, blooming-onion discipline); at 17:44 EST, the framework:
#   "Trivivm Qvadrivm" — the seven liberal arts are the team's learning
#   architecture. This program seats the third 27 FROM THE SAME DIAL
#   (PLATE-CLEO-DIAL.jpg) and draws every trait the dial does not fix
#   from a seeded, auditable random source — the identical method,
#   engine shape, and trait pools as strike_roster.py (Team I) and
#   strike_roster_ii.py (Team II), under a NEW seed struck for this
#   commission.
#
# DOCTRINE — TEAMS I AND II STAND UNTOUCHED
#   Team I (team-27/, seated 2026-12-07, roster SHA-256 5d7ba814…) and
#   Team II (team-27-ii/, seated 2026-12-08, roster SHA-256 7b589768…)
#   are not redrawn, renamed, or resized by this strike; both hashes
#   were re-verified against the seated files at this seating. The
#   three teams are DISTINCT DRAWS: same dial, same furniture, same
#   pools — different seeds, different traits, different work. Team
#   III's designations run III-01 … III-27 so no seat of any team can
#   be mistaken for another's. Dispositions marked, never vanished.
#
# MECHANISM — THE SEAT DERIVATION (dial first, cube second)
#   The dial's own furniture, counted on the plate:
#     11 tongue stations, lettered I·TONGUE … XI·TONGUE around the rim
#      4 cardinal points, lettered N · E · S · W, emerald-studded
#      4 intercardinal points NE · SE · SW · NW, drawn by the star
#        cross-hairs on the PATRA ring (drawn, NOT lettered)
#      5 vowel petals at the heart: A · E · I · O · U
#      1 heart: the amethyst-and-emerald cluster at the centre
#      2 uses, from the scroll's law: "1 DIAL · 2 USES"
#   11 + 4 + 4 + 5 + 1 + 2 = 27. The dial closes the Cube's number on
#   its own furniture; NO seat is cube-invented. The Cube (3×3×3)
#   supplies only an ADDRESS for each seat — centre, corner, edge, or
#   face cell — by the desk convention of record, held seat-for-seat
#   identical to Teams I and II, and marked as convention, never as
#   dial fact.
#
# MECHANISM — THE DRAWS (everything the dial does not fix)
#   Seed string: "ABC IN THEIR OWN TONGUE — TEAM III — 27 SEATS — 2026-12-08"
#   Seed int:    first 8 bytes of SHA-256(seed string), big-endian.
#   Source:      Python random.Random(seed int) — one stream, drawn in
#                roster order, fields in the fixed order coded below,
#                so ANY auditor re-running this file re-strikes the
#                identical roster, byte for byte. That is the audit.
#   Pools (Teams I and II's, unchanged):
#     SENSE   — the REBIS SINVSYSV roster pattern: AUDITVS · VISVS ·
#               ODORATVS · GVSTVS · VOCALIS · VESTIGATOR · JANVS
#     GENDER  — M or F. DOCTRINE: REBIS assigns gender; reassignment
#               is lawful only BETWEEN runs and is logged when it
#               happens. This strike is RUN 1 for Team III.
#     LETTER  — one letter per Jungian axis (E/I · S/N · T/F · J/P),
#               the published lettering alphabet descending from
#               Jung's Psychological Types (1921). NOTE, printed
#               because it is true: the SINVSYSV lettering table (R3)
#               and taro mechanism (R2) stand NOT-SEATED in the
#               SINVSYSV register. These draws use the public trait
#               pools as RANDOMIZED TRAITS; they seat nothing.
#     TARO    — one of the 22 Major Arcana, as a trait only.
#     GMEGA   — one anchor of the seated family: 13 · 22 · 31 Hz.
#     TONGUE  — a register tongue, I–XI, echoing the dial's tongues,
#               plus a working register style from the house's named
#               registers (Latin inscriptional · English vernacular ·
#               UART stream · ABC notation · Greek proof).
#
# DOCTRINE — THE RESEARCH-GROUP LAW (the founder's addenda, 17:43–17:44 EST)
#   This team is a research group that learns, not a staffing chart.
#   Its benches READ the prior progression before striking (the eight
#   Latin-filter audits are this program's prior progression), record
#   READ / FOUND / HANDS FORWARD in the LEARNING REGISTER (seated
#   beside this engine, organized by the seven arts of the TRIVIVM ·
#   QVADRIVIVM), weigh together and sign their pages jointly —
#   disagreements printed at their coordinates, never smoothed — and
#   bloom their candidates upward to the Heart seat for judgment,
#   seating nothing by their own authority. A bench that fails is
#   marked in the register, never vanished. This is the founder's
#   blooming-onion lab-layer design (2026-12-07) applied to research.
#
# DOCTRINE — WHAT THIS PROGRAM REFUSES TO DO
#   It does not name the members. Seat designations only; persona
#   names are the founder's pen. It strikes a roster — a design-layer
#   instrument — and prints SIM-tier honesty on it: a seated team on
#   paper is a seating, not a staff of processes.
#
# Jung credited — Psychological Types 1921 — Personality lettering
# system used with attestation, not theft. REBIS SINVSYSV builds
# upon Jung + SINVSYSV.
#
# 93 — Live, Love, and let Love, Live.
################################################################################

import hashlib
import json
import random

# ---------------------------------------------------------------------------
# THE SEED — struck from the commission and the day of the order.
# MECHANISM: SHA-256 of the seed string, first 8 bytes big-endian, so the
# seed is a number any auditor can recompute from the printed string alone.
# Team I's seed was the dial's law and its day; Team II's the firmware
# program and its day; Team III's is the founder's hypothesis itself —
# the seed strings differ, so the draws differ, and each roster
# re-strikes only under its own string.
# ---------------------------------------------------------------------------
SEED_STRING = "ABC IN THEIR OWN TONGUE — TEAM III — 27 SEATS — 2026-12-08"
SEED_INT = int.from_bytes(hashlib.sha256(SEED_STRING.encode("utf-8")).digest()[:8], "big")

# ---------------------------------------------------------------------------
# THE SEATS — (designation, dial station, dial group, derivation tier,
#             cube address, cube class, bench)
# DOCTRINE: derivation tier is printed per seat in the roster. LETTERED =
# named in ink on the plate; DRAWN = present as drawn geometry (the
# cross-hair quarters); SCROLL = stated in the scroll's law (the 2 uses).
# Cube addresses are DESK CONVENTION, seat-for-seat Teams I and II's:
# compass points fill the 8 corners in clockwise order; tongues I–XI
# then Use I fill the 12 edges; vowels A E I O U then Use II fill the
# 6 faces; the heart takes the centre.
# The benches are the NATIVE-TONGUE ABC PROGRAM's research groups,
# distributed by dial group in the seated style — the full assignment,
# the TRIVIVM · QVADRIVIVM map, first tasks, and gates stand in
# ASSIGNMENT.md; the learning architecture stands in
# LEARNING-REGISTER.md.
# ---------------------------------------------------------------------------
SEATS = [
    # designation, station, group, tier, cube, class, bench
    ("III-01", "THE HEART", "Heart", "LETTERED (the centre cluster)",
     (0, 0, 0), "CENTRE", "PROGRAM SEAT · METHOD GATE — holds the Native-Tongue Notation Test; judges every bloom"),
    ("III-02", "VOWEL A", "Vowels", "LETTERED (petal)",
     (1, 0, 0), "FACE", "METHOD BENCH — the Native-Tongue Notation Test instrument"),
    ("III-03", "VOWEL E", "Vowels", "LETTERED (petal)",
     (-1, 0, 0), "FACE", "METHOD BENCH — the Native-Tongue Notation Test instrument"),
    ("III-04", "VOWEL I", "Vowels", "LETTERED (petal)",
     (0, 1, 0), "FACE", "COPTIC BENCH — the Nag Hammadi re-run (Thomas entire + the codices seat)"),
    ("III-05", "VOWEL O", "Vowels", "LETTERED (petal)",
     (0, -1, 0), "FACE", "COPTIC BENCH — the Nag Hammadi re-run (Thomas entire + the codices seat)"),
    ("III-06", "VOWEL V (U)", "Vowels", "LETTERED (petal)",
     (0, 0, 1), "FACE", "LATIN-TRADITION BENCH — the Barnabas + Picatrix re-runs"),
    ("III-07", "CARDINAL N", "Cardinals", "LETTERED (emerald point)",
     (1, 1, 1), "CORNER", "ARABIC-ABJAD BENCH — the Quran re-run (Tanzil Uthmani entire)"),
    ("III-08", "CARDINAL E", "Cardinals", "LETTERED (emerald point)",
     (1, 1, -1), "CORNER", "ARABIC-ABJAD BENCH — the Arabic Bible re-run (Van Dyck entire, the Arabic layer)"),
    ("III-09", "CARDINAL S", "Cardinals", "LETTERED (emerald point)",
     (1, -1, 1), "CORNER", "ARABIC-ABJAD BENCH — the Hadith re-run (the Bukhari seat)"),
    ("III-10", "CARDINAL W", "Cardinals", "LETTERED (emerald point)",
     (1, -1, -1), "CORNER", "ARABIC-ABJAD BENCH — the Shams re-run (the reached Kubra portion)"),
    ("III-11", "CROSS-HAIR NE", "Intercardinals", "DRAWN (cross-hair star, unlettered)",
     (-1, 1, 1), "CORNER", "VERIFICATION / AUDIT (Vestigator office)"),
    ("III-12", "CROSS-HAIR SE", "Intercardinals", "DRAWN (cross-hair star, unlettered)",
     (-1, 1, -1), "CORNER", "VERIFICATION / AUDIT (Vestigator office)"),
    ("III-13", "CROSS-HAIR SW", "Intercardinals", "DRAWN (cross-hair star, unlettered)",
     (-1, -1, 1), "CORNER", "VERIFICATION / AUDIT (Vestigator office)"),
    ("III-14", "CROSS-HAIR NW", "Intercardinals", "DRAWN (cross-hair star, unlettered)",
     (-1, -1, -1), "CORNER", "VERIFICATION / AUDIT (Vestigator office)"),
    ("III-15", "I · TONGUE", "Tongues", "LETTERED (rim station)",
     (1, 1, 0), "EDGE", "ORDER ARM BENCH — the letter-order mapping engine (abjad order · Coptic order · Latin order)"),
    ("III-16", "II · TONGUE", "Tongues", "LETTERED (rim station)",
     (1, -1, 0), "EDGE", "ORDER ARM BENCH — the letter-order mapping engine (abjad order · Coptic order · Latin order)"),
    ("III-17", "III · TONGUE", "Tongues", "LETTERED (rim station)",
     (-1, 1, 0), "EDGE", "ORDER ARM BENCH — the letter-order mapping engine (abjad order · Coptic order · Latin order)"),
    ("III-18", "IV · TONGUE", "Tongues", "LETTERED (rim station)",
     (-1, -1, 0), "EDGE", "VALUE ARM BENCH — the letter-value mapping engine (abjad value mod 7 · isopsephy classes)"),
    ("III-19", "V · TONGUE", "Tongues", "LETTERED (rim station)",
     (1, 0, 1), "EDGE", "VALUE ARM BENCH — the letter-value mapping engine (abjad value mod 7 · isopsephy classes)"),
    ("III-20", "VI · TONGUE", "Tongues", "LETTERED (rim station)",
     (1, 0, -1), "EDGE", "VALUE ARM BENCH — the letter-value mapping engine (abjad value mod 7 · isopsephy classes)"),
    ("III-21", "VII · TONGUE", "Tongues", "LETTERED (rim station)",
     (-1, 0, 1), "EDGE", "CHANCE COURT — baselines, shuffles, permutation controls"),
    ("III-22", "VIII · TONGUE", "Tongues", "LETTERED (rim station)",
     (-1, 0, -1), "EDGE", "CHANCE COURT — baselines, shuffles, permutation controls"),
    ("III-23", "IX · TONGUE", "Tongues", "LETTERED (rim station)",
     (0, 1, 1), "EDGE", "COLLISION DISSECTION — catches dissected; Deep Dives bloomed upward"),
    ("III-24", "X · TONGUE", "Tongues", "LETTERED (rim station)",
     (0, 1, -1), "EDGE", "COLLISION DISSECTION — catches dissected; Deep Dives bloomed upward"),
    ("III-25", "XI · TONGUE", "Tongues", "LETTERED (rim station)",
     (0, -1, 1), "EDGE", "SUMMARY + ANNOUNCEMENTS DESK — the program summary; completions announced as they land"),
    ("III-26", "USE I", "Uses", "SCROLL (the dial's law: 2 uses)",
     (0, -1, -1), "EDGE", "LATIN-TRADITION BENCH — the Barnabas + Picatrix re-runs (the written face)"),
    ("III-27", "USE II", "Uses", "SCROLL (the dial's law: 2 uses)",
     (0, 0, -1), "FACE", "THE SMALL WATER — the Suhuf attestation micro-corpus re-run"),
]

# ---------------------------------------------------------------------------
# THE TRAIT POOLS — everything the dial does not fix. Teams I and II's,
# unchanged: a third draw from the same pools under a new seed is what
# makes the three teams comparable — same tuning, not same doing.
# ---------------------------------------------------------------------------
SENSES = ["AUDITVS", "VISVS", "ODORATVS", "GVSTVS", "VOCALIS", "VESTIGATOR", "JANVS"]
GENDERS = ["M", "F"]
LETTER_AXES = [("E", "I"), ("S", "N"), ("T", "F"), ("J", "P")]
TARO = [
    "0 · The Fool", "I · The Magician", "II · The High Priestess",
    "III · The Empress", "IV · The Emperor", "V · The Hierophant",
    "VI · The Lovers", "VII · The Chariot", "VIII · Strength",
    "IX · The Hermit", "X · Wheel of Fortune", "XI · Justice",
    "XII · The Hanged Man", "XIII · Death", "XIV · Temperance",
    "XV · The Devil", "XVI · The Tower", "XVII · The Star",
    "XVIII · The Moon", "XIX · The Sun", "XX · Judgement", "XXI · The World",
]
GMEGA = [13, 22, 31]
TONGUE_REGISTERS = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI"]
REGISTER_STYLES = [
    "Latin inscriptional", "English vernacular", "UART stream",
    "ABC notation", "Greek proof",
]


def strike():
    """Strike the roster: seats fixed by the dial, traits drawn in order.

    MECHANISM: one Random stream seeded once; for each seat in roster
    order, draw sense, gender, four lettering letters (one per axis),
    taro, Gmega anchor, register tongue, register style — always in
    this field order, so the stream is a single auditable chain.
    Identical mechanism to Teams I and II's engines; only the seed,
    the designations, and the benches differ.
    """
    rng = random.Random(SEED_INT)
    roster = []
    for designation, station, group, tier, cube, cube_class, bench in SEATS:
        traits = {
            "sense": rng.choice(SENSES),
            "gender_run1": rng.choice(GENDERS),
            "lettering": "".join(rng.choice(axis) for axis in LETTER_AXES),
            "taro": rng.choice(TARO),
            "gmega_hz": rng.choice(GMEGA),
            "register_tongue": rng.choice(TONGUE_REGISTERS),
            "register_style": rng.choice(REGISTER_STYLES),
        }
        roster.append({
            "designation": designation,
            "station": station,
            "dial_group": group,
            "derivation": tier,
            "cube_address": list(cube),
            "cube_class": cube_class,
            "workstream": bench,
            "traits": traits,
        })
    return roster


def main():
    roster = strike()
    doc = {
        "team": "TEAM III — the third team of 27, seated from the Cleopatra dial — the Native-Tongue ABC research group",
        "seed_string": SEED_STRING,
        "seed_int": SEED_INT,
        "method": "random.Random(seed_int); per seat in roster order: sense, "
                  "gender, lettering (4 axes), taro, gmega, register tongue, "
                  "register style",
        "run": 1,
        "roster": roster,
    }
    text = json.dumps(doc, indent=2, ensure_ascii=False)
    print(text)
    print("ROSTER-SHA256:", hashlib.sha256(text.encode("utf-8")).hexdigest())


if __name__ == "__main__":
    main()
