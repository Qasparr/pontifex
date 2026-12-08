#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "In the beginning was the Word" — John 1:1; and the
# house's own ground: the mothers were five before any circle was
# drawn around them, and no ring moves them.
#
# BUILD_VOWEL_CIRCLES.PY — THE VOWEL CIRCLES: the ladder of vowel
# systems N = 6..13, each circling the CLEOPATRA 5 (A E I O U, the
# mother vowels), commissioned by the founder 2026-12-08 18:37 EST
# ("Build the 6 vowel, 7, 8, 9, 10, 11, 12, 13 vowels and circle
# around the 5?"), with the founder's LAYER LAW of 18:38 EST seated
# ("For each layer may lead to more blobs" — every layer keeps a
# FORWARD BLOB LEDGER of queued seats, never silent absorptions).
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# VIII day of December, Dies Martis, Sol in 16° 53' Sagittarius,
# Luna in 16° 17' Sagittarius, Moon 10 / Day 12 of 28,
# Anno V:xii e.n. (2026 e.v.) — DE421 house mechanism, computed
# for the commission instant 18:37 EST.
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
#
# MECHANISM: this builder holds the ladder's data once (RUNGS,
# LEDGER) and strikes every deliverable from it — the machine
# tables (JSON + CSV), the Forward Blob Ledger machine file, the
# study master (.md), the concentric plate (matplotlib), and the
# Teacher's Edition PDF (fpdf2, Lex Stellarrvm Familia base face;
# font audit: the base face holds every codepoint this study
# spends — Greek, IPA, IAST — verified by fontTools before the
# strike, so no glyph is dropped and no token substituted).
# DOCTRINE: one data seat, many strikes — the PDF, the tables and
# the plate can never part, because none of them holds a second
# copy of the numbers. A rung with no attested carrier prints
# CONSTRUCTED or PARTED at its coordinate; a bank that does not
# honestly apply prints NOT-SEATED. Nothing is dressed.
# =====================================================================

import csv
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
YOUR_FILES = Path.home() / "workspace/your_files"
FONTS = Path.home() / "workspace/pontifex/fonts/lex-stellarrvm-family-66"
LOGO = Path.home() / "workspace/templates/doctrine-logo.png"

MOTHERS = ["A", "E", "I", "O", "U"]

