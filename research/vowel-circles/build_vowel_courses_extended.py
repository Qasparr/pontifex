#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "at the mouth of two witnesses... shall the matter be
# established" — Deuteronomy 19:15, the discipline of this house;
# and the founder's word for the road out: "if we need to go out
# further to find more try that?"
#
# BUILD_VOWEL_COURSES_EXTENDED.PY — THE VOWEL COURSES EXTENDED:
# the ladder of THE VOWEL CIRCLES (courses 6–13, vowel_circles.json,
# commit 7b683b4) carried outward under the founder's order of
# 2026-12-08 19:55 EST: "Now where are we currently with the
# Yellow-bricked paths on the vowel system and if we need to go out
# further to find more try that?"
#
# THIS BUILDER IS THE DATA SEAT of the extension: the counting law,
# the courses 14–31 (seated and GAP alike), the survey of the courts,
# and this layer's Forward Blob Ledger entries live here once, and
# the study (THE-VOWEL-COURSES-EXTENDED.md), the machine seat
# (vowel_courses_extended.json), the PDF builder and the Dial v4
# builder all strike from it. The original data seat
# (vowel_circles.json) is READ for the census cross-check and NEVER
# written; the ledger files are APPENDED (layers 14+ only, guarded,
# idempotent) under the Layer Law.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# VIII day of December, Dies Martis, Sol in 16° 57' Sagittarius
# (256° 57' ecliptical), Luna in 16° 58' Sagittarius (256° 58'
# ecliptical), Moon 10 / Day 12 of 28, Anno V:xii e.n. (2026 e.v.)
# — the face as computed from DE421 by the canonical mechanism
# (doctrine_date.py) for the commission instant, 2026-12-08
# 19:55 EST.
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
#
# MECHANISM: plain data + three strikes (JSON, MD, ledger append).
# Every seated course carries its seats in the carrier's own order
# with the order's ground named; every GAP course carries its
# coordinates — the near counts that do NOT seat it and why.
# DOCTRINE: a course number is a claim about a counting. Two
# carriers may reach the same number by different extension kinds —
# both print, neither blurs. A size nobody attests as a monophthong
# inventory prints GAP: empty, named, never filled by construction.
# Weights print NOT-SEATED unless a real vowel bank attests; none
# attests out here, and none is forced.
# =====================================================================

import csv
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ORIGINAL = HERE / "vowel_circles.json"
OUT_JSON = HERE / "vowel_courses_extended.json"
OUT_MD = HERE / "THE-VOWEL-COURSES-EXTENDED.md"
LEDGER_JSON = HERE / "forward-blob-ledger.json"
LEDGER_CSV = HERE / "forward-blob-ledger.csv"

FLAGPOLE = ("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, "
            "ARR, All Rights Reserved, Without Prejudice. Right of claim "
            "hereby reserved and coined under the authority of the "
            "Living Man.")
ARR_LINES = ("All Rights Reserved without Prejudice.\n"
             "Under the Authority of the Living Man, standing in his "
             "Reservation.")

DATE_FACE = ("VIII day of December, Dies Martis, Sol in 16° 57' "
             "Sagittarius (256° 57' ecliptical), Luna in 16° 58' "
             "Sagittarius (256° 58' ecliptical), Moon 10 / Day 12 of "
             "28, Anno V:xii e.n. (2026 e.v.)")

# ---------------------------------------------------------------------
# THE COUNTING LAW — printed before any course is seated (§II of the
# study). The ladder's existing law, extended in its own terms.
# ---------------------------------------------------------------------
COUNTING_LAW = [
    ("THE BASE LAW",
     "A course seats ORAL MONOPHTHONG QUALITIES and their seated "
     "extensions — nothing else. Diphthongs are never seated on any "
     "course: the one exception of record stands where it stood "
     "(course 13's ai and au, seated by the Sanskrit grammarians' "
     "own derivation as HYBRID seats), and it opens no door. Tone "
     "and stød are prosodies of the syllable, not vowel seats, and "
     "are never counted."),
    ("THE EXTENSION KINDS",
     "Beyond the qualities, a course may seat extensions of the "
     "kinds the ladder already knows, each printed on the course's "
     "face: LENGTH (courses 6, 10), QUALITY splits and pairings "
     "(courses 8, 12), the CENTRAL reduction seats (courses 11, "
     "12), HYBRID seats (course 9, 13) — and, new in the far "
     "country, NASALIZATION and PHONATION / REGISTER, seated only "
     "where the carrier's own attested analysis seats them as "
     "vowel phonemes."),
    ("A NUMBER IS A CLAIM ABOUT A COUNTING",
     "Two carriers may reach the same number by different extension "
     "kinds: both print, neither blurs. One carrier may hold two "
     "courses under two countings (German at 14 and 15; French at "
     "11 and 16): both print, the laws apart. A counting that parts "
     "between its own sources prints PARTED with the parting at its "
     "coordinate (course 26, as course 12 before it)."),
    ("THE COURTS COUNT DIFFERENTLY, AND THE DIFFERENCE PRINTS",
     "PHOIBLE 2.0 counts SEGMENTS as its sources list them — long, "
     "nasalized and phonation-marked vowels as segments, diphthongs "
     "entered as unitary segments where the source so enters them, "
     "and some donor collections (UZ) entering allophones beside "
     "phonemes. UPSID counts PHONEMES as Maddieson analysed them, "
     "with length, nasalization and phonation creating phonemes "
     "where the source analysis treats them as contrastive. WALS "
     "Chapter 2A counts QUALITIES only, length and nasalization "
     "ignored. A PHOIBLE segment total is never seated as a "
     "phoneme course; the courts' totals print in the survey (§IV) "
     "as coordinates, and courses seat only on a carrier's seat "
     "list or exact multiplication, attested in a fetched source."),
    ("GAPS",
     "A size no attested monophthong inventory lands on prints as "
     "a GAP course: empty, named, its coordinates printed — the "
     "near counts that fail to seat it, and why. A gap is a "
     "finding about the world's vowel systems, printed with the "
     "same care as a seat."),
    ("WEIGHTS",
     "NOT-SEATED unless a real vowel bank attests for the carrier. "
     "No letter-value bank weighs any inventory out here; the "
     "house's German essay weighed German words in foreign banks, "
     "a different office, and it is not borrowed for these seats."),
]

# ---------------------------------------------------------------------
# THE COURSES. Each: n, carrier (or GAP), law (the counting printed
# on its face), tier, verdict, verdict_note, order_ground, seats
# [(glyph, class, note)], mothers_unseated, extensions_summary,
# weight, witnesses (countings printed beside, never merged).
# GAP courses carry "gap_coordinates" instead of seats.
# ---------------------------------------------------------------------
S = lambda g, c, note: {"glyph": g, "class": c, "note": note}

