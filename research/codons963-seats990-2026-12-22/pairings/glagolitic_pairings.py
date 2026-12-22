#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93

    "Do what thou wilt shall be the whole of the Law."
    "Love is the law, love under will."

================================================================================
GLAGOLITIC PAIRINGS -- THE PAIRINGS ENGINE (Slice A)
A Scientific Illuminist treatment of the Founder plate
"GLAGOLITIC PAIRINGS": Lex Stellarrvm Familia v3, Twelve Tongves,
66 Branches, 11 seats -- C(12,2) = 66, and Glagolitic meets every
other tongue exactly once.
================================================================================

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
XXII day of December, Dies Martis, Sol in Capricorn,
Anno V:xii e.n. (2026 e.v.)  --  civil date 2026-12-22

Classification: Enterprise - Educational - Research & Development
Method of Science, Aim of Religion

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR,
All Rights Reserved, Without Prejudice. Right of claim hereby reserved
and coined under the authority of the Living Man.

--------------------------------------------------------------------------------
THE FULL INQUIRY (Who / What / Where / When / Why / How)
--------------------------------------------------------------------------------
WHO:   Founder Johnathan 'Qasparr' Monroe delivered the plate
       FOUNDER-PLATE-GLAGOLITIC-PAIRINGS.png (2026-12-22). This module
       is Slice A, the pairings engine, built at the desk under his
       Flagpole. It seats what the plate seats, flags what the plate
       leaves uncertain, and invents nothing to fill a gap.
WHAT:  (1) The Glagolitic Trinity Seat: three stations --
       311 SAY, 611 SEE, 911 FEEL -- each a hundreds letter plus the
       tail A-I, ones before ten (AZU = 1 before IZHE = 10).
       (2) Eleven branches in which Glagolitic meets one other tongue:
       BR-10 Greek, BR-20 Hebrew, BR-29 Arabic, BR-37 Latin,
       BR-44 Japanese, BR-50 Ge'ez, BR-55 Armenian, BR-59 Coptic,
       BR-62 Georgian, BR-64 Cyrillic, BR-66 Korean -- each branch
       carrying one partner seat per station, 11 x 3 = 33 partner
       seats. (3) A map onto the 990 seats of the 963 x 990 frame:
       every seat receives the station pairing reference of its own
       station (311 / 611 / 911).
WHERE: ~/workspace/pontifex/research/codons963-seats990-2026-12-22/
       pairings/ -- glagolitic_pairings.py (this engine),
       test_pairings.py (fail-closed tests), pairings.json (export).
       The engine READS, and never edits, two neighbours: the house
       numeral tables (pontifex.tables, for verification) and the
       core seat ledger (../core/seats990.json, for the 990 map).
WHEN:  2026-12-22, the day the plate was delivered. Deterministic:
       the same plate always mints the same ledger.