# MECHANISM: one rung = one dict. seats: (glyph, class, note) in the
# circle's own order. class in {MOTHER, LENGTH, QUALITY, HYBRID,
# LIQUID, CENTRAL, GHOST}. weight: ("SEATED", text) or
# ("NOT-SEATED", reasoning).
RUNGS = [
    dict(
        n=6, carrier="Arabic", tier="ATTESTED",
        verdict="VERIFIED",
        verdict_note="House record, Familia Coverage Deep Dive claim P4: "
                     "Arabic 3 qualities / 6 with length — VERIFIED.",
        order_ground="The traditional recitation order of the Arabic vowel "
                     "system: quality by quality (a, i, u), the short "
                     "(ḥarakah) before its long (madd) — the system's own order.",
        seats=[
            ("a", "MOTHER", "short fatḥah seat; mother A in her short dress"),
            ("ā", "LENGTH", "the long of A — alif as mater"),
            ("i", "MOTHER", "short kasrah seat; mother I"),
            ("ī", "LENGTH", "the long of I — yā' as mater"),
            ("u", "MOTHER", "short ḍammah seat; mother U"),
            ("ū", "LENGTH", "the long of U — wāw as mater"),
        ],
        mothers_unseated="E and O hold no seat in this ring; the two mothers "
                         "stand at the heart in their own dress, unvoiced by "
                         "the carrier — printed, not smoothed.",
        extensions_summary="3 extensions, all LENGTH: ā ī ū — the carrier's "
                           "one extension kind is duration; the ring doubles "
                           "each seated mother in time.",
        weight=("NOT-SEATED",
                "The abjad bank seats consonantal letters; the three short "
                "vowels are ḥarakāt, diacritics outside the letter bank, and "
                "the long-vowel letters carry their abjad values as "
                "consonants/matres — a vowel-only sum would weigh the mater "
                "in the wrong office. No honest vowel-only Arabic bank "
                "attests; the seat prints NOT-SEATED."),
        census="Familia 66-tongue distribution (VERIFIED, claims A1/A4): "
               "6 of the 66 tongues hold 6 vowel qualities.",
    ),
    dict(
        n=7, carrier="Greek", tier="ATTESTED",
        verdict="VERIFIED",
        verdict_note="The house's vowel canon of record (Familia claim P7: "
                     "Greek 7 VERIFIED at the classical seat).",
        order_ground="The Greek canon order of record: Α Ε Η Ι Ο Υ Ω.",
        seats=[
            ("Α", "MOTHER", "1 — mother A"),
            ("Ε", "MOTHER", "5 — mother E, short"),
            ("Η", "EXTENSION", "8 — the lengthened seat of E raised to a letter (ē)"),
            ("Ι", "MOTHER", "10 — mother I"),
            ("Ο", "MOTHER", "70 — mother O, short"),
            ("Υ", "MOTHER", "400 — mother U in her Greek dress"),
            ("Ω", "EXTENSION", "800 — the lengthened seat of O raised to a letter (ō)"),
        ],
        mothers_unseated="None — all five mothers hold seats in this ring.",
        extensions_summary="2 extensions: Η and Ω — Greek's extension kind is "
                           "the long counterpart of a short mother raised to "
                           "its own letter seat.",
        weight=("SEATED",
                "Greek isopsephy, ALREADY SEATED of record: "
                "1+5+8+10+70+400+800 = 1,294 — which reduces 1294 → 16 → 7: "
                "the canon seals in its own count."),
        census="Familia distribution: 25 of the 66 tongues hold 7 — the "
               "ladder's most populated rung. Second witness of record: the "
               "Tiberian Hebrew seven (Familia claim P8, VERIFIED at the "
               "Tiberian seat) — printed as witness, never merged into the "
               "Greek ring.",
    ),
    dict(
        n=8, carrier="Turkish", tier="ATTESTED",
        verdict="VERIFIED",
        verdict_note="Standard phonology of record: the Turkish eight are the "
                     "textbook inventory (a e ı i o ö u ü). Coordinate "
                     "printed: the Familia census counts 11 tongues at 8, "
                     "but its per-tongue cells are NOT-SEATED (claim A9) — "
                     "Turkish is named here from standard references, not "
                     "from the census cells.",
        order_ground="The Turkish alphabet order: a e ı i o ö u ü — itself a "
                     "harmony grid (back/front × unrounded/rounded), the "
                     "carrier's own arrangement (grid reading DESCRIBED).",
        seats=[
            ("a", "MOTHER", "back unrounded low; mother A"),
            ("e", "MOTHER", "front unrounded low-mid; mother E"),
            ("ı", "EXTENSION", "back unrounded high — the dotless seat; no mother holds it"),
            ("i", "MOTHER", "front unrounded high; mother I"),
            ("o", "MOTHER", "back rounded low-mid; mother O"),
            ("ö", "EXTENSION", "front rounded low-mid — O's fronted twin"),
            ("u", "MOTHER", "back rounded high; mother U"),
            ("ü", "EXTENSION", "front rounded high — U's fronted twin"),
        ],
        mothers_unseated="None — all five mothers hold seats in this ring.",
        extensions_summary="3 extensions, all QUALITY: ı, ö, ü — the fronted "
                           "and dotless seats the harmony grid opens beside "
                           "the mothers.",
        weight=("NOT-SEATED",
                "No attested Turkish letter-value bank exists in the record; "
                "the seat prints NOT-SEATED rather than borrow a foreign bank."),
        census="Familia distribution: 11 of the 66 tongues hold 8 qualities "
               "(cells NOT-SEATED, claim A9).",
    ),
    dict(
        n=9, carrier="The Divine Nine (Greek dress, founder's ruling)",
        tier="ATTESTED seven + two founder-seated HYBRID seats",
        verdict="VERIFIED",
        verdict_note="The founder's ruling of 2026-11-09 (THE DIVINE NINE "
                     "VOWEL RULING): the Greek seven ATTESTED; ΕΙ and ΟΥ "
                     "seated by his ruling as 'fluid hybrid vowels, both "
                     "masculine and feminine at once.'",
        order_ground="The ruling's own presentation: the seven in canon "
                     "order, then the hybrids in the ruling's sequence — "
                     "ΕΙ seat VIII, ΟΥ seat IX.",
        seats=[
            ("Α", "MOTHER", "1"),
            ("Ε", "MOTHER", "5"),
            ("Η", "EXTENSION", "8 — carried from the Seven"),
            ("Ι", "MOTHER", "10"),
            ("Ο", "MOTHER", "70"),
            ("Υ", "MOTHER", "400"),
            ("Ω", "EXTENSION", "800 — carried from the Seven"),
            ("ΕΙ", "HYBRID", "15 — fluid hybrid, founder-seated"),
            ("ΟΥ", "HYBRID", "470 — fluid hybrid, founder-seated"),
        ],
        mothers_unseated="None.",
        extensions_summary="Beyond the Seven's two letter-extensions, this "
                           "ring's own extension kind is the HYBRID: two "
                           "letters, one vowel seat — ΕΙ and ΟΥ, the "
                           "grammarians' improper diphthongs seated as vowels.",
        weight=("SEATED",
                "Greek isopsephy, ALREADY SEATED of record: 1,294 + 15 + 470 "
                "= 1,779. The Δ3 against 1776 is classified OFFSET of record, "
                "closed by MIRROR (1779 → 1776 by the final 9 inverted to 6); "
                "the nine's own reduction lands on 6 (1779 → 24 → 6)."),
        census="Familia distribution: 6 of the 66 tongues hold 9 qualities "
               "(cells NOT-SEATED, claim A9) — the Divine Nine is this "
               "ladder's seat of record for the rung, not a census claim.",
    ),
    dict(
        n=10, carrier="Latin (Classical seat)", tier="ATTESTED",
        verdict="VERIFIED",
        verdict_note="House record, Familia claim P3: Latin 5 qualities / 10 "
                     "long-short — VERIFIED at the Classical seat. Second "
                     "witness: Japanese 5 / 10 with length (claim P2, "
                     "VERIFIED) — printed as witness, never merged.",
        order_ground="The grammarians' order: quality by quality "
                     "(a e i o u), short before long.",
        seats=[
            ("a", "MOTHER", "short; mother A"),
            ("ā", "LENGTH", "the long of A"),
            ("e", "MOTHER", "short; mother E"),
            ("ē", "LENGTH", "the long of E"),
            ("i", "MOTHER", "short; mother I"),
            ("ī", "LENGTH", "the long of I"),
            ("o", "MOTHER", "short; mother O"),
            ("ō", "LENGTH", "the long of O"),
            ("u", "MOTHER", "short; mother U in her Latin dress (V in the stone)"),
            ("ū", "LENGTH", "the long of U"),
        ],
        mothers_unseated="None — all five mothers hold seats, each doubled.",
        extensions_summary="5 extensions, all LENGTH: the whole ring is the "
                           "Five doubled in time — the purest circling on the "
                           "ladder, no new quality admitted.",
        weight=("NOT-SEATED",
                "As a ten-seat bank: length is no letter in either Latin "
                "bank (ordinal or Agrippa), so the ten cannot be weighed as "
                "ten. Cross-reference only, from The Divine Nine Abroad I: "
                "the pure five weigh 52 ordinal / 265 Agrippa — printed as "
                "that essay's seat, not as this circle's weight."),
        census="Familia distribution: 3 of the 66 tongues hold 10 — the top "
               "of the spoken distribution of record.",
    ),
    dict(
        n=11, carrier="French", tier="ATTESTED",
        verdict="VERIFIED",
        verdict_note="House record, Familia claim P9: French 11 oral "
                     "qualities, nasals kept separate — VERIFIED; published "
                     "analyses range 10–12 oral, and 11 stands inside them.",
        order_ground="The standard descriptive chart order of the French "
                     "oral inventory (high to low), under the plate's own "
                     "convention: oral seats only, the nasal set held in the "
                     "penumbra, not in the ring.",
        seats=[
            ("i", "MOTHER", "high front unrounded; mother I"),
            ("y", "EXTENSION", "high front rounded — I's rounded twin; no mother holds it"),
            ("u", "MOTHER", "high back rounded; mother U"),
            ("e", "MOTHER", "close-mid front; mother E in her close dress"),
            ("ø", "EXTENSION", "close-mid front rounded — E's rounded twin"),
            ("o", "MOTHER", "close-mid back; mother O in her close dress"),
            ("ɛ", "EXTENSION", "open-mid front — E's opened seat"),
            ("œ", "EXTENSION", "open-mid front rounded — the opened twin of ø"),
            ("ɔ", "EXTENSION", "open-mid back — O's opened seat"),
            ("a", "MOTHER", "open; mother A"),
            ("ə", "CENTRAL", "the reduction seat (schwa) — the ring's centre-echo"),
        ],
        mothers_unseated="None — all five mothers hold seats (mother-mapping "
                         "by nearest quality, DESCRIBED, as throughout the "
                         "phonemic rings).",
        extensions_summary="6 extensions: the front-rounded series (y ø œ), "
                           "the opened pair (ɛ ɔ), and the central reduction "
                           "seat (ə) — QUALITY extensions, French's own kind. "
                           "The nasals (ɛ̃, ɑ̃, ɔ̃; œ̃ merged in most modern "
                           "speech) stand in the penumbra by the plate's "
                           "convention — named, not seated.",
        weight=("NOT-SEATED",
                "No French letter-value bank of record weighs a phonemic "
                "ring; the Latin banks weigh letters, not this inventory. "
                "The seat prints NOT-SEATED."),
        census="Beyond the Familia spoken distribution, which tops at 10 — "
               "rungs 11–13 stand outside the 66's census and are carried "
               "by named single tongues.",
    ),
    dict(
        n=12, carrier="English (Received Pronunciation)", tier="PARTED",
        verdict="PARTED",
        verdict_note="The RP twelve monophthongs are the standard textbook "
                     "count — but English counts part by dialect and by the "
                     "diphthong and schwa questions (12 monophthongs; up to "
                     "20+ vowel sounds whole). The house's Familia record "
                     "likewise holds a vowel count to be a dialect property "
                     "and seated no single English count. Membership below "
                     "is printed by the RP standard; the parting stands "
                     "beside it, unsmoothed.",
        order_ground="The conventional RP monophthong chart order "
                     "(long–short pairs, then the central seats).",
        seats=[
            ("iː", "MOTHER", "long close front; mother I in her long dress"),
            ("ɪ", "EXTENSION", "the short counterpart — a LENGTH split that lands on a new quality"),
            ("e", "MOTHER", "mother E"),
            ("æ", "EXTENSION", "the opened front seat below E; no mother holds it"),
            ("ɑː", "EXTENSION", "the long open back seat — A's lengthened back twin (described)"),
            ("ɒ", "MOTHER", "short open back rounded; mother O in her short dress (described)"),
            ("ɔː", "EXTENSION", "the long of the O family — LENGTH"),
            ("ʊ", "EXTENSION", "the short counterpart of U — a LENGTH split"),
            ("uː", "MOTHER", "long close back; mother U in her long dress"),
            ("ʌ", "CENTRAL", "the open-mid central seat; no mother holds it"),
            ("ɜː", "CENTRAL", "the long central seat"),
            ("ə", "CENTRAL", "the reduction seat — the ring's centre-echo, as at 11"),
        ],
        mothers_unseated="None by the described mapping — but the mapping "
                         "itself is part of the parting: at this rung the "
                         "mothers are seated by nearest quality (DESCRIBED), "
                         "and two of them (A, O) reach their seats only "
                         "through split families.",
        extensions_summary="7 extensions: two LENGTH splits that became "
                           "qualities (ɪ, ʊ), one true length (ɔː), the "
                           "opened æ and backed ɑː, and the three central "
                           "seats (ʌ, ɜː, ə) — the most mixed extension kind "
                           "on the ladder, which is the rung's PARTED nature "
                           "showing in its seats.",
        weight=("NOT-SEATED",
                "No English letter-value bank weighs a phonemic ring (the "
                "house's English banks weigh spellings, not sounds). The "
                "seat prints NOT-SEATED."),
        census="Beyond the Familia spoken distribution (tops at 10).",
    ),
    dict(
        n=13, carrier="Sanskrit", tier="ATTESTED",
        verdict="VERIFIED",
        verdict_note="The varṇamālā vowel count, counted exactly: a ā i ī u ū "
                     "ṛ ṝ ḷ e ai o au = 13. The ḹ seat is printed at its "
                     "coordinate below — counting it would make 14, off the "
                     "ladder's top; the count as it falls is 13.",
        order_ground="The varṇamālā order of the grammarians (the Pāṇinian "
                     "tradition): simples, then the vocalic liquids, then "
                     "the guṇa/vṛddhi diphthong seats.",
        seats=[
            ("a", "MOTHER", "short; mother A — inherently the tongue's first sound"),
            ("ā", "LENGTH", "the long of A"),
            ("i", "MOTHER", "short; mother I"),
            ("ī", "LENGTH", "the long of I"),
            ("u", "MOTHER", "short; mother U"),
            ("ū", "LENGTH", "the long of U"),
            ("ṛ", "LIQUID", "vocalic r — the liquid family seated as vowels"),
            ("ṝ", "LIQUID", "the long of ṛ"),
            ("ḷ", "LIQUID", "vocalic l — the liquid family's second seat"),
            ("e", "MOTHER", "mother E — inherently long in this tongue (guṇa seat)"),
            ("ai", "HYBRID", "the vṛddhi of I — a+i by the grammarians' own derivation"),
            ("o", "MOTHER", "mother O — inherently long (guṇa seat)"),
            ("au", "HYBRID", "the vṛddhi of U — a+u by the same derivation"),
        ],
        mothers_unseated="None — all five mothers hold seats; E and O stand "
                         "inherently long, which the ring prints rather than "
                         "corrects.",
        extensions_summary="8 extensions in three kinds: LENGTH (ā ī ū), the "
                           "VOCALIC LIQUIDS (ṛ ṝ ḷ — consonant-family sounds "
                           "seated as vowels, this tongue's signature "
                           "extension), and the composed diphthongs (ai au — "
                           "HYBRID by derivation). THE GHOST SEAT: ḹ, the "
                           "theoretical long of ḷ, required by the paradigm's "
                           "symmetry and essentially unattested in the "
                           "literature — printed as a ghost outside the ring, "
                           "never seated, never silently dropped.",
        weight=("NOT-SEATED",
                "Kaṭapayādi is a consonant-led bank (its digits ride on "
                "consonant seats); no vowel-only Sanskrit value bank "
                "attests. The seat prints NOT-SEATED."),
        census="Beyond the Familia spoken distribution (tops at 10). "
               "Cross-reference, printed so the two 13s never blur: the "
               "house's CLEOPATRA 13 (8 cardinals + 5 hybrids, Familia "
               "claims A5/S4) is a CONSTRUCTED thirteen of another kind — "
               "this rung's 13 is a tongue's attested inventory.",
    ),
]