COURSES = [
    {
        "n": 14,
        "carrier": "German",
        "law": "QUALITY — oral monophthong qualities, length folded "
               "into the tense/lax pairing; diphthongs separate; "
               "the reduction seats (ə, ɐ) in the penumbra.",
        "tier": "ATTESTED",
        "verdict": "VERIFIED",
        "verdict_note": "House record first: the Familia Coverage "
            "Deep Dive, claim P13 — German 14 VERIFIED ('seven "
            "tense/lax quality pairs = 14, schwa the reduction "
            "vowel, diphthongs separate; standard counts run 14–15'). "
            "The world's court corroborates at the ceiling: WALS "
            "Chapter 2A (Maddieson, 564-language sample) — 'Only one "
            "language in the sample, German, uses 14 vowel "
            "qualities': the maximum quality count attested anywhere "
            "in that sample, and unique. Course 14 is therefore not "
            "one rung among many: under the base law it is the "
            "highest course the world's tongues reach — everything "
            "above it is extension-kind country.",
        "order_ground": "The standard German chart order: quality "
            "pair by quality pair (front unrounded, front rounded, "
            "back), the tense seat before its lax partner.",
        "seats": [
            S("iː", "MOTHER", "tense close front; mother I in her long dress"),
            S("ɪ", "EXTENSION", "the lax of I — QUALITY extension"),
            S("yː", "EXTENSION", "tense close front rounded — I's rounded twin; no mother holds it"),
            S("ʏ", "EXTENSION", "the lax of yː"),
            S("eː", "MOTHER", "tense close-mid front; mother E in her long dress"),
            S("ɛ", "EXTENSION", "the opened partner of the E pair — in this counting ɛː folds here (see course 15)"),
            S("øː", "EXTENSION", "tense close-mid front rounded — E's rounded twin"),
            S("œ", "EXTENSION", "the lax of øː"),
            S("aː", "MOTHER", "tense open; mother A in her long dress"),
            S("a", "EXTENSION", "the short partner of the A pair"),
            S("oː", "MOTHER", "tense close-mid back; mother O in her long dress"),
            S("ɔ", "EXTENSION", "the lax of oː"),
            S("uː", "MOTHER", "tense close back; mother U in her long dress"),
            S("ʊ", "EXTENSION", "the lax of uː"),
        ],
        "mothers_unseated": "None — all five mothers hold seats.",
        "extensions_summary": "9 extensions, all QUALITY kind: the "
            "whole lax series (ɪ ʏ ɛ œ a ɔ ʊ) — German's doubling is "
            "by tenseness, which lands on quality, not on the clock "
            "— and the tense front-rounded pair (yː øː) the mothers "
            "do not hold. The reduction seats ə and ɐ stand in the "
            "penumbra by this counting, named, not seated (they "
            "enter at courses 16–17 under wider countings).",
        "weight": ("NOT-SEATED", "No German vowel bank attests; the "
            "house's German essay weighed German words in the Greek "
            "and Latin banks — a different office, not borrowed here."),
        "witnesses": [
            "Danish broad qualities also count 14 (the chart's broad "
            "qualities, length collapsed) — same number, a chart "
            "counting; printed here, seated nowhere twice.",
            "French, modern Parisian counting, also reaches 14 — by "
            "the NASALIZATION road (11 oral + 3 nasal, /ɑ/ and /œ̃/ "
            "merged away): a different law to the same number, "
            "printed at course 16's family where the nasal road is "
            "weighed entire.",
        ],
    },
    {
        "n": 15,
        "carrier": "German (the wider seat)",
        "law": "QUALITY × LENGTH where the long partner's quality "
               "splits — the standard counts' upper end (14–15, "
               "claim P13): /ɛː/ and /ɑː/ seated as their own "
               "qualities, not folded into their pairs.",
        "tier": "ATTESTED",
        "verdict": "VERIFIED",
        "verdict_note": "The fifteen pure vowels as listed in the "
            "standard descriptions (Willi 2004's list, fetched): "
            "ɪ iː ʏ yː ɛ ɛː eː œ øː a ɑː ʊ uː ɔ oː — the course-14 "
            "pairs with the two folded long seats unfolded. One "
            "tongue, two courses, two countings: the laws print "
            "apart and neither is corrected into the other.",
        "order_ground": "The standard chart order as at course 14, "
            "with the two split seats standing beside their pairs.",
        "seats": [
            S("iː", "MOTHER", "mother I, long"),
            S("ɪ", "EXTENSION", "lax of I"),
            S("yː", "EXTENSION", "front rounded tense"),
            S("ʏ", "EXTENSION", "lax of yː"),
            S("eː", "MOTHER", "mother E, long"),
            S("ɛ", "EXTENSION", "the opened E seat, short"),
            S("ɛː", "LENGTH", "the long of ɛ, seated as its own quality — folded at course 14, seated here"),
            S("øː", "EXTENSION", "front rounded tense"),
            S("œ", "EXTENSION", "lax of øː"),
            S("a", "MOTHER", "mother A, short"),
            S("ɑː", "LENGTH", "the long of A, backed — folded into the a-pair at course 14, seated here"),
            S("oː", "MOTHER", "mother O, long"),
            S("ɔ", "EXTENSION", "lax of oː"),
            S("uː", "MOTHER", "mother U, long"),
            S("ʊ", "EXTENSION", "lax of uː"),
        ],
        "mothers_unseated": "None.",
        "extensions_summary": "10 extensions: course 14's nine "
            "QUALITY seats, plus the two LENGTH-split seats (ɛː, "
            "ɑː) whose admission is this counting's whole difference "
            "from course 14 — printed, not smoothed.",
        "weight": ("NOT-SEATED", "As at course 14."),
        "witnesses": [
            "French reaches 15 in two courts — PHOIBLE inventory "
            "French (UZ 2182): 15 vowel segments of 36; UPSID's "
            "French likewise 15 vowel phonemes. The seat list behind "
            "those totals is not text-readable in the fetched "
            "record, so French-15 prints as a court total here and "
            "seats no course; French seats its own course at 16, "
            "where its list is entire.",
            "German + schwa alone counts 16 (15 + ə, ɐ still in the "
            "penumbra) — a counting printed at course 16 as witness; "
            "it seats no German course there because French's 16 is "
            "the fuller attested list.",
        ],
    },
    {
        "n": 16,
        "carrier": "French (the traditional seat)",
        "law": "NASALIZATION — the conservative reference-book "
               "inventory: 12 oral qualities + 4 nasal vowels; the "
               "nasals seated in the ring, not the penumbra (the "
               "inverse of course 11's convention, and the course's "
               "law states it).",
        "tier": "ATTESTED",
        "verdict": "VERIFIED",
        "verdict_note": "The reference books 'almost invariably give "
            "a 16-vowel inventory of twelve oral and four nasal "
            "vowels' (French phonology descriptions, fetched). The "
            "12 orals are course 11's eleven plus the conservative "
            "/ɑ/ — the seat modern Parisian speech has merged into "
            "/a/ — and the four nasals include /œ̃/, likewise merged "
            "in the modern city. This course seats the inventory the "
            "books carry, in the books' own terms; the modern "
            "countings print as witnesses.",
        "order_ground": "Course 11's own chart order for the orals, "
            "/ɑ/ seated beside /a/ (its minimal-pair partner), the "
            "reduction seat last of the orals as at course 11, then "
            "the nasal series in their oral partners' order.",
        "seats": [
            S("i", "MOTHER", "mother I"),
            S("y", "EXTENSION", "front rounded — I's rounded twin"),
            S("u", "MOTHER", "mother U"),
            S("e", "MOTHER", "mother E, close dress"),
            S("ø", "EXTENSION", "E's rounded twin"),
            S("o", "MOTHER", "mother O, close dress"),
            S("ɛ", "EXTENSION", "E's opened seat"),
            S("œ", "EXTENSION", "the opened twin of ø"),
            S("ɔ", "EXTENSION", "O's opened seat"),
            S("a", "MOTHER", "mother A"),
            S("ɑ", "EXTENSION", "the backed low seat — A's back twin; merged into /a/ in modern Parisian speech, seated in the conservative inventory"),
            S("ə", "CENTRAL", "the reduction seat — the ring's centre-echo, as at course 11"),
            S("ɛ̃", "NASALIZATION", "the nasal of ɛ"),
            S("œ̃", "NASALIZATION", "the nasal of œ — merged into /ɛ̃/ in modern northern speech, seated here"),
            S("ɑ̃", "NASALIZATION", "the nasal of ɑ"),
            S("ɔ̃", "NASALIZATION", "the nasal of ɔ"),
        ],
        "mothers_unseated": "None — all five mothers hold oral seats.",
        "extensions_summary": "11 extensions: the five QUALITY "
            "seats carried from course 11 (y ø ɛ œ ɔ), the backed "
            "ɑ, the CENTRAL ə, and this course's signature kind — "
            "NASALIZATION, four seats (ɛ̃ œ̃ ɑ̃ ɔ̃): the penumbra "
            "of course 11 brought into the ring under a law that "
            "says so.",
        "weight": ("NOT-SEATED", "No French letter-value bank weighs "
            "a phonemic ring, at 11 or at 16."),
        "witnesses": [
            "Modern Parisian counting: 14 (11 oral + 3 nasal; /ɑ/ "
            "merged, /œ̃/ merged) — verified from the fetched "
            "Parisian table (Collins & Mees 2013 chart); a "
            "schwa-excluded variant counts 13 (Kamiyama 2011) — "
            "the difference is exactly the /ə/ seat, printed.",
            "Maximal standard contrast: up to 13 oral (with /ɛː/) "
            "+ 4 nasal = 17 — printed at course 17 as witness.",
            "German's wider countings reach into this family's "
            "numbers too (16 with ə alone; 17 with ə and ɐ): one "
            "number, several laws — the counting law's §III case, "
            "printed at each course.",
        ],
    },
    {
        "n": 17,
        "carrier": "Swedish (the merged-short seat)",
        "law": "QUALITY × LENGTH — nine long seats and eight short: "
               "the short e/ɛ merger counting (Glottopedia's note: "
               "short e and ä often coincide — sett ~ sätt — 'which "
               "sometimes leads to the assumption that there are "
               "only eight short vowels').",
        "tier": "ATTESTED",
        "verdict": "VERIFIED",
        "verdict_note": "Both Swedish totals verify, and the joint "
            "between them is located exactly: 18 with the short e "
            "seat distinct (course 18), 17 where it merges into ɛ. "
            "The 17-course is not a lesser inventory; it is the "
            "same system under the merger analysis, and its seat "
            "list is the 18-list with that one fold — printed as a "
            "fold, not a disappearance.",
        "order_ground": "The Swedish chart's own pairing order "
            "(close to open), long seat before its short partner.",
        "seats": [
            S("iː", "MOTHER", "mother I, long"),
            S("ɪ", "EXTENSION", "short of I — the pair crosses quality, as Swedish pairs do"),
            S("yː", "EXTENSION", "front rounded long"),
            S("ʏ", "EXTENSION", "short of yː"),
            S("ʉː", "EXTENSION", "the long central rounded seat (compressed rounding) — no mother holds it"),
            S("ɵ", "EXTENSION", "short of ʉː — the only short central seat"),
            S("uː", "MOTHER", "mother U, long"),
            S("ʊ", "EXTENSION", "short of uː"),
            S("eː", "MOTHER", "mother E, long — its short partner is the folded seat of this counting"),
            S("øː", "EXTENSION", "front rounded long"),
            S("œ", "EXTENSION", "short of øː"),
            S("oː", "MOTHER", "mother O, long"),
            S("ɔ", "EXTENSION", "short of oː"),
            S("ɛː", "EXTENSION", "the long opened E seat"),
            S("ɛ", "EXTENSION", "short opened seat — carries the merged short e of this counting"),
            S("ɑː", "MOTHER", "mother A in her backed long dress (described mapping)"),
            S("a", "EXTENSION", "short of ɑː"),
        ],
        "mothers_unseated": "None (mother-mapping by nearest "
            "quality, DESCRIBED, as throughout the phonemic courses).",
        "extensions_summary": "12 extensions: the short series as "
            "QUALITY seats (Swedish long/short pairs differ in "
            "quality, so length here lands on quality — the course "
            "prints the kind as the system wears it), the front "
            "rounded series, and the central pair ʉː/ɵ. One seat "
            "fewer than course 18: the fold is the analysis, printed.",
        "weight": ("NOT-SEATED", "No Swedish vowel bank attests."),
        "witnesses": [
            "German's fullest standard counting also reaches 17: "
            "the 15 pure vowels + ə + ɐ, both reduction seats "
            "seated. A QUALITY road and a LENGTH road arriving at "
            "the same number by different kinds — printed, unblurred.",
            "French maximal contrast reaches 17 the NASALIZATION "
            "way (13 oral incl. /ɛː/ + 4 nasal).",
            "UPSID seats Korean at 17 vowel phonemes (court total; "
            "seat list not in hand) — printed as a coordinate.",
        ],
    },
    {
        "n": 18,
        "carrier": "Swedish",
        "law": "QUALITY × LENGTH — nine long and nine short vowel "
               "phonemes, diphthongs outside the count.",
        "tier": "ATTESTED",
        "verdict": "VERIFIED",
        "verdict_note": "'Making 18 vowel phonemes in most dialects' "
            "(Swedish phonology descriptions, fetched; chart from "
            "Engstrand 1990/1999). The pairings cross quality "
            "boundaries — ʉː pairs with ɵ, eː with e, ɑː with a — "
            "and the course prints the system's own pairings, not a "
            "tidied grid.",
        "order_ground": "The chart's pairing order, close to open, "
            "long before short within each pair.",
        "seats": [
            S("iː", "MOTHER", "mother I, long"),
            S("ɪ", "EXTENSION", "short partner of iː"),
            S("yː", "EXTENSION", "front rounded long"),
            S("ʏ", "EXTENSION", "short partner of yː"),
            S("ʉː", "EXTENSION", "long central rounded (compressed)"),
            S("ɵ", "EXTENSION", "short partner of ʉː"),
            S("uː", "MOTHER", "mother U, long"),
            S("ʊ", "EXTENSION", "short partner of uː"),
            S("eː", "MOTHER", "mother E, long"),
            S("e", "EXTENSION", "short partner of eː — the seat whose merger makes course 17"),
            S("øː", "EXTENSION", "front rounded long"),
            S("œ", "EXTENSION", "short partner of øː"),
            S("oː", "MOTHER", "mother O, long"),
            S("ɔ", "EXTENSION", "short partner of oː"),
            S("ɛː", "EXTENSION", "long opened seat"),
            S("ɛ", "EXTENSION", "short partner of ɛː"),
            S("ɑː", "MOTHER", "mother A, backed long dress (described)"),
            S("a", "EXTENSION", "short partner of ɑː"),
        ],
        "mothers_unseated": "None (described mapping, as at 17).",
        "extensions_summary": "13 extensions: the nine short "
            "partners (QUALITY seats born of the length pairing), "
            "the front-rounded series, and the central pair. "
            "Swedish's kind is the pair that will not sit still: "
            "length and quality move together, and the course "
            "prints both motions in the pairings.",
        "weight": ("NOT-SEATED", "No Swedish vowel bank attests."),
        "witnesses": [
            "CO-SEAT, printed entire — KHMER, 18 by a different "
            "law: Huffman's analysis seats 18 monophthongs (8 short "
            "+ 10 long) over some ten qualities. Khmer's register "
            "is NOT a live doubling: the old clear/breathy register "
            "transphonologised — when consonant voicing was lost, "
            "the distinction passed into the vowels as quality and "
            "diphthong seats, and the phonation itself then "
            "disappeared (the fetched record states it plainly). "
            "Khmer's 18 is therefore a QUALITY × LENGTH count whose "
            "qualities were born of register — the register kind "
            "wearing quality's dress, printed as such. Seats — "
            "short: i ɨ u e ə o a ɑ; long: iː ɨː uː eː əː oː ɛː ɔː "
            "aː ɑː (ɛː and ɔː long-only in this table; ɨ and ɑ the "
            "seats no mother holds; ə the central seat). UPSID "
            "codes Khmer at 18 vowel phonemes; a PHOIBLE segment "
            "list (21, incl. three diphthong segments) prints as a "
            "coordinate, not a course.",
            "Norwegian's traditional count is also 18 — printed at "
            "course 19, where the same tongue's fuller counting "
            "seats.",
        ],
    },
    {
        "n": 19,
        "carrier": "Norwegian (Urban East Norwegian)",
        "law": "QUALITY × LENGTH (the traditional nine pair-"
               "qualities, both lengths) + the CENTRAL reduction "
               "seat — 18 + ə = 19, the seat ə admitted as a "
               "phoneme though it occurs only unstressed.",
        "tier": "ATTESTED",
        "verdict": "VERIFIED",
        "verdict_note": "The joints verify one by one (Kristoffersen "
            "2000 and the fetched descriptions): traditionally 18 "
            "vowel phonemes — nine orthographic vowels each "
            "contrastively short or long; the chart as printed "
            "yields 17 because short æ stands parenthesised (its "
            "phonemic status unclear: [æ] and [æː] pattern as "
            "allophones of /ɛ, eː/ before the retroflex flap); with "
            "æ seated by the traditional counting and ə admitted, "
            "the count is 19. UPSID's index likewise seats "
            "Norwegian at 19 vowel phonemes — two roads to the "
            "same total, printed together.",
        "order_ground": "Kristoffersen's chart order, pair by pair, "
            "the æ pair seated (traditional counting), ə last — "
            "the reduction seat's place, as at courses 11 and 16.",
        "seats": [
            S("iː", "MOTHER", "mother I, long"),
            S("ɪ", "EXTENSION", "short partner"),
            S("yː", "EXTENSION", "front rounded long"),
            S("ʏ", "EXTENSION", "short partner"),
            S("ʉː", "EXTENSION", "central rounded long"),
            S("ʉ", "EXTENSION", "short partner — same symbol in Kristoffersen's dress"),
            S("uː", "MOTHER", "mother U, long"),
            S("ʊ", "EXTENSION", "short partner"),
            S("eː", "MOTHER", "mother E, long"),
            S("ɛ", "EXTENSION", "short partner"),
            S("øː", "EXTENSION", "front rounded long"),
            S("œ", "EXTENSION", "short partner"),
            S("oː", "MOTHER", "mother O, long"),
            S("ɔ", "EXTENSION", "short partner"),
            S("æː", "EXTENSION", "the long fronted low seat — before the retroflex flap it is /eː/'s allophone country; the traditional counting seats it"),
            S("æ", "EXTENSION", "short partner — parenthesised in Kristoffersen's chart, seated by the traditional counting; the parenthesis prints in this note, not in silence"),
            S("ɑː", "MOTHER", "mother A, backed long dress (described)"),
            S("ɑ", "EXTENSION", "short partner"),
            S("ə", "CENTRAL", "the reduction seat — unstressed only; an allophone of /ɛ/ in Kristoffersen's analysis, treated as a phoneme in the counting this course seats"),
        ],
        "mothers_unseated": "None (described mapping).",
        "extensions_summary": "14 extensions: nine short partners "
            "(QUALITY seats of the length pairing), the front-"
            "rounded and central series, the æ pair at its "
            "allophony coordinate, and the CENTRAL ə — the seat "
            "whose admission carries the course from 18 to 19.",
        "weight": ("NOT-SEATED", "No Norwegian vowel bank attests."),
        "witnesses": [
            "Vanvik's analysis, as coded in UPSID and carried in "
            "PHOIBLE (SPA 159 / UPSID 499), reaches 24 Norwegian "
            "vowel segments — the lowered long seats (o̞ː, ø̞ː, "
            "e̞) coded apart. A segment counting, printed at course "
            "24's witnesses; it seats no course here.",
            "UPSID seats Hindi-Urdu likewise at 19 vowel phonemes "
            "(court total; seat list not in hand).",
        ],
    },
    {
        "n": 20,
        "carrier": "GAP — no attested carrier seats",
        "tier": "GAP",
        "verdict": "GAP",
        "gap_coordinates": [
            "Danish narrow qualities: 'Modern Standard Danish has "
            "around 20 different vowel qualities' in narrow "
            "transcription (fetched) — a count of record, but its "
            "seat list (the r-coloured and lowered splits itemised) "
            "is not in the fetched record, and a course seats a "
            "list, not a headline.",
            "Mon (Mon-Khmer register): 10 qualities fetched (i u e "
            "ə o ɛ ɐ ɔ æ a) under two live registers — clear and "
            "breathy. The product reaches toward 20 but the fetched "
            "record carries exceptions (two qualities and the "
            "diphthongs first-register only, per the Huffman line "
            "in a partly garbled snippet), and a second study's "
            "9-quality count parts from the fetched 10 — the "
            "register product prints as a coordinate, not a seat "
            "list. The Mon register strike is queued in this "
            "layer's ledger.",
            "West ǃXoon (!Xóõ's western variety): a 20 total is "
            "stated (DoBeS 2008, via the fetched Taa record) but "
            "the series as listed there — plain, nasalised, "
            "epiglottalised, strident, glottalised, five qualities "
            "each — sum past the stated total; the parting prints, "
            "unresolved by the desk.",
        ],
        "weight": ("NOT-SEATED", "An empty course has no bank."),
    },
    {
        "n": 21,
        "carrier": "Zurich German (High Alemannic)",
        "law": "QUALITY × LENGTH — the monophthong inventory of "
               "Fleischer & Schmid (2006): 18 core seats + 3 "
               "marginal seats, the marginals printed as marginal "
               "on the course's face.",
        "tier": "ATTESTED",
        "verdict": "VERIFIED",
        "verdict_note": "Fleischer & Schmid (2006), 'Zurich "
            "German', JIPA 36(2) — the fetched table lists the core "
            "eighteen, with (ə), (ɛ), (œ) parenthesised as marginal; "
            "a secondary summary states the total outright: 21 "
            "monophthongs. The dialect outruns its standard: "
            "Standard German seats at 14–17 by counting, Zurich at "
            "21 — the far country's first Germanic seat beyond the "
            "standard tongues. A traditional near-close series "
            "(ɪ ɪː ʏ ʏː ʊ ʊː) is reported disappearing; it is NOT "
            "added — the course seats the 2006 table as published.",
        "order_ground": "The JIPA table's own order: quality by "
            "quality, short before long; the marginal seats last, "
            "in their parentheses.",
        "seats": [
            S("i", "MOTHER", "mother I, short"),
            S("iː", "EXTENSION", "long partner"),
            S("y", "EXTENSION", "front rounded short"),
            S("yː", "EXTENSION", "long partner"),
            S("u", "MOTHER", "mother U, short"),
            S("uː", "EXTENSION", "long partner"),
            S("e", "MOTHER", "mother E, short"),
            S("eː", "EXTENSION", "long partner"),
            S("ø", "EXTENSION", "front rounded short — core here, though its partner below is marginal: the asymmetry prints"),
            S("øː", "EXTENSION", "long partner"),
            S("o", "MOTHER", "mother O, short"),
            S("oː", "EXTENSION", "long partner"),
            S("ɛː", "EXTENSION", "the long opened seat — long-only in the core; its short partner stands marginal below"),
            S("œː", "EXTENSION", "the long opened rounded seat — long-only in the core"),
            S("æ", "EXTENSION", "the fronted low seat, short"),
            S("æː", "EXTENSION", "long partner"),
            S("ɒ", "EXTENSION", "the backed rounded low seat, short — no mother holds it"),
            S("ɒː", "EXTENSION", "long partner"),
            S("ə", "MARGINAL", "the reduction seat — marginal in the source table, parentheses printed"),
            S("ɛ", "MARGINAL", "short opened seat — marginal; its long partner ɛː stands core above"),
            S("œ", "MARGINAL", "short opened rounded seat — marginal; its long partner œː stands core above"),
        ],
        "mothers_unseated": "None.",
        "extensions_summary": "16 extensions: the long partners "
            "(LENGTH landing on quality, as in the Scandinavian "
            "courses), the front-rounded and fronted/backed low "
            "series (QUALITY), and three MARGINAL seats — a class "
            "the ladder meets here for the first time: attested, "
            "parenthesised by their own describers, seated with "
            "the parenthesis on.",
        "weight": ("NOT-SEATED", "No Alemannic vowel bank attests."),
        "witnesses": [
            "Danish morphophonemes count 21 (Basbøll: the 26 "
            "phonemes correspond to 21 morphophonemes, 11 short + "
            "10 long) — a different object from a phoneme "
            "inventory, printed as a witness and never blurred "
            "into this course's seats.",
            "Khmer's PHOIBLE segment list counts 21 incl. three "
            "diphthong segments — a segment coordinate (see course "
            "18's co-seat).",
        ],
    },
    {
        "n": 22,
        "carrier": "GAP — no attested carrier seats",
        "tier": "GAP",
        "verdict": "GAP",
        "gap_coordinates": [
            "The one 22 in the record is a mirror index's line for "
            "!Xu (Ju): 22 vowel phonemes. The PHOIBLE-coded UPSID "
            "count for the same tongue computes 46 vowel-class "
            "segments (length × nasalization × phonation, "
            "sequence-segments included) — the two do not "
            "corroborate one phoneme list, no seat list is in hand, "
            "and the mirror is flagged unreliable where it can be "
            "checked (its Ga line is impossible). The seat-list "
            "strike is queued in this layer's ledger.",
        ],
        "weight": ("NOT-SEATED", "An empty course has no bank."),
    },
    {
        "n": 23,
        "carrier": "GAP — no attested carrier seats",
        "tier": "GAP",
        "verdict": "GAP",
        "gap_coordinates": [
            "No court searched — PHOIBLE's computed tail, the "
            "UPSID index, the WALS quality sample, the language-"
            "specific literature on three benches — returns an "
            "attested monophthong count of 23 for any tongue. The "
            "survey's emptiest seat: printed empty, named, and "
            "left standing for a future attestation.",
        ],
        "weight": ("NOT-SEATED", "An empty course has no bank."),
    },
    {
        "n": 24,
        "carrier": "Sedang (North Bahnaric, Mon-Khmer)",
        "law": "PHONATION × NASALIZATION over 7 qualities — three "
               "full series (plain, nasalized, creaky) + the "
               "nasal-creaky series for three qualities only. No "
               "length: Sedang has no length distinction, unlike "
               "its Bahnaric neighbours — printed on the course's "
               "face.",
        "tier": "ATTESTED",
        "verdict": "VERIFIED",
        "verdict_note": "Smith (1975), the describer's own "
            "analysis, fetched entire: 'Sedang itself has 24 pure "
            "vowels: 7 vowel qualities, all of which may be plain, "
            "nasalized, and creaky, and three of which /i a o/ may "
            "be both nasal and creaky.' The famous '55 vowels of "
            "Sedang' is REFUTED as stated in §IV: 55 is the UPSID "
            "total segment count (consonants + vowels) of the same "
            "tongue, and the 33–55 range in the literature counts "
            "diphthongs in. The monophthong seat is 24, and it is "
            "the largest single clean multiplication on the ladder.",
        "order_ground": "Series by series (plain, nasalized, "
            "creaky, nasal-creaky); within each series the quality "
            "chart's reading order (high to low, front before "
            "back). The arrangement is the desk's (DERIVED); the "
            "membership and the multiplication are Smith's "
            "(ATTESTED).",
        "seats": [
            S("i", "MOTHER", "plain series — mother I"),
            S("u", "MOTHER", "plain — mother U"),
            S("e", "MOTHER", "plain — mother E"),
            S("o", "MOTHER", "plain — mother O"),
            S("ɛ", "EXTENSION", "plain — the opened E seat"),
            S("ɔ", "EXTENSION", "plain — the opened O seat"),
            S("a", "MOTHER", "plain — mother A"),
            S("ĩ", "NASALIZATION", "nasalized series — I"),
            S("ũ", "NASALIZATION", "nasalized — U"),
            S("ẽ", "NASALIZATION", "nasalized — E"),
            S("õ", "NASALIZATION", "nasalized — O"),
            S("ɛ̃", "NASALIZATION", "nasalized — ɛ"),
            S("ɔ̃", "NASALIZATION", "nasalized — ɔ"),
            S("ã", "NASALIZATION", "nasalized — A"),
            S("ḭ", "PHONATION", "creaky (laryngealized) series — I"),
            S("ṵ", "PHONATION", "creaky — U"),
            S("ḛ", "PHONATION", "creaky — E"),
            S("o̰", "PHONATION", "creaky — O"),
            S("ɛ̰", "PHONATION", "creaky — ɛ"),
            S("ɔ̰", "PHONATION", "creaky — ɔ"),
            S("a̰", "PHONATION", "creaky — A"),
            S("ḭ̃", "PHONATION", "nasal-creaky — I: one of the three qualities (/i a o/) that carry both marks"),
            S("ã̰", "PHONATION", "nasal-creaky — A"),
            S("õ̰", "PHONATION", "nasal-creaky — O"),
        ],
        "mothers_unseated": "None — all five mothers hold plain "
            "seats, and each is then multiplied by the series.",
        "extensions_summary": "17 extensions in two kinds over the "
            "7 plain qualities: NASALIZATION (the full second "
            "series, 7) and PHONATION (the creaky series, 7, plus "
            "the partial nasal-creaky series, 3 — a series that "
            "stops at three qualities, printed as partial). The "
            "ladder's first PHONATION course: the voice itself, "
            "not the vowel's shape or length, is what multiplies.",
        "weight": ("NOT-SEATED", "No Sedang vowel bank attests."),
        "witnesses": [
            "UPSID's own coding of this same tongue seats only 14 "
            "vowel phonemes (7 plain + 7 creaky): Smith reports "
            "the nasalized vowels as highly restricted (after /h, "
            "ʔ/ only), so the court does not enter them as "
            "independent phonemes (Frankfurt UPSID comment, "
            "fetched). One tongue, 14 in the court's coding and "
            "24 in its describer's analysis — both print; the "
            "course seats the describer's monophthong list entire, "
            "and the parting stands here, not smoothed.",
            "UPSID's index seats Lak at 24 vowel phonemes, and "
            "Irish and Nyah Kur likewise (court totals; seat "
            "lists not in hand).",
            "Norwegian under Vanvik's coding reaches 24 segments "
            "(see course 19) — a segment counting, coordinate only.",
        ],
    },
    {
        "n": 25,
        "carrier": "GAP — no attested carrier seats",
        "tier": "GAP",
        "verdict": "GAP",
        "gap_coordinates": [
            "Basbøll (2005:50) counts 25 Danish 'full vowels' — "
            "but that is course 26's inventory under full-vowel "
            "bookkeeping (the two central seats held outside), "
            "not a second inventory of 25. It stands in course "
            "26's parting, at its coordinate; no tongue attests a "
            "distinct 25 here.",
        ],
        "weight": ("NOT-SEATED", "An empty course has no bank."),
    },
    {
        "n": 26,
        "carrier": "Danish (Modern Standard Danish)",
        "law": "QUALITY × LENGTH over the full chart — 14 short + "
               "12 long phonemes (the chart of Grønnum 1998 as the "
               "descriptions print it), the two central seats "
               "inside the short count; stød NOT counted (a "
               "syllable prosody, not a vowel seat).",
        "tier": "PARTED",
        "verdict": "PARTED",
        "verdict_note": "The inventory is one; its totals part "
            "three ways, and the parting is located exactly — in "
            "the two central seats' bookkeeping and one short "
            "corner. Basbøll counts 25 'full vowels' with ə and ɐ "
            "held outside (his total, centrals in, is 27). The "
            "chart article counts 26 (14 short + 12 long, "
            "centrals inside the shorts). Grønnum's headline "
            "counts 27 (12 long + 13 short + the two centrals "
            "booked as a third class). Membership below is printed "
            "by the fetched chart grid entire; the three totals "
            "stand beside it, unsmoothed — the RP-12 treatment, one "
            "course, verdict PARTED. With stød distinguished, 30 "
            "vowel distinctions arise in stressed syllables — "
            "printed as a coordinate only: stød sits on the "
            "syllable rhyme (Basbøll: a 'laryngeal syllable rhyme "
            "prosody'), and this ladder seats vowels.",
        "order_ground": "The fetched chart's reading order: row by "
            "row (close, close-mid, open-mid, open), within a row "
            "front unrounded, front rounded, central, back; short "
            "before long within each cell.",
        "seats": [
            S("i", "MOTHER", "close front unrounded, short — mother I"),
            S("iː", "EXTENSION", "long partner"),
            S("y", "EXTENSION", "close front rounded, short"),
            S("yː", "EXTENSION", "long partner"),
            S("u", "MOTHER", "close back, short — mother U"),
            S("uː", "EXTENSION", "long partner"),
            S("e", "MOTHER", "close-mid front, short — mother E"),
            S("eː", "EXTENSION", "long partner"),
            S("ø", "EXTENSION", "close-mid front rounded, short"),
            S("øː", "EXTENSION", "long partner"),
            S("ə", "CENTRAL", "close-mid central — unstressed only; one of the two seats whose bookkeeping parts the totals"),
            S("o", "MOTHER", "close-mid back, short — mother O"),
            S("oː", "EXTENSION", "long partner"),
            S("ɛ", "EXTENSION", "open-mid front, short"),
            S("ɛː", "EXTENSION", "long partner"),
            S("œ", "EXTENSION", "open-mid front rounded, short"),
            S("œː", "EXTENSION", "long partner"),
            S("ɐ", "CENTRAL", "open-mid central — unstressed only; the second bookkeeping seat"),
            S("ɔ", "EXTENSION", "open-mid back, short"),
            S("ɔː", "EXTENSION", "long partner"),
            S("a", "MOTHER", "open front, short — mother A"),
            S("aː", "EXTENSION", "long partner"),
            S("ɑ", "EXTENSION", "open central, short — the backed A seat"),
            S("ɑː", "EXTENSION", "long partner"),
            S("ɒ", "EXTENSION", "open back rounded, short — the corner where the countings also part"),
            S("ɒː", "EXTENSION", "long partner"),
        ],
        "mothers_unseated": "None (described mapping).",
        "extensions_summary": "21 extensions: twelve long partners "
            "(LENGTH landing on quality, the Scandinavian manner), "
            "the front-rounded series, the backed and rounded low "
            "seats (QUALITY), and the two CENTRAL seats whose "
            "bookkeeping is the course's parting. Danish is the "
            "quality-richest system on the ladder — some 20 narrow "
            "qualities stand behind this grid (see course 20's "
            "gap) — and the course prints the grid, not the "
            "narrow cloud.",
        "weight": ("NOT-SEATED", "No Danish vowel bank attests."),
        "witnesses": [
            "PHOIBLE's Danish (UZ 2167, Grønnum 1998) counts 49 "
            "vowel-class segments of 69 — diphthongs and narrow "
            "variants entered as segments by an allophone-"
            "inclusive donor. A segment ceiling coordinate (§IV), "
            "never a monophthong course.",
            "The 'more vowel phonemes than any other European "
            "language' superlative: UNVERIFIED in that form in any "
            "fetched source — the record supports 'a very large "
            "number among the world's languages' and the counts "
            "above; the superlative prints as not-seated.",
        ],
    },
    {
        "n": 27,
        "carrier": "GAP — no attested carrier seats",
        "tier": "GAP",
        "verdict": "GAP",
        "gap_coordinates": [
            "Grønnum's headline 27 (12 long + 13 short + 2 "
            "central) is course 26's inventory with the central "
            "pair booked on top of the short count — the same "
            "seats under the third bookkeeping. It stands in "
            "course 26's parting; no distinct 27-inventory attests.",
        ],
        "weight": ("NOT-SEATED", "An empty course has no bank."),
    },
    {
        "n": 28,
        "carrier": "GAP — no attested carrier seats",
        "tier": "GAP",
        "verdict": "GAP",
        "gap_coordinates": [
            "UPSID, as coded in PHOIBLE, computes 28 vowel-class "
            "segments for Kashmiri (qualities × length × "
            "nasalization) — a segment-coded total whose phoneme "
            "seat list is not in the fetched record. The "
            "seat-list strike is queued in this layer's ledger; "
            "the course stands empty until it lands.",
        ],
        "weight": ("NOT-SEATED", "An empty course has no bank."),
    },
    {
        "n": 29,
        "carrier": "GAP — no attested carrier seats",
        "tier": "GAP",
        "verdict": "GAP",
        "gap_coordinates": [
            "PHOIBLE's Swiss German (UZ 2185) counts 29 vowel-"
            "class segments — from an allophone-inclusive donor, "
            "diphthongs entered as unitary segments. Zurich's "
            "monophthong inventory seats at course 21; the 29 is "
            "a segment coordinate, and no monophthong analysis "
            "attests 29 for any tongue in the record.",
        ],
        "weight": ("NOT-SEATED", "An empty course has no bank."),
    },
    {
        "n": 30,
        "carrier": "Jalapa Mazatec",
        "law": "PHONATION × NASALIZATION, the full product — 5 "
               "qualities × 3 phonations (modal, breathy, creaky) "
               "× 2 nasalization states (oral, nasal) = 30. "
               "Length and tone stand outside the count (the "
               "tongue has both; neither is a vowel seat here).",
        "tier": "ATTESTED",
        "verdict": "VERIFIED",
        "verdict_note": "Silverman, Blankenship, Kirk & Ladefoged "
            "(1995), Phonetic Structures in Jalapa Mazatec, as the "
            "fetched record prints it: 'five primary vowels /i æ a "
            "o u/; three phonation types: modal, breathy, creaky; "
            "all combinations may also occur with nasalization, "
            "resulting in a total of 30 discrete qualities.' The "
            "ladder's only full Cartesian product — every cell of "
            "the multiplication attested, no partial series. (The "
            "neighbour variety, Chiquihuitlán Mazatec, runs a "
            "different system — 6 qualities, no such phonation "
            "analysis — and is not merged into this seat.)",
        "order_ground": "Series by series as the describers' table "
            "prints them (modal oral, modal nasal, breathy oral, "
            "breathy nasal, creaky oral, creaky nasal); the five "
            "qualities in the system's own order within each series.",
        "seats": [
            S("i", "MOTHER", "modal oral — mother I"),
            S("æ", "EXTENSION", "modal oral — the fronted low seat; no mother holds it"),
            S("a", "MOTHER", "modal oral — mother A"),
            S("o", "MOTHER", "modal oral — mother O"),
            S("u", "MOTHER", "modal oral — mother U"),
            S("ĩ", "NASALIZATION", "modal nasal — I"),
            S("æ̃", "NASALIZATION", "modal nasal — æ"),
            S("ã", "NASALIZATION", "modal nasal — A"),
            S("õ", "NASALIZATION", "modal nasal — O"),
            S("ũ", "NASALIZATION", "modal nasal — U"),
            S("i̤", "PHONATION", "breathy oral — I"),
            S("æ̤", "PHONATION", "breathy oral — æ"),
            S("a̤", "PHONATION", "breathy oral — A"),
            S("o̤", "PHONATION", "breathy oral — O"),
            S("ṳ", "PHONATION", "breathy oral — U"),
            S("ĩ̤", "PHONATION", "breathy nasal — I (phonation × nasalization)"),
            S("æ̤̃", "PHONATION", "breathy nasal — æ"),
            S("ã̤", "PHONATION", "breathy nasal — A"),
            S("õ̤", "PHONATION", "breathy nasal — O"),
            S("ṳ̃", "PHONATION", "breathy nasal — U"),
            S("ḭ", "PHONATION", "creaky oral — I"),
            S("æ̰", "PHONATION", "creaky oral — æ"),
            S("a̰", "PHONATION", "creaky oral — A"),
            S("o̰", "PHONATION", "creaky oral — O"),
            S("ṵ", "PHONATION", "creaky oral — U"),
            S("ḭ̃", "PHONATION", "creaky nasal — I"),
            S("æ̰̃", "PHONATION", "creaky nasal — æ"),
            S("ã̰", "PHONATION", "creaky nasal — A"),
            S("õ̰", "PHONATION", "creaky nasal — O"),
            S("ṵ̃", "PHONATION", "creaky nasal — U"),
        ],
        "mothers_unseated": "E — Mazatec holds no e-quality: the "
            "front series runs i and æ, and æ is its own seat, not "
            "mother E in a low dress. The mother stands at the "
            "heart unvoiced by this carrier — printed, not smoothed.",
        "extensions_summary": "25 extensions in two kinds, fully "
            "crossed: PHONATION (the breathy and creaky series, 10 "
            "oral seats) and NASALIZATION (the nasal series, 5), "
            "and their product (the 10 phonated-nasal seats). "
            "Against Sedang's partial grid at 24, Mazatec's grid "
            "has no missing cell — the difference between the two "
            "phonation courses is itself printed in their shapes.",
        "weight": ("NOT-SEATED", "No Mazatec vowel bank attests."),
        "witnesses": [
            "Dan (Mande): PHOIBLE's PH inventory computes 40 "
            "vowel-class segments (oral/nasal × length, tones "
            "apart) — a larger multiplied total whose seat list "
            "is not in the fetched record; printed as a survey "
            "coordinate (§IV) and queued as a seat-list strike, "
            "not seated as a course.",
        ],
    },
    {
        "n": 31,
        "carrier": "!Xóõ (Taa — East ǃXoon)",
        "law": "PHONATION, a partial grid, + NASALIZATION of the "
               "plain series only — Traill's count: 26 vowel "
               "phonemes before nasalization and length, + the 5 "
               "nasalized plain vowels = at least 31. Long vowels "
               "are sequences in Traill's analysis, not seats — "
               "printed on the course's face.",
        "tier": "ATTESTED",
        "verdict": "VERIFIED",
        "verdict_note": "Traill (1985, 1994) on East ǃXoon, as the "
            "fetched record prints it: five qualities /i e a o u/ "
            "under a phonation grid that is NOT a clean product — "
            "plain, murmured and glottalised for the base set; "
            "pharyngealised and strident seats only for /a o u/; "
            "the combined seats partial — 'yielding 26 vowels not "
            "counting nasalization or length'; and 'all plain "
            "vowels may be nasalized; no other phonation may be "
            "nasalized' as a single vowel, whence 'Taa has at "
            "least 31 vowels'. The count is a FLOOR and prints as "
            "one: the course seats the 31 attested seats, and the "
            "'at least' stands on its face. The ladder's highest "
            "seated course.",
        "order_ground": "Series by series as Traill's grid is "
            "described in the fetched record (plain, murmured, "
            "glottalised, pharyngealised, strident, the combined "
            "series, nasalised plain); the qualities in the "
            "system's order (i e a o u) within each series. The "
            "arrangement and the strident seats' diacritic dress "
            "are the desk's (DERIVED); the membership, the "
            "restrictions, and the totals are Traill's (ATTESTED).",
        "seats": [
            S("i", "MOTHER", "plain — mother I"),
            S("e", "MOTHER", "plain — mother E"),
            S("a", "MOTHER", "plain — mother A"),
            S("o", "MOTHER", "plain — mother O"),
            S("u", "MOTHER", "plain — mother U"),
            S("i̤", "PHONATION", "murmured (breathy) — I"),
            S("e̤", "PHONATION", "murmured — E"),
            S("a̤", "PHONATION", "murmured — A"),
            S("o̤", "PHONATION", "murmured — O"),
            S("ṳ", "PHONATION", "murmured — U"),
            S("ḭ", "PHONATION", "glottalised (creaky) — I"),
            S("ḛ", "PHONATION", "glottalised — E"),
            S("a̰", "PHONATION", "glottalised — A"),
            S("o̰", "PHONATION", "glottalised — O"),
            S("ṵ", "PHONATION", "glottalised — U"),
            S("aˤ", "PHONATION", "pharyngealised — A: the back/low qualities only (a o u) carry this series"),
            S("oˤ", "PHONATION", "pharyngealised — O"),
            S("uˤ", "PHONATION", "pharyngealised — U"),
            S("a̤ˤ", "PHONATION", "strident (sphincteric — pharyngealised murmur in Traill's analysis) — A; dress DERIVED, seat ATTESTED"),
            S("o̤ˤ", "PHONATION", "strident — O"),
            S("ṳˤ", "PHONATION", "strident — U"),
            S("a̰̤", "PHONATION", "glottalised + murmured — A: the combined seats open only off the high qualities"),
            S("o̰̤", "PHONATION", "glottalised + murmured — O"),
            S("ṵ̤", "PHONATION", "glottalised + murmured — U"),
            S("a̰ˤ", "PHONATION", "glottalised + strident — A: only two seats in this series (a, u)"),
            S("ṵˤ", "PHONATION", "glottalised + strident — U"),
            S("ĩ", "NASALIZATION", "nasalised plain — I: the plain series alone nasalises"),
            S("ẽ", "NASALIZATION", "nasalised plain — E"),
            S("ã", "NASALIZATION", "nasalised plain — A"),
            S("õ", "NASALIZATION", "nasalised plain — O"),
            S("ũ", "NASALIZATION", "nasalised plain — U"),
        ],
        "mothers_unseated": "None — the five plain seats are the "
            "mothers entire, and the whole grid grows from them.",
        "extensions_summary": "26 extensions, all PHONATION-born "
            "save the last series: murmured (5), glottalised (5), "
            "pharyngealised (3 — a, o, u only), strident (3), the "
            "combined glottalised series (3 + 2), and NASALIZATION "
            "confined to the plain series (5). Where Mazatec's "
            "grid is a full product, !Xóõ's is a coastline — seats "
            "exist where the mouth allows them, and the missing "
            "cells (no pharyngealised /i/, no nasalised murmured "
            "vowel) are part of the attested shape, printed in "
            "the notes rather than filled.",
        "weight": ("NOT-SEATED", "No !Xóõ vowel bank attests."),
        "witnesses": [
            "The same tongue under other analyses: 28 vowels "
            "(Traill 2009 line, as the record books print it) and "
            "46 vowel-class segments in the UPSID coding carried "
            "by PHOIBLE (sequences and phonation products coded "
            "as segments) — three totals for one tongue, each "
            "under its own law, printed apart. The course seats "
            "Traill's phonemic 31.",
            "West ǃXoon's stated 20 stands at course 20's gap, "
            "its listing's parting printed there.",
        ],
    },
]