WHY:   C(12,2) = 66 branches join the Twelve Tongues pairwise. One
       tongue, Glagolitic, meets the other eleven exactly once, so
       eleven branches carry its name. All eleven are BOUNDARY, not
       BUILT (the plate's own ruling, below); the 55 branches that do
       not touch Glagolitic are BUILT and are NOT this engine's seat --
       they are counted here for the frame's honesty and seated
       elsewhere. 11 + 55 = 66.
HOW:   See THE SEATING ALGORITHM below. Every value that a house
       table can check is checked against that table at build time,
       fail-closed; every transcription the plate leaves doubtful is
       flagged UNCERTAIN in the record itself, never silently firmed.

--------------------------------------------------------------------------------
THE WELLS (sources drawn on; no single tradition monopolizes the light)
--------------------------------------------------------------------------------
WELL 1 -- The Founder plate itself (2026-12-22), quoted in substance:
       "Lex Stellarrvm Familia v3 - Twelve Tongves - 66 Branches";
       "11 seats - C(12,2) = 66 - Glagolitic meets every other tongue
       once"; Trinity Seat, "tail A-I, ones before ten":
       311 SAY U+2C15 U+2C00 U+2C0A TVRIDO AZU IZHE 300+1+10 SEATED;
       611 SEE U+2C18 U+2C00 U+2C0A HERU AZU IZHE 600+1+10 BOUNDARY;
       911 FEEL U+2C1C U+2C00 U+2C0A TSI AZU IZHE 900+1+10 BOUNDARY.
       Branch rows BR-10/20/29/37/44/50/55/59/62/64/66 with partner
       forms at 311 / 611 / 911, every row BOUNDARY. Footnote:
       "All 11 BOUNDARY, not BUILT: Glagolitic hundreds above 300 are
       less reliably attested. 600 and 900 shown as decomposition,
       never faked as attested hundreds. 55 other branches BUILT."
       Seat line: "Lex Stellarrvm Familia v3 seat - 732 glyphs -
       Glagolitic 41 - true glyphs in UTF-8 register." The 732 / 41
       counts are the plate's claim, carried as metadata; this engine
       does not recount the Lex and does not print them as verified.
WELL 2 -- The house numeral tables, pontifex.tables (read-only):
       GLAGOLITIC seats U+2C15 TVRIDO = 300, U+2C00 AZU = 1,
       U+2C0A INITIAL IZHE = 10 (its twin U+2C09 IZHE also = 10),
       U+2C18 HERU = 600, U+2C1C TSI = 900 -- confirmed by direct
       lookup at build time, fail-closed. The same tables verify the
       Greek, Hebrew, Arabic, Armenian, Coptic, Georgian and Cyrillic
       partner sums glyph by glyph.
WELL 3 -- The core seat ledger, ../core/seats990.json (read-only):
       990 seats S-001..S-990, station by seat mod 3 (1 -> 311 Alpha,
       2 -> 611 Center, 0 -> 911 Omega), 330 seats per station, every
       seat's glagolitic_pair_flag standing at "NOT-SEATED" because
       the core spec named no pairing definition. This engine is the
       definition that lifts that flag -- see step 5 for exactly how
       far the lift reaches, and no farther.
WELL 4 -- Arithmetic itself: C(12,2) = 66; 11 Glagolitic branches +
       55 others = 66; 11 branches x 3 stations = 33 partner seats;
       33 + 3 Trinity stations = 36 pairing seats; 990 seats /
       3 stations = 330 seats per station. Each identity is asserted
       in verify_counts(), not merely asserted in prose.
WELL 5 -- The numeral practices of the partner tongues, each weighed
       in its own tongue and its own order: Greek / Arabic / Armenian
       / Coptic / Georgian alphabetic numerals (hundreds, then ten,
       then one); Hebrew additive hundreds above 400 (600 = 400+200,
       900 = 400+400+100, there being no single 600/900 letter in the
       house table); Latin subtractive Roman numerals (CMXI = 911);
       Japanese kanji numerals (hundreds named by multiplier);
       Korean Sino-Korean number words in the plate's romanization;
       Cyrillic / Slavonic ones-before-ten in the teens, matching
       the Glagolitic tail; Ethiopic (Ge'ez) numerals, whose plate
       glyphs could not be transcribed with certainty -- flagged,
       not faked (step 4).

--------------------------------------------------------------------------------
THE SEATING ALGORITHM (deterministic; the whole design on one page)
--------------------------------------------------------------------------------
DOCTRINE: A pairing is a meeting of two tongues at one number. The
Glagolitic side of every meeting is the Trinity: one hundreds letter
and the tail A-I, ones before ten -- the Slavonic teen order, in
which eleven is spoken one-on-ten. The partner side writes the same
number in its own tongue's own order; the engine does not force the
Glagolitic tail onto tongues that write ten before one. What is
seated is the meeting at branch/station level. What is NOT seated --
and is printed as not seated -- is any per-seat branch assignment
inside the 990 frame (step 5).

MECHANISM, step by step:

1. THE TRINITY, VERIFIED AGAINST THE HOUSE TABLE. For each station
   the engine builds the glyph string from the plate's codepoints,
   looks every glyph up in pontifex.tables.GLAGOLITIC, and asserts
   the decomposition: 311 = 300+1+10 (TVRIDO AZU IZHE, SEATED);
   611 = 600+1+10 (HERU AZU IZHE, BOUNDARY); 911 = 900+1+10
   (TSI AZU IZHE, BOUNDARY). If the house table parts from the plate
   at any glyph, the build raises instead of printing a claim.
   NOTE, courted honestly: the house table DOES seat HERU = 600 and
   TSI = 900 as values. BOUNDARY is therefore not "no value exists";
   it is the plate's attestation ruling -- hundreds above 300 are
   less reliably attested, so 600/900 stand as decomposition, never
   faked as attested hundreds. The value is table-seated; the
   attestation tier is BOUNDARY. Both facts print.

2. THE ELEVEN BRANCHES. Branch ids and partner tongues are the
   plate's, in plate order: BR-10 Greek, BR-20 Hebrew, BR-29 Arabic,
   BR-37 Latin, BR-44 Japanese, BR-50 Ge'ez, BR-55 Armenian,
   BR-59 Coptic, BR-62 Georgian, BR-64 Cyrillic, BR-66 Korean
   (the plate writes the last pairing Glagolitic x Korean, the rest
   Partner x Glagolitic; the label order is preserved as printed).
   Eleven distinct partners = every other tongue of the Twelve met
   exactly once. Every branch status is BOUNDARY, including its
   311 partner seat: the branch row is BOUNDARY entire, because the
   branch as a whole carries the 600/900 decomposition seats. The
   Trinity's 311 SEATED standing does not leak into the branches.

3. THE 33 PARTNER SEATS, EACH WEIGHED IN ITS OWN TONGUE. Per branch,
   one seat per station (311 / 611 / 911), each carrying: the plate
   form, the glyph form where the plate prints glyphs, codepoints,
   a decomposition whose parts sum to the station, the verification
   road (house-table sum, Roman-numeral parse, kanji / romanization
   decomposition, or -- Ge'ez only -- uncertain candidate), a
   transcription certainty flag, and the reasoning for the assignment
   inline (house law: a correspondence without its reasoning is not
   shippable). Verification roads:
     - house-table-sum: Greek, Hebrew, Arabic, Armenian (plate
       lowercase read against the table's uppercase seats), Georgian,
       Cyrillic -- glyph values summed from pontifex.tables.
     - house-table-sum, glyphs derived: Coptic. The plate prints the
       romanization TI-I-A / KHI-I-A / SAMPI-I-A, not Coptic glyphs.
       The glyph forms are derived from the house COPTIC table
       (tau 300, khi 600, sampi 900, iauda 10, alfa 1) and flagged
       DERIVED, never printed as plate glyphs.
     - roman-numeral parse: Latin CCCXI / DCXI / CMXI, parsed by the
       subtractive rule and asserted against the station.
     - decomposition: Japanese kanji (multiplier + hundred + ten +
       one) and Korean romanization (sam/yuk/gu + baek + sip + il),
       parts named and summed. No Hangul form is claimed for Korean;
       the plate's romanization is the form of record.
     - UNCERTAIN candidate: Ge'ez (step 4).

4. UNCERTAINTIES, FLAGGED NOT INVENTED. Four seats of doubt, each
   printed in the record at its coordinate:
     (a) BR-50 Ge'ez: the plate's Ethiopic glyphs, at plate scale,
       do not transcribe with certainty. The engine records the
       plate form as UNCERTAIN and offers the Ethiopic-numeral
       candidate the value requires (311 = three-hundred ten-one,
       in Ethiopic digits 3x100 + 10 + 1, and likewise 6x100, 9x100)
       explicitly as a CANDIDATE, certainty UNCERTAIN, verified only
       as arithmetic (the parts sum to the station), never as a
       reading of the plate. The lift is a legible plate or the
       Founder's transcription.
     (b) BR-10 Greek 911: the plate's 900 glyph is sampi-like; the
       house GREEK table seats sampi = 900, so the form is seated
       with the likeness noted. Certainty: seated-with-note.
     (c) BR-59 Coptic: romanization on the plate, glyphs derived
       from the house table (step 3). Certainty: DERIVED.
     (d) BR-64 Cyrillic: the plate forms TAI / XAI / (Tse)AI are
       Latin-look -- Cyrillic Te, A, I, Kha and Tse resemble Latin
       T, A, I, X and a ligature. The codepoints seated here are
       Cyrillic (U+0422, U+0410, U+0406, U+0425, U+0426), assigned by
       the branch label and confirmed by the house CYRILLIC values
       (300, 1, 10, 600, 900; ones before ten, matching the
       Glagolitic tail). The visual ambiguity is flagged; no Latin
       codepoint is seated in a Cyrillic branch. The house table
       also seats a second 900 (little yus); the plate's Tse form is
       the one seated, the alternative noted, not vanished.
     (e) BR-66 Korean: romanization only, as printed. No Hangul
       transcription is invented to dress it.

5. THE MAP ONTO THE 990 SEATS -- DEFINED HONESTLY. The pairing is
   seated at branch/station level: 33 partner seats + 3 Trinity
   stations. The 990-seat map does exactly this and no more: every
   seat of the core ledger receives (i) its station pairing
   reference, TRINITY-311 / TRINITY-611 / TRINITY-911 by its own
   station, (ii) the list of the eleven partner-seat ids seated at
   that station (BR-10@311 ... BR-66@311, etc.), and (iii) the flag
   glagolitic_pair_flag lifted from the core's "NOT-SEATED" to
   "BOUNDARY-seated". The lift is real but bounded: it says this
   seat's station has a seated Glagolitic pairing reference; it does
   NOT say this seat belongs to a particular branch. No branch is
   derived from position_in_register or any other seat coordinate --
   that assignment is not in the plate and is not invented here.
   Counts: 990 seats mapped, 330 per station; 990 station
   references; 990 x 11 = 10,890 partner-seat incidences referenced,
   against 33 partner seats actually seated. Incidences are
   references, never seats; the two numbers print side by side so
   neither can be mistaken for the other. If the core ledger is
   absent, the engine synthesizes seat ids/stations by the core's
   published rule (seat mod 3) and flags the source as synthesized;
   in the seated tree the ledger is read and its 990 / 330 counts
   asserted.

6. STATUS, ENTIRE. Trinity: 311 SEATED, 611 BOUNDARY, 911 BOUNDARY.
   Branches: 11 BOUNDARY, 0 BUILT in this engine. Frame context:
   55 other branches BUILT (plate claim, seated elsewhere), 11 + 55
   = 66 = C(12,2). Per-seat flag: 990 BOUNDARY-seated, 0 NOT-SEATED
   remaining in the map (the core ledger itself is untouched; the
   lift lives in this engine's map, and seating it into the core is
   a separate pen stroke, not taken here).

--------------------------------------------------------------------------------
THE FOUR-ELEMENT CONTENT TEST (Inputs / Processes / Outputs / Tolerances)
--------------------------------------------------------------------------------
INPUTS:     The Founder plate's constants and forms (Trinity
            codepoints, branch ids, partner forms, statuses), the
            house tables pontifex.tables (read-only verification),
            and the core ledger ../core/seats990.json (read-only).
            No randomness, no clock, no network.
PROCESSES:  Trinity verification against GLAGOLITIC; partner-seat
            weighing per tongue (step 3 roads); uncertainty flagging;
            990-seat station-reference mapping; fail-closed count
            verification.
OUTPUTS:    The pairing ledger (Trinity + 11 branches / 33 partner
            seats + 990-seat map), exported as pairings.json, and a
            count report printed by the module main.
TOLERANCES: Exact integer equality on every value and count. Zero
            tolerance: verify_counts() and the table lookups raise on
            any parting. Transcription certainty is categorical
            (SEATED / SEATED-WITH-NOTE / DERIVED / ROMANIZATION-ONLY /
            UNCERTAIN), never a percentage dressed as knowledge.

93 -- Live, Love, and let Love, Live.
"""

from __future__ import annotations

import json
import sys
from dataclasses import asdict, dataclass, field
from math import comb
from pathlib import Path
from typing import Optional

# =============================================================================
# CONSTANTS -- the plate's numbers, named once, never re-derived by stealth
# =============================================================================
# DOCTRINE: 66 branches join Twelve Tongues pairwise, C(12,2) = 66;
# Glagolitic meets the other eleven once, so 11 branches are its seats
# and 55 are not. All 11 are BOUNDARY; the 55 are BUILT elsewhere.
# MECHANISM: every constant below is asserted against the built ledger
# in verify_counts(); a constant that parts from the construction
# fails closed.

TONGUE_COUNT = 12
BRANCH_COUNT_TOTAL = comb(TONGUE_COUNT, 2)      # C(12,2) = 66
GLAGOLITIC_BRANCH_COUNT = 11                    # meets every other tongue once
OTHER_BRANCH_COUNT_BUILT = 55                   # plate claim; seated elsewhere
STATIONS = (311, 611, 911)                      # SAY / SEE / FEEL
PARTNER_SEAT_COUNT = GLAGOLITIC_BRANCH_COUNT * len(STATIONS)   # 33
SEAT_COUNT = 990
SEATS_PER_STATION = SEAT_COUNT // len(STATIONS)                # 330

# Plate metadata carried as the plate's claim, NOT verified by this engine:
# the engine does not recount the Lex Stellarrvm Familia v3 glyph census.
LEX_VERSION = "Lex Stellarrvm Familia v3"
LEX_GLYPHS_PLATE_CLAIM = 732
LEX_GLAGOLITIC_GLYPHS_PLATE_CLAIM = 41

STATUS_SEATED = "SEATED"
STATUS_BOUNDARY = "BOUNDARY"
# The per-seat flag after the lift (header step 5): bounded, station-level.
FLAG_BOUNDARY_SEATED = "BOUNDARY-seated"
FLAG_NOT_SEATED = "NOT-SEATED"      # the core ledger's standing flag

# Transcription certainty, categorical (header step 4).
CERT_SEATED = "SEATED"                      # plate glyphs, table-verified
CERT_SEATED_WITH_NOTE = "SEATED-WITH-NOTE"  # seated; likeness/look noted
CERT_DERIVED = "DERIVED"                    # glyphs derived, plate romanized
CERT_ROMANIZATION = "ROMANIZATION-ONLY"     # plate romanization is the form
CERT_UNCERTAIN = "UNCERTAIN"                # candidate only; lift named


# =============================================================================
# HOUSE TABLES -- read-only verification wells, fail-closed
# =============================================================================
# DOCTRINE: a value is not seated because this module says so; it is
# seated because the house table, read at build time, says so. If the
# table cannot be read or parts from the plate, the build raises --
# there is deliberately NO embedded fallback table, because a fallback
# would fake the very verification it replaced.
# MECHANISM: locate the pontifex repo root by walking up from this file
# (pairings -> codons963-seats990 -> research -> pontifex), put it on
# sys.path, import pontifex.tables, and hand back the named banks.

def _load_house_tables() -> dict:
    here = Path(__file__).resolve()
    for ancestor in here.parents:
        if (ancestor / "pontifex" / "tables.py").is_file():
            if str(ancestor) not in sys.path:
                sys.path.insert(0, str(ancestor))
            from pontifex import tables  # read-only; never edited here
            return {
                name: getattr(tables, name)
                for name in ("GLAGOLITIC", "GREEK", "HEBREW",
                             "ARABIC_ABJAD", "ARMENIAN", "COPTIC",
                             "GEORGIAN", "CYRILLIC")
            }
    raise RuntimeError(
        "house tables pontifex.tables not found above "
        f"{here}; verification cannot be faked, build refused")


HOUSE_TABLES = _load_house_tables()


def _table_sum(table_name: str, glyphs: str, *, upper: bool = False) -> int:
    """Sum glyph values from a house table; raise on any unseated glyph.

    MECHANISM: Armenian plate forms are lowercase while the house bank
    seats uppercase; upper=True reads the plate form against its
    uppercase seat. Every other bank is read glyph-exact.
    """
    table = HOUSE_TABLES[table_name]
    total = 0
    for glyph in glyphs:
        key = glyph.upper() if upper else glyph
        if key not in table:
            raise AssertionError(
                f"{table_name} table does not seat glyph {glyph!r} "
                f"(U+{ord(glyph):04X}); value not invented")
        total += table[key]
    return total


def _codepoints(text: str) -> list[str]:
    return [f"U+{ord(ch):04X}" for ch in text]


# =============================================================================
# THE TRINITY SEAT -- 311 SAY / 611 SEE / 911 FEEL, tail A-I
# =============================================================================
# DOCTRINE: one hundreds letter, then the tail AZU (1) before IZHE
# (10): ones before ten, the Slavonic teen order. 311 is SEATED;
# 611 and 911 are BOUNDARY -- decomposition shown, never faked as
# attested hundreds (plate footnote, Well 1).
# MECHANISM: glyphs built from the plate's codepoints; every glyph
# valued by direct GLAGOLITIC lookup; decomposition asserted exact.

@dataclass(frozen=True)
class TrinityStation:
    station: int                 # 311 / 611 / 911
    verb: str                    # SAY / SEE / FEEL
    glyphs: str                  # e.g. TVRIDO+AZU+IZHE glyph string
    codepoints: tuple            # ("U+2C15", "U+2C00", "U+2C0A")
    letter_names: tuple          # ("TVRIDO", "AZU", "IZHE")
    decomposition: tuple         # (300, 1, 10) -- ones before ten
    status: str                  # SEATED (311) / BOUNDARY (611, 911)
    reasoning: str               # why this seat stands as it stands


_TRINITY_SPEC = (
    # station, verb, codepoints, names, status, reasoning
    (311, "SAY", (0x2C15, 0x2C00, 0x2C0A),
     ("TVRIDO", "AZU", "IZHE"), STATUS_SEATED,
     "TVRIDO = 300 is within the reliably attested hundreds; the "
     "plate seats 311 entire. Tail AZU (1) before IZHE (10)."),
    (611, "SEE", (0x2C18, 0x2C00, 0x2C0A),
     ("HERU", "AZU", "IZHE"), STATUS_BOUNDARY,
     "House table seats HERU = 600 as a value, but hundreds above "
     "300 are less reliably attested (plate ruling): 611 stands as "
     "decomposition 600+1+10, BOUNDARY, never faked as an attested "
     "hundred. Tail AZU (1) before IZHE (10)."),
    (911, "FEEL", (0x2C1C, 0x2C00, 0x2C0A),
     ("TSI", "AZU", "IZHE"), STATUS_BOUNDARY,
     "House table seats TSI = 900 as a value, but hundreds above "
     "300 are less reliably attested (plate ruling): 911 stands as "
     "decomposition 900+1+10, BOUNDARY, never faked as an attested "
     "hundred. Tail AZU (1) before IZHE (10)."),
)


def build_trinity() -> list[TrinityStation]:
    """Build and table-verify the three Trinity stations, fail-closed."""
    glagolitic = HOUSE_TABLES["GLAGOLITIC"]
    stations: list[TrinityStation] = []
    for station, verb, cps, names, status, reasoning in _TRINITY_SPEC:
        glyphs = "".join(chr(cp) for cp in cps)
        # Direct house-table verification: 2C15=300, 2C00=1, 2C0A=10,
        # 2C18=600, 2C1C=900 -- confirmed here, not assumed.
        decomposition = tuple(glagolitic[g] for g in glyphs)
        assert sum(decomposition) == station, (
            f"Trinity {station} parted: table decomposition "
            f"{decomposition} sums to {sum(decomposition)}")
        # The tail law, asserted as order, not just sum: ones before ten.
        assert decomposition[1:] == (1, 10), (
            f"Trinity {station} tail parted: {decomposition[1:]} "
            "is not A-I, ones before ten")
        stations.append(TrinityStation(
            station=station, verb=verb, glyphs=glyphs,
            codepoints=tuple(f"U+{cp:04X}" for cp in cps),
            letter_names=names, decomposition=decomposition,
            status=status, reasoning=reasoning))
    return stations


# =============================================================================
# THE ELEVEN BRANCHES -- 33 partner seats, each weighed in its own tongue
# =============================================================================
# DOCTRINE: the partner writes the station number in its own tongue's
# own order and practice; reasoning rides with every assignment.
# MECHANISM: a declarative spec per branch; build_branches() weighs
# each seat by its named verification road and asserts the sum equals
# the station. Uncertain seats assert arithmetic only and carry their
# flag and lift in the record.

@dataclass(frozen=True)
class PartnerSeat:
    seat_id: str                 # "BR-10@311"
    branch_id: str               # "BR-10"
    station: int                 # 311 / 611 / 911
    verb: str                    # SAY / SEE / FEEL (the station's verb)
    partner_form_plate: str      # as the plate prints it (or UNCERTAIN)
    partner_glyphs: Optional[str]  # glyph form; None if plate gives none
    codepoints: tuple            # of partner_glyphs; empty if none claimed
    decomposition: tuple         # ((part, value), ...) summing to station
    verification: str            # the road the sum was checked by
    certainty: str               # CERT_* flag (header step 4)
    status: str                  # BOUNDARY, every branch seat entire
    reasoning: str               # why this form, in this tongue, this cell
    uncertainty: Optional[str]   # the doubt + lift, or None if none


@dataclass(frozen=True)
class Branch:
    branch_id: str               # "BR-10" .. "BR-66" (plate order)
    partner_tongue: str          # "Greek" .. "Korean"
    pairing_label: str           # plate order preserved, e.g. "Greek x Glagolitic"
    status: str                  # BOUNDARY (all eleven)
    reasoning: str               # why this branch stands BOUNDARY
    seats: tuple                 # three PartnerSeat, 311 / 611 / 911


_VERB = {311: "SAY", 611: "SEE", 911: "FEEL"}
_BRANCH_BOUNDARY_REASON = (
    "Branch row BOUNDARY entire (plate status column): the branch "
    "carries the 611/911 decomposition seats, and Glagolitic hundreds "
    "above 300 are less reliably attested. The 311 partner seat "
    "inherits the branch standing; Trinity 311 SEATED does not leak "
    "into the branches.")

# Spec rows: (branch, tongue, label, verification road, certainty,
#             forms per station, decomposition parts per station,
#             reasoning, uncertainty-or-None)
# Forms are the plate's forms. Decomposition parts are (part, value).
_BRANCH_SPEC = (
    ("BR-10", "Greek", "Greek x Glagolitic", "house-table-sum:GREEK",
     CERT_SEATED_WITH_NOTE,
     {311: "τια", 611: "χια", 911: "ϡια"},
     {311: (("τ", 300), ("ι", 10), ("α", 1)),
      611: (("χ", 600), ("ι", 10), ("α", 1)),
      911: (("ϡ", 900), ("ι", 10), ("α", 1))},
     "Greek alphabetic numerals in Greek order: hundreds, ten, one "
     "(tau 300, khi 600, sampi 900; iota 10; alpha 1). The partner "
     "keeps its own order; the ones-before-ten tail is Glagolitic's.",
     "911: plate 900 glyph is sampi-like; house GREEK seats sampi "
     "= 900, so seated with the likeness noted, not hidden."),
    ("BR-20", "Hebrew", "Hebrew x Glagolitic", "house-table-sum:HEBREW",
     CERT_SEATED,
     {311: "שיא", 611: "תריא", 911: "תתקיא"},
     {311: (("ש", 300), ("י", 10), ("א", 1)),
      611: (("ת", 400), ("ר", 200), ("י", 10), ("א", 1)),
      911: (("ת", 400), ("ת", 400), ("ק", 100), ("י", 10), ("א", 1))},
     "Hebrew alphabetic numerals; the house table seats no single "
     "600/900 letter, so hundreds above 400 are additive, as the "
     "plate writes them: 611 = tav+resh (400+200), 911 = tav+tav+qof "
     "(400+400+100), tail yod-alef (10+1) in Hebrew order.",
     None),
    ("BR-29", "Arabic", "Arabic x Glagolitic",
     "house-table-sum:ARABIC_ABJAD", CERT_SEATED,
     {311: "شيا", 611: "خيا", 911: "ظيا"},
     {311: (("ش", 300), ("ي", 10), ("ا", 1)),
      611: (("خ", 600), ("ي", 10), ("ا", 1)),
      911: (("ظ", 900), ("ي", 10), ("ا", 1))},
     "Arabic abjad values in Arabic order: shin 300, kha 600, za "
     "900; ya 10; alif 1. Written right-to-left as Arabic is; the "
     "stored string is logical order, hundreds first.",
     None),
    ("BR-37", "Latin", "Latin x Glagolitic", "roman-numeral-parse",
     CERT_SEATED,
     {311: "CCCXI", 611: "DCXI", 911: "CMXI"},
     {311: (("CCC", 300), ("X", 10), ("I", 1)),
      611: (("DC", 600), ("X", 10), ("I", 1)),
      911: (("CM", 900), ("X", 10), ("I", 1))},
     "Latin Roman numerals, subtractive where Latin subtracts: "
     "CCCXI = 311, DCXI = 611, CMXI = 911 (CM = 1000-100). Parsed "
     "by rule at build time, not merely decomposed by hand.",
     None),
    ("BR-44", "Japanese", "Japanese x Glagolitic",
     "kanji-numeral-decomposition", CERT_SEATED,
     {311: "三百十一", 611: "六百十一", 911: "九百十一"},
     {311: (("三百", 300), ("十", 10), ("一", 1)),
      611: (("六百", 600), ("十", 10), ("一", 1)),
      911: (("九百", 900), ("十", 10), ("一", 1))},
     "Japanese kanji numerals name the multiplier: san-byaku (three "
     "hundreds), rop-pyaku in speech written roku-hyaku (six "
     "hundreds), kyuu-hyaku (nine hundreds); then juu-ichi, ten-one. "
     "No alphabetic hundreds letter exists to fake; the count is "
     "spoken entire.",
     None),
    ("BR-50", "Ge'ez", "Ge'ez x Glagolitic",
     "ethiopic-candidate-arithmetic-only", CERT_UNCERTAIN,
     # Plate glyphs do not transcribe with certainty at plate scale.
     # The forms below are CANDIDATES the value requires in Ethiopic
     # numerals (digit x hundred + ten + one), flagged UNCERTAIN in
     # every field that carries them; they are not a plate reading.
     {311: "፫፻፲፩", 611: "፮፻፲፩", 911: "፱፻፲፩"},
     {311: (("፫፻ (3x100)", 300), ("፲", 10), ("፩", 1)),
      611: (("፮፻ (6x100)", 600), ("፲", 10), ("፩", 1)),
      911: (("፱፻ (9x100)", 900), ("፲", 10), ("፩", 1))},
     "Ethiopic numerals are decimal signs, not letters: a digit "
     "before the hundred sign multiplies it (3x100, 6x100, 9x100), "
     "then ten, then one. The candidate is what the station value "
     "requires in that system; whether the plate prints exactly "
     "these signs is NOT asserted.",
     "UNCERTAIN transcription: plate Ethiopic glyphs illegible at "
     "plate scale. Candidate verified as arithmetic only. Lift: a "
     "legible plate or the Founder's transcription. Until lifted, "
     "no Ge'ez glyph form is seated as read."),
    ("BR-55", "Armenian", "Armenian x Glagolitic",
     "house-table-sum:ARMENIAN(uppercase-seat)", CERT_SEATED,
     {311: "յժա", 611: "ոժա", 911: "ջժա"},
     {311: (("յ", 300), ("ժ", 10), ("ա", 1)),
      611: (("ո", 600), ("ժ", 10), ("ա", 1)),
      911: (("ջ", 900), ("ժ", 10), ("ա", 1))},
     "Armenian alphabetic numerals in Armenian order, plate "
     "lowercase read against the house table's uppercase seats: "
     "yi 300, vo 600, jheh 900; zhe 10; ayb 1.",
     None),
    ("BR-59", "Coptic", "Coptic x Glagolitic",
     "house-table-sum:COPTIC(glyphs-derived)", CERT_DERIVED,
     # Plate prints romanization TI-I-A / KHI-I-A / SAMPI-I-A.
     # Glyph forms are derived from the house COPTIC table and
     # flagged DERIVED; partner_form_plate keeps the romanization.
     {311: "ⲧⲓⲁ", 611: "ⲭⲓⲁ", 911: "ⳁⲓⲁ"},
     {311: (("ⲧ TI", 300), ("ⲓ I", 10), ("ⲁ A", 1)),
      611: (("ⲭ KHI", 600), ("ⲓ I", 10), ("ⲁ A", 1)),
      911: (("ⳁ SAMPI", 900), ("ⲓ I", 10), ("ⲁ A", 1))},
     "Coptic alphabetic numerals following the Greek seats: tau "
     "300, khi 600, sampi 900; iauda 10; alfa 1 -- the plate's "
     "TI-I-A / KHI-I-A / SAMPI-I-A in Coptic order, ten before one.",
     "DERIVED glyphs: the plate prints romanization only. Glyph "
     "forms come from the house COPTIC table, flagged DERIVED, "
     "never printed as plate glyphs."),
    ("BR-62", "Georgian", "Georgian x Glagolitic",
     "house-table-sum:GEORGIAN", CERT_SEATED,
     {311: "ტია", 611: "ქია", 911: "შია"},
     {311: (("ტ", 300), ("ი", 10), ("ა", 1)),
      611: (("ქ", 600), ("ი", 10), ("ა", 1)),
      911: (("შ", 900), ("ი", 10), ("ა", 1))},
     "Georgian alphabetic numerals in Georgian order: tar 300, "
     "khar 600, shin 900; in 10; an 1.",
     None),
    ("BR-64", "Cyrillic", "Cyrillic x Glagolitic",
     "house-table-sum:CYRILLIC", CERT_SEATED_WITH_NOTE,
     {311: "ТАІ", 611: "ХАІ", 911: "ЦАІ"},
     {311: (("Т", 300), ("А", 1), ("І", 10)),
      611: (("Х", 600), ("А", 1), ("І", 10)),
      911: (("Ц", 900), ("А", 1), ("І", 10))},
     "Cyrillic / Slavonic alphabetic numerals with the teen tail "
     "ones before ten -- A (1) before I (10) -- matching the "
     "Glagolitic tail, as kin scripts should: Te 300, Kha 600, "
     "Tse 900. Codepoints seated are Cyrillic (U+0422, U+0425, "
     "U+0426, U+0410, U+0406), assigned by branch label and "
     "confirmed by house CYRILLIC values.",
     "Latin-look plate forms (TAI / XAI / Tse-AI): visual ambiguity "
     "flagged; no Latin codepoint seated. House table also seats a "
     "second 900 (little yus); the plate's Tse form is seated, the "
     "alternative noted, not vanished."),
    ("BR-66", "Korean", "Glagolitic x Korean",
     "korean-romanization-decomposition", CERT_ROMANIZATION,
     {311: "sam-baek-sip-il", 611: "yuk-baek-sip-il",
      911: "gu-baek-sip-il"},
     {311: (("sam-baek (3x100)", 300), ("sip", 10), ("il", 1)),
      611: (("yuk-baek (6x100)", 600), ("sip", 10), ("il", 1)),
      911: (("gu-baek (9x100)", 900), ("sip", 10), ("il", 1))},
     "Sino-Korean number words in the plate's romanization: sam / "
     "yuk / gu (3 / 6 / 9) x baek (hundred), sip (ten), il (one). "
     "The plate writes this branch Glagolitic x Korean, reversing "
     "the label order; preserved as printed.",
     "ROMANIZATION-ONLY: the plate gives no Hangul; none is "
     "invented here to dress the seat."),
)

# Plate-printed form where it differs from the glyph form seated.
_PLATE_FORM_OVERRIDE = {
    ("BR-59", 311): "TI-I-A", ("BR-59", 611): "KHI-I-A",
    ("BR-59", 911): "SAMPI-I-A",
    ("BR-50", 311): "UNCERTAIN (Ethiopic glyphs, plate scale)",
    ("BR-50", 611): "UNCERTAIN (Ethiopic glyphs, plate scale)",
    ("BR-50", 911): "UNCERTAIN (Ethiopic glyphs, plate scale)",
}


def _roman_value(text: str) -> int:
    """Parse a Roman numeral by the subtractive rule (Latin road)."""
    values = {"I": 1, "V": 5, "X": 10, "L": 50,
              "C": 100, "D": 500, "M": 1000}
    total, previous = 0, 0
    for ch in reversed(text):
        value = values[ch]
        total = total - value if value < previous else total + value
        previous = max(previous, value)
    return total


def _verify_partner_seat(road: str, glyphs: str, station: int,
                         decomposition: tuple) -> None:
    """Weigh one partner seat by its named road; raise on any parting.

    MECHANISM: house-table roads sum the glyphs from pontifex.tables;
    the Latin road parses the numeral; decomposition roads (kanji,
    Korean romanization, Ge'ez candidate) assert the named parts sum
    to the station -- arithmetic only, with certainty flagged in the
    record so arithmetic is never mistaken for attestation.
    """
    parts_sum = sum(value for _part, value in decomposition)
    assert parts_sum == station, (
        f"decomposition {decomposition} sums to {parts_sum}, "
        f"station is {station}")
    if road.startswith("house-table-sum:"):
        table_name = road.split(":", 1)[1].split("(", 1)[0]
        upper = "uppercase-seat" in road
        table_sum = _table_sum(table_name, glyphs, upper=upper)
        assert table_sum == station, (
            f"{table_name} table sum of {glyphs!r} is {table_sum}, "
            f"station is {station}")
    elif road == "roman-numeral-parse":
        parsed = _roman_value(glyphs)
        assert parsed == station, (
            f"Roman parse of {glyphs!r} is {parsed}, station {station}")


def build_branches() -> list[Branch]:
    """Build the eleven branches and their 33 partner seats."""
    branches: list[Branch] = []
    for (branch_id, tongue, label, road, certainty, forms,
         decompositions, reasoning, uncertainty) in _BRANCH_SPEC:
        seats: list[PartnerSeat] = []
        for station in STATIONS:
            glyphs = forms[station]
            decomposition = decompositions[station]
            _verify_partner_seat(road, glyphs, station, decomposition)
            # Korean romanization and the Ge'ez candidate carry no
            # seated glyph claim of the same kind: Korean glyphs are
            # the romanization itself; Ge'ez glyphs are candidate.
            # Codepoints print for every form so the record is exact
            # about what string it carries, flag beside it.
            seats.append(PartnerSeat(
                seat_id=f"{branch_id}@{station}",
                branch_id=branch_id, station=station,
                verb=_VERB[station],
                partner_form_plate=_PLATE_FORM_OVERRIDE.get(
                    (branch_id, station), glyphs),
                partner_glyphs=glyphs,
                codepoints=tuple(_codepoints(glyphs)),
                decomposition=decomposition,
                verification=road, certainty=certainty,
                status=STATUS_BOUNDARY, reasoning=reasoning,
                uncertainty=uncertainty))
        branches.append(Branch(
            branch_id=branch_id, partner_tongue=tongue,
            pairing_label=label, status=STATUS_BOUNDARY,
            reasoning=_BRANCH_BOUNDARY_REASON, seats=tuple(seats)))
    return branches


# =============================================================================
# THE 990-SEAT MAP -- station pairing reference, honestly bounded
# =============================================================================
# DOCTRINE (header step 5): the pairing is seated at branch/station
# level. Each of the 990 seats receives its station's pairing
# reference and the eleven partner-seat ids at that station; its flag
# lifts NOT-SEATED -> BOUNDARY-seated. No per-seat branch assignment
# is claimed or derived from any seat coordinate.
# MECHANISM: read ../core/seats990.json read-only when present (assert
# 990 seats, 330 per station); otherwise synthesize ids/stations by
# the core's published seat-mod-3 rule and flag the source.

@dataclass(frozen=True)
class SeatPairingReference:
    seat_id: str                     # "S-001" .. "S-990"
    seat_number: int                 # 1..990
    station: int                     # 311 / 611 / 911 (core ledger)
    station_pairing_reference: str   # "TRINITY-311" etc.
    partner_seat_ids: tuple          # eleven "BR-xx@<station>" ids
    glagolitic_pair_flag: str        # "BOUNDARY-seated" (the lift)
    flag_before: str                 # "NOT-SEATED" (core standing)


_STATION_BY_RESIDUE = {1: 311, 2: 611, 0: 911}   # core coordination


def _core_seats() -> tuple[list[tuple[str, int, int]], str]:
    """Return [(seat_id, seat_number, station)] and the source flag."""
    ledger = (Path(__file__).resolve().parent.parent
              / "core" / "seats990.json")
    if ledger.is_file():
        document = json.loads(ledger.read_text(encoding="utf-8"))
        seats = [(s["seat_id"], s["seat_number"], s["station"])
                 for s in document["seats"]]
        return seats, "core-ledger:../core/seats990.json (read-only)"
    # Fallback, flagged in the export: the core's published rule.
    seats = [(f"S-{n:03d}", n, _STATION_BY_RESIDUE[n % 3])
             for n in range(1, SEAT_COUNT + 1)]
    return seats, "synthesized:seat-mod-3 (core ledger absent)"


def build_seat_map(branches: Optional[list[Branch]] = None
                   ) -> tuple[list[SeatPairingReference], str]:
    """Map every one of the 990 seats to its station pairing reference."""
    if branches is None:
        branches = build_branches()
    partner_ids_by_station = {
        station: tuple(branch.seats[STATIONS.index(station)].seat_id
                       for branch in branches)
        for station in STATIONS
    }
    core_seats, source = _core_seats()
    assert len(core_seats) == SEAT_COUNT, (
        f"core seat count parted: {len(core_seats)} != {SEAT_COUNT}")
    seat_map = [
        SeatPairingReference(
            seat_id=seat_id, seat_number=seat_number, station=station,
            station_pairing_reference=f"TRINITY-{station}",
            partner_seat_ids=partner_ids_by_station[station],
            glagolitic_pair_flag=FLAG_BOUNDARY_SEATED,
            flag_before=FLAG_NOT_SEATED)
        for seat_id, seat_number, station in core_seats
    ]
    return seat_map, source


# =============================================================================
# VERIFICATION -- fail-closed: a count that parts raises, never prints
# =============================================================================
# DOCTRINE: Method of Science. The engine recounts itself against the
# plate on every build and refuses a ledger that parts at any seat.

def count_report(trinity: list[TrinityStation], branches: list[Branch],
                 seat_map: list[SeatPairingReference]) -> dict:
    """Recount every plate quantity from the built records."""
    partner_seats = [seat for branch in branches for seat in branch.seats]
    return {
        "tongues": TONGUE_COUNT,
        "branches_total_C_12_2": BRANCH_COUNT_TOTAL,
        "glagolitic_branches": len(branches),
        "other_branches_built_plate_claim": OTHER_BRANCH_COUNT_BUILT,
        "trinity_stations": len(trinity),
        "trinity_seated": sum(1 for t in trinity
                              if t.status == STATUS_SEATED),
        "trinity_boundary": sum(1 for t in trinity
                                if t.status == STATUS_BOUNDARY),
        "partner_seats": len(partner_seats),
        "pairing_seats_total": len(partner_seats) + len(trinity),
        "branches_boundary": sum(1 for b in branches
                                 if b.status == STATUS_BOUNDARY),
        "branches_built_in_this_engine": sum(
            1 for b in branches if b.status == "BUILT"),
        "partner_seats_boundary": sum(
            1 for s in partner_seats if s.status == STATUS_BOUNDARY),
        "partner_seats_by_station": {
            station: sum(1 for s in partner_seats if s.station == station)
            for station in STATIONS},
        "certainty_counts": {
            certainty: sum(1 for s in partner_seats
                           if s.certainty == certainty)
            for certainty in (CERT_SEATED, CERT_SEATED_WITH_NOTE,
                              CERT_DERIVED, CERT_ROMANIZATION,
                              CERT_UNCERTAIN)},
        "seats_mapped": len(seat_map),
        "seats_by_station": {
            station: sum(1 for s in seat_map if s.station == station)
            for station in STATIONS},
        "seats_flag_boundary_seated": sum(
            1 for s in seat_map
            if s.glagolitic_pair_flag == FLAG_BOUNDARY_SEATED),
        "seats_flag_not_seated_remaining": sum(
            1 for s in seat_map
            if s.glagolitic_pair_flag == FLAG_NOT_SEATED),
        # References, not seats: printed beside the 33 so the two
        # numbers can never be mistaken for one another (step 5).
        "partner_seat_reference_incidences": sum(
            len(s.partner_seat_ids) for s in seat_map),
    }


def verify_counts(trinity: list[TrinityStation], branches: list[Branch],
                  seat_map: list[SeatPairingReference]) -> dict:
    """Assert every plate count exactly; return the count report."""
    report = count_report(trinity, branches, seat_map)
    expected = {
        "tongues": 12, "branches_total_C_12_2": 66,
        "glagolitic_branches": 11,
        "other_branches_built_plate_claim": 55,
        "trinity_stations": 3, "trinity_seated": 1,
        "trinity_boundary": 2, "partner_seats": 33,
        "pairing_seats_total": 36, "branches_boundary": 11,
        "branches_built_in_this_engine": 0,
        "partner_seats_boundary": 33,
        "partner_seats_by_station": {311: 11, 611: 11, 911: 11},
        "seats_mapped": 990,
        "seats_by_station": {311: 330, 611: 330, 911: 330},
        "seats_flag_boundary_seated": 990,
        "seats_flag_not_seated_remaining": 0,
        "partner_seat_reference_incidences": 990 * 11,
    }
    for key, want in expected.items():
        got = report[key]
        assert got == want, f"count parted at {key}: got {got}, plate {want}"
    assert GLAGOLITIC_BRANCH_COUNT + OTHER_BRANCH_COUNT_BUILT \
        == BRANCH_COUNT_TOTAL == comb(TONGUE_COUNT, 2)
    # Eleven distinct partners: every other tongue met exactly once.
    partners = [b.partner_tongue for b in branches]
    assert len(set(partners)) == 11, f"partners not distinct: {partners}"
    # Every referenced partner seat exists; every seat's reference
    # names its own station.
    seated_ids = {s.seat_id for b in branches for s in b.seats}
    for seat in seat_map:
        assert seat.station_pairing_reference == f"TRINITY-{seat.station}"
        assert len(seat.partner_seat_ids) == 11
        assert set(seat.partner_seat_ids) <= seated_ids
        assert all(pid.endswith(f"@{seat.station}")
                   for pid in seat.partner_seat_ids)
    assert [s.seat_number for s in seat_map] == list(range(1, 991))
    return report


def build_all() -> tuple[list[TrinityStation], list[Branch],
                         list[SeatPairingReference], str, dict]:
    """Build trinity + branches + seat map and verify fail-closed."""
    trinity = build_trinity()
    branches = build_branches()
    seat_map, source = build_seat_map(branches)
    report = verify_counts(trinity, branches, seat_map)
    return trinity, branches, seat_map, source, report


# =============================================================================
# EXPORT -- pairings.json, metadata carrying the honest seats
# =============================================================================
# DOCTRINE: the ledger travels with its reasoning: the bounded
# definition of the 990 map, the uncertainty flags with their lifts,
# and the plate claims this engine does not verify all ride in the
# metadata, so no downstream reader mistakes a candidate for a reading
# or a reference incidence for a seat.
# MECHANISM: stdlib json, UTF-8, glyphs unescaped for legibility.

def _jsonable(value):
    if isinstance(value, dict):
        return {str(k): _jsonable(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [_jsonable(v) for v in value]
    return value


def ledger_document() -> dict:
    """The full exportable document: metadata + trinity + branches + map."""
    trinity, branches, seat_map, source, report = build_all()
    uncertainties = [
        {"seat_id": seat.seat_id, "certainty": seat.certainty,
         "uncertainty": seat.uncertainty}
        for branch in branches for seat in branch.seats
        if seat.uncertainty is not None
    ]
    return {
        "title": "Glagolitic Pairings -- Pairings Ledger (Slice A)",
        "authorship": "Johnathan 'Qasparr' Monroe, ARR, All Rights "
                      "Reserved, Without Prejudice",
        "invocation": [
            "All Rights Reserved without Prejudice.",
            "Under the Authority of the Living Man, standing in his "
            "Reservation.",
        ],
        "license": "EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, "
                   "Billions Clause (SPDX: LicenseRef-EE-ARR-FR-1.2)",
        "date": "2026-12-22",
        "plate": "FOUNDER-PLATE-GLAGOLITIC-PAIRINGS.png",
        "lex_seat_plate_claim_not_verified_here": {
            "lex": LEX_VERSION,
            "glyphs": LEX_GLYPHS_PLATE_CLAIM,
            "glagolitic_glyphs": LEX_GLAGOLITIC_GLYPHS_PLATE_CLAIM,
            "note": "Plate claim carried as metadata; this engine "
                    "does not recount the Lex census.",
        },
        "definition_990_map": (
            "Pairing seated at branch/station level: 33 partner seats "
            "+ 3 Trinity stations. Every one of the 990 seats receives "
            "its station pairing reference (TRINITY-311/611/911), the "
            "eleven partner-seat ids seated at that station, and the "
            "flag lifted NOT-SEATED -> BOUNDARY-seated. No per-seat "
            "branch assignment is claimed or derived from any seat "
            "coordinate; partner_seat_reference_incidences (10890) "
            "are references, not seats (33 seated)."
        ),
        "status_doctrine": (
            "All 11 Glagolitic branches BOUNDARY, not BUILT: "
            "Glagolitic hundreds above 300 are less reliably attested; "
            "600/900 shown as decomposition, never faked as attested "
            "hundreds. Trinity 311 SEATED, 611/911 BOUNDARY. 55 other "
            "branches BUILT (plate claim, seated elsewhere); "
            "11 + 55 = 66 = C(12,2)."
        ),
        "seat_map_source": source,
        "counts": _jsonable(report),
        "uncertainties": uncertainties,
        "trinity": _jsonable([asdict(t) for t in trinity]),
        "branches": _jsonable([asdict(b) for b in branches]),
        "seat_map": _jsonable([asdict(s) for s in seat_map]),
    }


def export_ledger(path: Optional[Path] = None) -> Path:
    """Write pairings.json beside this module (or at the given path)."""
    if path is None:
        path = Path(__file__).resolve().parent / "pairings.json"
    path.write_text(
        json.dumps(ledger_document(), ensure_ascii=False, indent=2)
        + "\n",
        encoding="utf-8")
    return path


if __name__ == "__main__":
    # MECHANISM: running the module rebuilds, verifies fail-closed
    # against the house tables and the core ledger, exports
    # pairings.json, and prints the recount -- proof beside claim.
    _trinity, _branches, _seat_map, _source, _report = build_all()
    _path = export_ledger()
    print("93 -- Glagolitic Pairings, verified fail-closed.")
    for _t in _trinity:
        print(f"  Trinity {_t.station} {_t.verb}: {_t.glyphs} "
              f"{' '.join(_t.codepoints)} "
              f"{'+'.join(str(v) for v in _t.decomposition)} "
              f"{_t.status}")
    for _b in _branches:
        _forms = " / ".join(s.partner_form_plate for s in _b.seats)
        print(f"  {_b.branch_id} {_b.pairing_label}: {_forms} "
              f"[{_b.status}]")
    for _key in ("branches_total_C_12_2", "glagolitic_branches",
                 "other_branches_built_plate_claim", "partner_seats",
                 "pairing_seats_total", "branches_boundary",
                 "seats_mapped", "seats_flag_boundary_seated",
                 "partner_seat_reference_incidences"):
        print(f"  {_key}: {_report[_key]}")
    print(f"  seats_by_station: {_report['seats_by_station']}")
    print(f"  certainty_counts: {_report['certainty_counts']}")
    print(f"  seat_map_source: {_source}")
    print(f"  ledger exported: {_path}")
    print("93 -- Live, Love, and let Love, Live.")

# =============================================================================
# COLOPHON
# =============================================================================
# Generated at the desk 2026-12-22 from the Founder plate of the same
# day. Authorship attributed exclusively to Johnathan 'Qasparr' Monroe,
# ARR, All Rights Reserved, Without Prejudice. BOUNDARY seats,
# UNCERTAIN / DERIVED / ROMANIZATION-ONLY transcriptions, and the
# bounded definition of the 990 map are marked in place, never
# vanished, and revisable by the Founder's pen.
# Method of Science. Aim of Religion.
# 93 -- Live, Love, and let Love, Live.
# =============================================================================