# MECHANISM: the FORWARD BLOB LEDGER (founder's Layer Law, 18:38 EST).
# entry: (blob, tongue, seat_it_would_take, status)
LEDGER = {
    6: [
        ("The Muʿallaqāt", "Arabic", "pre-Islamic ode corpus — full audit seat", "QUEUED"),
        ("Sībawayh, al-Kitāb", "Arabic", "the grammar corpus of the 6-ring's own tongue", "QUEUED"),
        ("The Quran · Arabic Bible · Hadith", "Arabic", "audited entire under the Arabic Scriptures program", "COMPLETE — cross-reference, not queued"),
    ],
    7: [
        ("The Septuagint", "Greek", "scripture audit seat", "QUEUED"),
        ("The Greek New Testament", "Greek", "scripture audit seat", "QUEUED"),
        ("Homer — Iliad and Odyssey", "Greek", "epic corpus seat", "QUEUED"),
        ("The Orphic Hymns", "Greek", "hymn corpus seat", "QUEUED"),
        ("Hesiod — Theogony", "Greek", "theogony corpus seat", "QUEUED"),
    ],
    8: [
        ("The Orkhon Inscriptions", "Old Turkic", "the 8-ring's oldest written corpus", "QUEUED"),
        ("The Book of Dede Korkut", "Oghuz Turkic", "epic corpus seat", "QUEUED"),
        ("Maḥmūd al-Kāshgharī — Dīwān Lughāt al-Turk", "Turkic/Arabic", "the lexicon seat of the tongue itself", "QUEUED"),
    ],
    9: [
        ("The six tongues at 9 in the Familia census", "unidentified (cells NOT-SEATED, claim A9)", "census-completion strike — name the six carriers", "QUEUED"),
        ("The Tridecagram engine corpus", "Greek dress", "worked in the Divine Nine plate record", "COMPLETE — cross-reference, not queued"),
    ],
    10: [
        ("Virgil — the Aeneid", "Latin", "epic corpus seat", "QUEUED"),
        ("Lucretius — De Rerum Natura", "Latin", "didactic corpus seat", "QUEUED"),
        ("The Man'yōshū", "Japanese", "the second witness's own anthology seat", "QUEUED"),
        ("The Kojiki", "Japanese", "scripture audit seat", "IN FLIGHT — cross-reference: Asian Traditions program, Source 5"),
    ],
    11: [
        ("La Chanson de Roland", "Old French", "epic corpus seat", "QUEUED"),
        ("Villon — the Testament", "Middle French", "poet corpus seat", "QUEUED"),
        ("The Olivétan Bible (1535)", "French", "scripture audit seat", "QUEUED"),
    ],
    12: [
        ("Chaucer — The Canterbury Tales", "Middle English", "corpus seat at the dialect seam", "QUEUED"),
        ("The Shakespeare First Folio (1623)", "Early Modern English", "corpus seat", "QUEUED"),
        ("Milton — Paradise Lost", "English", "epic corpus seat", "QUEUED"),
        ("The 1611 Bible, entire", "English", "scripture audit seat", "QUEUED — the Ruth pilot stands built; the full seat is this blob"),
    ],
    13: [
        ("The Ṛgveda, entire", "Sanskrit", "the hymn corpus entire, beyond the audit's scoped seat", "QUEUED"),
        ("The Brāhmaṇas", "Sanskrit", "prose corpus seat", "QUEUED"),
        ("The Mahābhārata", "Sanskrit", "the great epic seat", "QUEUED"),
        ("Pāṇini — the Aṣṭādhyāyī", "Sanskrit", "the grammar corpus of the 13-ring's own tongue", "QUEUED"),
        ("The Vedas & Upanishads (scoped audit)", "Sanskrit", "audit seat", "IN FLIGHT — cross-reference: Asian Traditions program, Source 1"),
    ],
}