# ---------------------------------------------------------------------
# THIS LAYER'S FORWARD BLOB LEDGER ENTRIES (the Layer Law).
# (layer, blob, tongue, seat it would take, status) — all QUEUED.
# The course-9 census blob of the original ledger is NOT touched.
# ---------------------------------------------------------------------
NEW_BLOBS = [
    (14, "Goethe — Faust", "German",
     "dramatic corpus seat of the 14-course's own tongue", "QUEUED"),
    (14, "The Luther Bible (1545)", "German",
     "scripture audit seat", "QUEUED"),
    (14, "Grimm — Deutsches Wörterbuch", "German",
     "the lexicon seat of the tongue itself", "QUEUED"),
    (15, "The Nibelungenlied", "Middle High German",
     "epic corpus seat at the wider German counting's ancestor coordinate", "QUEUED"),
    (16, "Rabelais — Gargantua et Pantagruel", "French",
     "prose corpus seat of the conservative inventory's own century", "QUEUED"),
    (16, "Baudelaire — Les Fleurs du mal", "French",
     "poet corpus seat", "QUEUED"),
    (17, "Strindberg — Röda rummet", "Swedish",
     "prose corpus seat at the merger counting's coordinate", "QUEUED"),
    (18, "The Gustav Vasa Bible (1541)", "Swedish",
     "scripture audit seat", "QUEUED"),
    (18, "Selma Lagerlöf — Nils Holgerssons underbara resa", "Swedish",
     "corpus seat of the 18-course's own tongue", "QUEUED"),
    (18, "The Reamker", "Khmer",
     "epic corpus seat of the co-seat carrier", "QUEUED"),
    (18, "The Angkor inscriptions", "Old Khmer",
     "the co-seat tongue's oldest written corpus", "QUEUED"),
    (19, "Ibsen — Et dukkehjem", "Norwegian",
     "drama corpus seat", "QUEUED"),
    (19, "Hamsun — Sult", "Norwegian",
     "prose corpus seat", "QUEUED"),
    (20, "The Mon register strike", "Mon",
     "seat-list strike — the register product's exceptions itemised, the 9-vs-10 quality parting weighed", "QUEUED"),
    (20, "Grønnum's Danish narrow-quality list", "Danish",
     "seat-list strike — the ~20 narrow qualities itemised in the describer's own order", "QUEUED"),
    (21, "The Schweizerisches Idiotikon", "Swiss German",
     "the lexicon seat of the Alemannic tongues", "QUEUED"),
    (21, "Gotthelf — Uli der Knecht", "Bernese German",
     "dialect prose corpus seat (Bernese dress, the coordinate printed)", "QUEUED"),
    (22, "The !Xu seat-list strike", "Ju (!Xu)",
     "seat-list strike — the UPSID phoneme list in the describers' own order, the 22-vs-46 parting weighed", "QUEUED"),
    (23, "The empty seat — a survey extension", "unattested",
     "survey seat — any attested monophthong 23, in any court, takes this course", "QUEUED"),
    (24, "Smith — Sedang Grammar (1979)", "Sedang",
     "the grammar corpus of the 24-course's own tongue, by its describer", "QUEUED"),
    (24, "The Sedang Dictionary (SIL)", "Sedang",
     "lexicon seat", "QUEUED"),
    (26, "Andersen — Eventyr", "Danish",
     "corpus seat of the parted tongue", "QUEUED"),
    (26, "Kierkegaard — Enten–Eller", "Danish",
     "prose corpus seat", "QUEUED"),
    (26, "Basbøll — The Phonology of Danish", "Danish",
     "the grammar seat of the parted tongue itself — the 25/26/27 bookkeeping weighed entire", "QUEUED"),
    (28, "The Kashmiri seat-list strike", "Kashmiri",
     "seat-list strike — the UPSID 28 as a phoneme list in the describers' own order", "QUEUED"),
    (29, "The Swiss German segment audit", "Swiss German",
     "segment audit seat — PHOIBLE UZ 2185's 29 parted into monophthongs, diphthongs, allophones", "QUEUED"),
    (30, "Silverman et al. — Phonetic Structures in Jalapa Mazatec (1995)", "Jalapa Mazatec",
     "the describers' corpus seat of the 30-course's own tongue", "QUEUED"),
    (30, "The Jalapa Mazatec oral narrative corpus", "Jalapa Mazatec",
     "oral corpus seat — no written corpus of record", "QUEUED"),
    (31, "Traill — A !Xóõ Dictionary", "!Xóõ (Taa)",
     "the lexicon seat of the highest course's own tongue, by its describer", "QUEUED"),
    (31, "The East ǃXoon oral corpus", "!Xóõ (Taa)",
     "oral corpus seat — no written corpus of record", "QUEUED"),
    (31, "The Dan seat-list strike", "Dan (Mande)",
     "seat-list strike — PHOIBLE PH's 40 vowel segments as a phoneme list; if its monophthongs seat, courses above 31 open", "QUEUED"),
    (31, "The Dinka phonation seat-list strike", "Dinka (Luanyjang)",
     "seat-list strike — the breathy/creaky × length series (PHOIBLE PH/UZ 39) as a phoneme list", "QUEUED"),
]