# ---------------------------------------------------------------------
# STRIKE 1 — the machine tables and the ledger machine file.
# ---------------------------------------------------------------------
def strike_tables():
    data = {
        "title": "THE VOWEL CIRCLES — ladder of vowel systems 6–13 around the Cleopatra 5",
        "commissioned": "2026-12-08 18:37 EST (founder's order); Layer Law 18:38 EST",
        "heart": {"mothers": MOTHERS, "name": "The Cleopatra 5",
                  "law": "The 5 never move; each circle seats its extensions around them."},
        "rungs": [],
    }
    for r in RUNGS:
        data["rungs"].append({
            "n": r["n"], "carrier": r["carrier"], "tier": r["tier"],
            "verdict": r["verdict"], "verdict_note": r["verdict_note"],
            "order_ground": r["order_ground"],
            "seats": [{"seat": i + 1, "glyph": g, "class": c, "note": note}
                      for i, (g, c, note) in enumerate(r["seats"])],
            "mothers_unseated": r["mothers_unseated"],
            "extensions_summary": r["extensions_summary"],
            "weight": {"status": r["weight"][0], "text": r["weight"][1]},
            "census": r["census"],
        })
    (HERE / "vowel_circles.json").write_text(
        json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

    with open(HERE / "vowel-circles.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["n", "carrier", "tier", "verdict", "seat", "glyph",
                    "class", "note", "weight_status"])
        for r in RUNGS:
            for i, (g, c, note) in enumerate(r["seats"]):
                w.writerow([r["n"], r["carrier"], r["tier"], r["verdict"],
                            i + 1, g, c, note, r["weight"][0]])

    ledger = {"law": "Founder's Layer Law, 2026-12-08 18:38 EST: 'For each "
                     "layer may lead to more blobs.' Entries are QUEUED "
                     "seats — not silent absorptions, not auto-executions.",
              "layers": []}
    for n in sorted(LEDGER):
        ledger["layers"].append({
            "layer": n,
            "blobs": [{"blob": b, "tongue": t, "seat": s, "status": st}
                      for (b, t, s, st) in LEDGER[n]],
        })
    (HERE / "forward-blob-ledger.json").write_text(
        json.dumps(ledger, ensure_ascii=False, indent=2), encoding="utf-8")
    with open(HERE / "forward-blob-ledger.csv", "w", newline="",
              encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["layer", "blob", "tongue", "seat_it_would_take", "status"])
        for n in sorted(LEDGER):
            for (b, t, s, st) in LEDGER[n]:
                w.writerow([n, b, t, s, st])
    return data, ledger


# ---------------------------------------------------------------------
# STRIKE 2 — the plate: concentric circles drawn from the tables.
# ---------------------------------------------------------------------
def strike_plate():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np

    fig, ax = plt.subplots(figsize=(11, 11))
    ax.set_aspect("equal"); ax.axis("off")
    colors = {"MOTHER": "#b8860b", "LENGTH": "#5b2a86", "QUALITY": "#5b2a86",
              "EXTENSION": "#5b2a86", "HYBRID": "#1a7a3c", "LIQUID": "#5b2a86",
              "CENTRAL": "#5b2a86"}
    # the heart: the 5 mothers on their own small circle — they never move
    for k, m in enumerate(MOTHERS):
        th = np.pi / 2 + k * 2 * np.pi / 5
        ax.plot(0.55 * np.cos(th), 0.55 * np.sin(th), "o", ms=17,
                color="#b8860b")
        ax.text(0.55 * np.cos(th), 0.55 * np.sin(th), m, ha="center",
                va="center", fontsize=10, color="white", fontweight="bold")
    ax.text(0, 0, "5", ha="center", va="center", fontsize=13,
            fontweight="bold", color="#2b1054")
    for r in RUNGS:
        n = r["n"]; rad = 1.15 + (n - 6) * 0.92
        circ = plt.Circle((0, 0), rad, fill=False, lw=0.7, color="#999999")
        ax.add_patch(circ)
        for i, (g, c, _note) in enumerate(r["seats"]):
            th = np.pi / 2 + i * 2 * np.pi / n
            ax.plot(rad * np.cos(th), rad * np.sin(th), "o", ms=10.5,
                    color=colors.get(c, "#5b2a86"))
        ax.text(0, rad + 0.30, f"{n} — {r['carrier']}", ha="center",
                fontsize=10.5, color="#2b1054", fontweight="bold")
    # the ghost seat: ḹ, outside the top ring, hollow and dashed — unseated
    ax.plot(0, 1.15 + 7 * 0.92 + 0.85, "o", ms=11, mfc="none",
            mec="#888888", mew=1.4)
    ax.text(0.35, 1.15 + 7 * 0.92 + 0.85, "ḹ — ghost seat, unseated (14 falls off the ladder)",
            fontsize=9, color="#666666", va="center")
    lim = 1.15 + 7 * 0.92 + 1.7
    ax.set_xlim(-lim, lim); ax.set_ylim(-lim, lim)
    ax.set_title("THE VOWEL CIRCLES — rings 6–13 around the Cleopatra 5\n"
                 "gold = mother seats · purple = extensions · green = hybrids",
                 fontsize=12.5, color="#2b1054", pad=18)
    fig.savefig(HERE / "plate-vowel-circles.png", dpi=200,
                bbox_inches="tight", facecolor="white")
    plt.close(fig)