def census_crosscheck():
    """READ the original seat; never write it. The Familia 66-branch
    distribution of record (claims A1/A4): the spoken distribution
    tops at 10 — no branch exceeds 13 under the census's own
    counting, and the per-tongue cells stand NOT-SEATED (A9)."""
    data = json.loads(ORIGINAL.read_text(encoding="utf-8"))
    return data


def strike_json():
    out = {
        "title": "THE VOWEL COURSES EXTENDED — courses 14–31 beyond "
                 "the Vowel Circles, around the Cleopatra 5",
        "commissioned": "2026-12-08 19:55 EST (founder's order: go "
                        "out further)",
        "extends": "vowel_circles.json (courses 6–13) — read, "
                   "never re-derived, never rewritten",
        "counting_law": [{"head": h, "text": t}
                         for h, t in COUNTING_LAW],
        "courses": COURSES,
        "highest_seated_course": max(
            c["n"] for c in COURSES if c["verdict"] != "GAP"),
        "gap_courses": [c["n"] for c in COURSES
                        if c["verdict"] == "GAP"],
    }
    OUT_JSON.write_text(json.dumps(out, ensure_ascii=False, indent=2),
                        encoding="utf-8")
    return out


def append_ledger():
    """Append layers 14+ to the Forward Blob Ledger (JSON + CSV),
    guarded: a layer already present is left exactly as it stands
    (the course-9 census blob among them)."""
    led = json.loads(LEDGER_JSON.read_text(encoding="utf-8"))
    have = {layer["layer"] for layer in led["layers"]}
    by_layer = {}
    for (n, blob, tongue, seat, status) in NEW_BLOBS:
        by_layer.setdefault(n, []).append(
            {"blob": blob, "tongue": tongue, "seat": seat,
             "status": status})
    added = []
    for n in sorted(by_layer):
        if n in have:
            continue
        led["layers"].append({"layer": n, "blobs": by_layer[n]})
        added.append(n)
    led["layers"].sort(key=lambda L: L["layer"])
    LEDGER_JSON.write_text(json.dumps(led, ensure_ascii=False,
                                      indent=2), encoding="utf-8")
    rows = list(csv.reader(LEDGER_CSV.open(encoding="utf-8")))
    have_csv = {int(r[0]) for r in rows[1:] if r and r[0].isdigit()}
    with LEDGER_CSV.open("a", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        for (n, blob, tongue, seat, status) in NEW_BLOBS:
            if n not in have_csv:
                w.writerow([n, blob, tongue, seat, status])
    return added


ROMAN = {14: "V", 15: "VI", 16: "VII", 17: "VIII", 18: "IX",
         19: "X", 20: "XI", 21: "XII", 22: "XIII", 23: "XIV",
         24: "XV", 25: "XVI", 26: "XVII", 27: "XVIII", 28: "XIX",
         29: "XX", 30: "XXI", 31: "XXII"}


def course_md(c):
    lines = []
    if c["verdict"] == "GAP":
        lines.append(f"## {ROMAN[c['n']]}. Course {c['n']} — GAP  "
                     f"[no attested carrier]")
        lines.append("")
        lines.append("**The course stands empty.** Under the "
                     "counting law (§II) no attested monophthong "
                     "inventory seats here. Its coordinates:")
        lines.append("")
        for coord in c["gap_coordinates"]:
            lines.append(f"- {coord}")
        lines.append("")
        lines.append(f"**Weight — {c['weight'][0]}.** "
                     f"{c['weight'][1]}")
        lines.append("")
        return lines
    lines.append(f"## {ROMAN[c['n']]}. Course {c['n']} — "
                 f"{c['carrier']}  [{c['tier']} · {c['verdict']}]")
    lines.append("")
    lines.append(f"**The course's law.** {c['law']}")
    lines.append("")
    lines.append(f"**Verdict ground.** {c['verdict_note']}")
    lines.append("")
    lines.append(f"**Order and its ground.** {c['order_ground']}")
    lines.append("")
    lines.append("| Seat | Vowel | Class | Note |")
    lines.append("|---|---|---|---|")
    for i, s in enumerate(c["seats"], 1):
        lines.append(f"| {i} | {s['glyph']} | {s['class']} | "
                     f"{s['note']} |")
    lines.append("")
    lines.append(f"**Mothers unseated in this course.** "
                 f"{c['mothers_unseated']}")
    lines.append("")
    lines.append(f"**Extensions.** {c['extensions_summary']}")
    lines.append("")
    lines.append(f"**Weight — {c['weight'][0]}.** {c['weight'][1]}")
    lines.append("")
    if c.get("witnesses"):
        lines.append("**Witnesses, printed beside, never merged.**")
        lines.append("")
        for w in c["witnesses"]:
            lines.append(f"- {w}")
        lines.append("")
    return lines


def strike_md():
    L = []
    L.append("![The Doctrine's Logo](~/workspace/templates/"
             "doctrine-logo.png)")
    L.append("")
    L.append("# THE VOWEL COURSES EXTENDED")
    L.append("## Courses 14–31 Beyond the Ladder — the Far Country "
             "of Vowel Systems, Circling the Cleopatra 5 — a MAGVS "
             "Teacher's Revision")
    L.append("")
    L.append("*Subtitle:* A Scientific Illuminist treatment of the "
             "vowel ladder's outward road — the attested systems "
             "beyond Sanskrit's thirteen, the counting law that "
             "seats them, the gaps that stand empty between them, "
             "and each new layer's Forward Blob Ledger.")
    L.append("")
    L.append("Authorship attributed exclusively to Johnathan "
             "'Qasparr' Monroe\n(Greek, -ARR, All Rights Reserved, "
             "Without Prejudice)")
    L.append(DATE_FACE + " — the face as computed from DE421 by "
             "the canonical mechanism (doctrine_date.py) for the "
             "commission instant, 2026-12-08 19:55 EST.")
    L.append("")
    L.append("Classification: Enterprise • Educational • Research "
             "& Development")
    L.append("Method of Science, Aim of Religion")
    L.append("")
    L.append(FLAGPOLE)
    L.append("")
    L.append(ARR_LINES)
    L.append("")
    L.append("## I. THE COMMISSION — THE ROAD OUT")
    L.append("")
    L.append("The founder's order (2026-12-08 19:55 EST): *\"Now "
             "where are we currently with the Yellow-bricked paths "
             "on the vowel system and if we need to go out further "
             "to find more try that?\"* The Yellow-bricked paths are "
             "his name for the ladder's road; this study walks it "
             "outward from course 13, where THE VOWEL CIRCLES "
             "stopped, and reports what the far country actually "
             "holds. It extends that study and never re-derives it: "
             "the heart is still the Cleopatra 5 — A E I O U, the "
             "mother vowels — and the 5 never move.")
    L.append("")
    L.append("A coordinate of the instant, printed DESCRIBED and "
             "built on no further: at the order's minute the "
             "ephemeris seats Sol at 256° 57' and Luna at 256° 58' "
             "of the ecliptic — the two lights one arcminute apart "
             "in Sagittarius, as the desk went out to look.")
    L.append("")
    L.append("**Where the ladder stood.** Courses 6–13 seated "
             "(Arabic 6 · Greek 7, weight 1,294 · Turkish 8 · the "
             "Divine Nine 9, weight 1,779 · Latin 10 · French 11 · "
             "English RP 12 PARTED · Sanskrit 13), weights "
             "NOT-SEATED except at 7 and 9, and the Forward Blob "
             "Ledger at 29 entries. This study adds courses 14–31: "
             "**eleven seated, seven GAP, one of the seated PARTED** "
             "— and the highest seated course is **31**.")
    L.append("")
    L.append("## II. THE COUNTING LAW — PRINTED BEFORE ANY COURSE "
             "IS SEATED")
    L.append("")
    for head, text in COUNTING_LAW:
        L.append(f"**{head}.** {text}")
        L.append("")
    L.append("## III. THE CENSUS CROSS-CHECK — THE HOUSE'S OWN 66")
    L.append("")
    L.append("The Familia 66-branch vowel census was cross-checked "
             "under its own counting before the road went out. Its "
             "distribution of record (Coverage Deep Dive claims "
             "A1/A4, VERIFIED): the 66 spoken branches top out at "
             "**10** — three tongues at 10, six at 9, twenty-five "
             "at 7, and none above 10. The per-tongue cells stand "
             "NOT-SEATED (claim A9): the sums verify, the cells "
             "were never enumerated. **No branch of the 66 exceeds "
             "13 — none exceeds 10 — under the census's own "
             "counting.** The road beyond 13 therefore runs "
             "entirely through named single tongues and the "
             "world's courts, not through the house's branches — "
             "with one exception the house already held: German is "
             "one of the twelve core tongues, and the Familia "
             "record itself seats German at 14 (claim P13). Course "
             "14 was in the house before the survey went out; the "
             "survey's work was to prove it is also the world's "
             "quality ceiling, and to map what lies beyond it.")
    L.append("")
    L.append("## IV. THE SURVEY OF THE FAR COUNTRY — THE COURTS' "
             "CEILINGS")
    L.append("")
    L.append("**The quality ceiling: 14.** WALS Chapter 2A "
             "(Maddieson; 564 languages) counts vowel QUALITIES "
             "only, and its maximum is German's 14 — unique in the "
             "sample; the next seats are 13 (a British English "
             "variety; Bété). No fetched database record anywhere "
             "exceeds 14 distinct oral monophthong qualities. The "
             "base law's road ends at course 14; every course "
             "above it is bought with extension kinds, and each "
             "course prints its price.")
    L.append("")
    L.append("**The segment ceilings: 50 and 46 — coordinates, not "
             "courses.** PHOIBLE 2.0 (3,020 inventories, 2,186 "
             "languages) computes its largest vowel-class segment "
             "counts at 50 (Elfdalian, EA 2473; So, PH) — reached "
             "only by counting length, nasalization, phonation "
             "and unitary diphthongs all as segments, some donors "
             "allophone-inclusive. UPSID's own maximum, as coded "
             "in PHOIBLE, is !XU at 46 vowel-class segments of 141 "
             "total — the largest total inventory in UPSID — "
             "counting sequence-segments Traill's own analysis "
             "treats as vowel sequences. These totals print here "
             "as the survey's boundary stones: they mark how far "
             "segment-counting reaches, and the ladder does not "
             "seat them, because the ladder seats phoneme "
             "inventories with their seat lists in hand.")
    L.append("")
    L.append("**The Sedang '55' — REFUTED as stated.** The popular "
             "claim of 55 Sedang vowel phonemes does not survive "
             "its sources. Smith's analysis seats 24 pure vowels "
             "(course 24); the 33–55 range in the literature "
             "counts diphthongs in ('the above set yields 50'); "
             "and the number 55 itself is the UPSID TOTAL segment "
             "count of the tongue — consonants and vowels "
             "together — misread downstream as a vowel count. "
             "UPSID's own coding seats 14 Sedang vowel phonemes. "
             "The refutation prints entire because the claim is "
             "the far country's most repeated signpost, and it "
             "points at a number that is not a vowel count at all.")
    L.append("")
    L.append("**Unseated totals, printed as coordinates.** Kashmiri "
             "28 (UPSID-coded segments; §XIX gap), Dan 40 "
             "(PHOIBLE PH segments; seat-list strike queued at "
             "layer 31), Luanyjang Dinka 39 (breathy/creaky × "
             "length; strike queued), Tofa 39, Parauk (Wa) 43 — "
             "each a real total under its court's law, none "
             "seated as a course without its seat list. If the "
             "Dan or Dinka lists land as monophthong phonemes, "
             "courses above 31 open; the ladder's top is a "
             "finding, not a fence.")
    L.append("")
    for c in COURSES:
        L.extend(course_md(c))
    L.append("## XXIII. THE EXTENDED LADDER TABLE")
    L.append("")
    L.append("| N | Carrier | Tier | Verdict | Weight |")
    L.append("|---|---|---|---|---|")
    for c in COURSES:
        L.append(f"| {c['n']} | {c['carrier']} | {c['tier']} | "
                 f"{c['verdict']} | {c['weight'][0]} |")
    L.append("")
    L.append("## XXIV. THE FORWARD BLOB LEDGER — THIS LAYER'S "
             "ENTRIES")
    L.append("")
    L.append("Under the Layer Law (2026-12-08 18:38 EST), each new "
             "layer led to more blobs; they are entered in the "
             "ledger of record (forward-blob-ledger.json/.csv) "
             "beside the original 29, which stand exactly as they "
             "stood — the course-9 census blob ('name the six "
             "tongues at 9') among them, untouched. The new "
             "entries, QUEUED all:")
    L.append("")
    L.append("| Layer | Blob | Tongue | Seat it would take | "
             "Status |")
    L.append("|---|---|---|---|---|")
    for (n, blob, tongue, seat, status) in NEW_BLOBS:
        L.append(f"| {n} | {blob} | {tongue} | {seat} | {status} |")
    L.append("")
    L.append("## XXV. THE FOUR-ELEMENT TEST")
    L.append("")
    L.append("- **Inputs:** the founder's order of 2026-12-08 "
             "19:55 EST; THE VOWEL CIRCLES and its data seat "
             "(courses 6–13, read entire, never re-derived); the "
             "Familia Coverage Deep Dive's frozen claims (P13; "
             "A1/A4/A9); three research benches over the courts of "
             "record — PHOIBLE 2.0 (its data file computed direct, "
             "contributor pages fetched), UPSID (the PHOIBLE-coded "
             "subset, the Frankfurt pages, the index of record), "
             "WALS Chapter 2A — and the language-specific "
             "literature each bench fetched (Grønnum 1998; "
             "Basbøll 2005; Engstrand 1990/1999; Kristoffersen "
             "2000; Huffman 1970; Fleischer & Schmid 2006; Smith "
             "1975; Silverman et al. 1995; Traill 1985/1994).")
    L.append("- **Processes:** the counting law printed first "
             "(§II) and applied course by course — seat lists or "
             "exact multiplications only, each course's law on "
             "its face, witnesses printed beside and never "
             "merged, partings at their coordinates, gaps empty "
             "and named; the census cross-checked against the "
             "house's own distribution before any outward claim.")
    L.append("- **Outputs:** this study; the machine seat "
             "(vowel_courses_extended.json); the Dial v4 plate "
             "candidate (PLATE-CLEO-DIAL-V4-PETALS-EXTENDED.png); "
             "the ledger's new layers (14–31) in "
             "forward-blob-ledger.json/.csv; the Teacher's "
             "Edition PDF.")
    L.append("- **Tolerances:** a count that parts prints PARTED "
             "(Danish 26); a total without a seat list prints as "
             "a coordinate, never a course (Dan 40, Kashmiri 28); "
             "a floor prints as a floor (!Xóõ's 'at least 31'); "
             "a refuted headline prints refuted with its "
             "arithmetic (Sedang's 55). Zero silent substitutions; "
             "no gap filled by construction.")
    L.append("")
    L.append("## TABLE OF AUTHORITIES (condensed)")
    L.append("")
    L.append("The founder's orders of 2026-12-08 18:37, 18:38 and "
             "19:55 EST · THE VOWEL CIRCLES (courses 6–13) and its "
             "data seat · Lex Stellarrvm Familia Coverage Deep "
             "Dive, 2026-12-08 (claims P13, A1, A4, A9) · PHOIBLE "
             "2.0 (Moran & McCloy, eds.) — data file and "
             "contributor tables · UPSID (Maddieson) — the "
             "PHOIBLE-coded subset, the Frankfurt UPSID pages, "
             "the vowel-inventory index · WALS Chapter 2A, Vowel "
             "Quality Inventories (Maddieson) · Grønnum (1998), "
             "Illustrations of the IPA: Danish, JIPA 28 · Basbøll "
             "(2005), The Phonology of Danish · Engstrand "
             "(1990/1999), Swedish phonology descriptions · "
             "Kristoffersen (2000), The Phonology of Norwegian · "
             "Huffman (1970), Khmer vowel analyses · Fleischer & "
             "Schmid (2006), Zurich German, JIPA 36(2) · Smith "
             "(1975), Phonology and Syntax of Sedang · Silverman, "
             "Blankenship, Kirk & Ladefoged (1995), Phonetic "
             "Structures in Jalapa Mazatec · Traill (1985, 1994), "
             "!Xóõ (East ǃXoon) descriptions · Collins & Mees "
             "(2013), French phonology chart · The Divine Nine "
             "Vowel Ruling, 2026-11-09 (courses 7 and 9 of the "
             "ladder of record).")
    L.append("")
    L.append("## COLOPHON")
    L.append("")
    L.append("Struck 2026-12-08 by the desk from one data seat "
             "(build_vowel_courses_extended.py): the study, the "
             "machine seat, the Dial v4 builder's courses and this "
             "PDF are strikes of the same numbers and cannot part. "
             "The original data seat (vowel_circles.json) and the "
             "Dial v3 plate stand untouched, marked, never "
             "vanished; the ledger was appended, never rewritten. "
             "Font audit for the PDF strike is printed by its "
             "builder. The Forward Blob Ledger's QUEUED seats "
             "await the founder's word and execute nothing on "
             "their own. Exclusive authorship as headed; "
             "generation by the desk under his commission. Method "
             "of Science. Aim of Religion.")
    L.append("")
    L.append(FLAGPOLE)
    L.append("")
    L.append("93 — Live, Love, and let Love, Live.")
    L.append("")
    OUT_MD.write_text("\n".join(L), encoding="utf-8")


def main():
    census_crosscheck()  # the original seat is read and held
    out = strike_json()
    added = append_ledger()
    strike_md()
    seated = [c["n"] for c in COURSES if c["verdict"] != "GAP"]
    print(f"EXTENSION struck: courses {seated[0]}–{seated[-1]}; "
          f"seated {seated}; gaps {out['gap_courses']}; "
          f"highest seated {out['highest_seated_course']}; "
          f"ledger layers added {added}")


if __name__ == "__main__":
    main()

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