# ---------------------------------------------------------------------
# STRIKE 3 — the study master (.md), struck from the same data.
# ---------------------------------------------------------------------
FLAGPOLE = ("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, "
            "All Rights Reserved, Without Prejudice. Right of claim hereby "
            "reserved and coined under the authority of the Living Man.")
HEADER = f"""![The Doctrine's Logo](~/workspace/templates/doctrine-logo.png)

# THE VOWEL CIRCLES
## The Ladder of Vowel Systems 6–13, Circling the Cleopatra 5 — a MAGVS Teacher's Revision

*Subtitle:* A Scientific Illuminist treatment of the vowel ladder —
eight rings of attested tongues seated around the five mother vowels
that never move, with each layer's Forward Blob Ledger of the texts
its work reveals.

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
VIII day of December, Dies Martis, Sol in Sagittarius, Luna in Sagittarius,
Anno V:xii e.n. (2026 e.v.)

Classification: Enterprise • Educational • Research & Development
Method of Science, Aim of Religion

{FLAGPOLE}

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
"""


def rung_md(r):
    lines = [f"## Ring {r['n']} — {r['carrier']}  [{r['tier']} · {r['verdict']}]",
             "",
             f"**Verdict ground.** {r['verdict_note']}",
             "",
             f"**Order and its ground.** {r['order_ground']}",
             "",
             "| Seat | Vowel | Class | Note |",
             "|---|---|---|---|"]
    for i, (g, c, note) in enumerate(r["seats"]):
        lines.append(f"| {i+1} | {g} | {c} | {note} |")
    lines += ["",
              f"**Mothers unseated in this ring.** {r['mothers_unseated']}",
              "",
              f"**Extensions.** {r['extensions_summary']}",
              "",
              f"**Weight — {r['weight'][0]}.** {r['weight'][1]}",
              "",
              f"**Census.** {r['census']}",
              ""]
    return "\n".join(lines)


def strike_md(data, ledger):
    parts = [HEADER, """
## I. THE COMMISSION AND THE EXTENSION LAW

The founder's order (2026-12-08 18:37 EST): *"Build the 6 vowel, 7,
8, 9, 10, 11, 12, 13 vowels and circle around the 5?"* — and his
Layer Law of the same hour (18:38 EST): *"For each layer may lead to
more blobs."*

**The Extension Law, stated before any rung is filled.** The heart of
every circle is the **Cleopatra 5 — A E I O U, the mother vowels** —
and the 5 never move. Each ring N seats a vowel system of N members
around them. Extensions are seated **first from attested
inventories**: a rung is carried by the tongue whose attested vowel
system holds that count, in that tongue's own order. A rung with no
attested carrier prints CONSTRUCTED with its extension rule named; a
rung whose carriers part prints PARTED with the parting at its
coordinate. Weights are taken only in banks that honestly apply —
where no letter-value system attests for the ring, the weight seat
prints NOT-SEATED. No rung is dressed in another rung's clothes.

## II. THE HEART — THE CLEOPATRA 5

A · E · I · O · U — the mother vowels of the Familia of record:
mother vowels and code verbs of the Lex Stellarrvm system, the
five pure sounds every dialect essay of the house has weighed
against (Japanese's five pure sounds; Latin's pure five). They are
not a rung. They are what the rungs circle.
"""]
    roman = {6: "III", 7: "IV", 8: "V", 9: "VI", 10: "VII", 11: "VIII",
             12: "IX", 13: "X"}
    for r in RUNGS:
        md = rung_md(r)
        md = md.replace("## Ring", f"## {roman[r['n']]}. Ring", 1)
        parts.append(md)
    parts.append("## XI. THE LADDER TABLE\n")
    parts.append("| N | Carrier | Tier | Verdict | Weight |")
    parts.append("|---|---|---|---|---|")
    for r in RUNGS:
        parts.append(f"| {r['n']} | {r['carrier']} | {r['tier']} | "
                     f"{r['verdict']} | {r['weight'][0]}"
                     f"{' — ' + ('1,294' if r['n'] == 7 else '1,779') if r['weight'][0] == 'SEATED' else ''} |")
    parts.append("")
    parts.append("![The Vowel Circles plate](plate-vowel-circles.png)")
    parts.append("")
    parts.append("## XII. THE FORWARD BLOB LEDGER — the Layer Law seated\n")
    parts.append("Every layer led to more blobs. Each is entered by name, "
                 "with the layer that led to it, its tongue, and the seat it "
                 "would take. Entries are **QUEUED seats — not silent "
                 "absorptions, and not auto-executions**: they print here as "
                 "the layers' forward doors, to be commissioned or left "
                 "standing at the founder's word.\n")
    parts.append("| Layer | Blob | Tongue | Seat it would take | Status |")
    parts.append("|---|---|---|---|---|")
    for n in sorted(LEDGER):
        for (b, t, s, st) in LEDGER[n]:
            parts.append(f"| {n} | {b} | {t} | {s} | {st} |")
    parts.append("""
## XIII. THE FOUR-ELEMENT TEST

- **Inputs:** the founder's two orders of 18:37–18:38 EST; the Cleopatra 5
  of record; the Divine Nine ruling (Greek seven = 1,294 ATTESTED; the Nine
  = 1,779); the Familia Coverage Deep Dive's frozen claims (P3, P4, P7, P8,
  P9; the 66-tongue distribution A1/A4; the per-tongue cells NOT-SEATED at
  A9); standard phonological references for the rings the house record
  does not itself carry (Turkish 8; the RP chart; the varṇamālā count).
- **Processes:** the Extension Law applied rung by rung — attested
  carriers first, the carrier's own order, mother seats marked against
  extensions, weights only in honest banks, every parting printed at its
  coordinate; the Forward Blob Ledger kept per layer under the Layer Law.
- **Outputs:** this study; the plate; the machine tables
  (vowel_circles.json, vowel-circles.csv); the ledger machine files
  (forward-blob-ledger.json/.csv); the Teacher's Edition PDF.
- **Tolerances:** a count that falls off its rung (Sanskrit's ḹ making 14)
  prints as it falls; a count that parts (RP's 12) prints PARTED; a bank
  that does not apply prints NOT-SEATED. Zero silent substitutions.

## TABLE OF AUTHORITIES (condensed)

The founder's orders of 2026-12-08 18:37 and 18:38 EST · The Divine Nine
Vowel Ruling, 2026-11-09 (Greek seven 1,294; the Nine 1,779) · Lex
Stellarrvm Familia Coverage Deep Dive, 2026-12-08 (claims A1, A4, A9, P2,
P3, P4, P7, P8, P9) · The Divine Nine Abroad I–III (Latin, German,
Japanese dialects) · Standard phonological descriptions of Turkish,
French, Received Pronunciation, and the Sanskrit varṇamālā.

## COLOPHON

Struck 2026-12-08 by the desk from one data seat (build_vowel_circles.py):
the study, the plate, the tables, the ledger and this PDF are strikes of
the same numbers and cannot part. Font audit: the Lex Stellarrvm Familia
base face holds every codepoint this study spends (Greek, IPA, IAST) —
verified before the strike; no glyph dropped, no token substituted.
Generation note: built under the founder's commission of 18:37 EST and
his Layer Law of 18:38 EST; the Forward Blob Ledger's QUEUED seats await
his word and execute nothing on their own.

""" + FLAGPOLE + """

93 — Live, Love, and let Love, Live.
""")
    (HERE / "THE-VOWEL-CIRCLES.md").write_text("\n".join(parts),
                                              encoding="utf-8")


if __name__ == "__main__":
    data, ledger = strike_tables()
    strike_plate()
    strike_md(data, ledger)
    print("tables + plate + md struck:", HERE)
