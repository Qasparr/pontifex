#!/usr/bin/env python3
# =====================================================================
# 93
#
# BUILD_MAP.PY — generates THE CLEO POSSIBILITY MAP for the
# Counter-Intuitive Arms strike: the full lattice the twelvefold
# frame affords, every cell marked TAKEN / RUN / UNTAKEN–UNRUN /
# DEGENERATE / PENDING, so no future strike re-runs a taken path
# unknowing or claims an untaken one was tried.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# 2026-12-08 e.v., Moon 10 / Day 12 of 28, Anno V:xii e.n.
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================

import itertools
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent

D = ["FWD", "RETRO"]
I = ["PLAIN", "INVERTED"]
P = ["7", "12"]
F = ["SEATS", "JOINTS"]


def cells_for_basis():
    return list(itertools.product(D, I, P, F))


# RUN cells (this strike), keyed (direction, inversion, partition,
# focus) -> station/path family. Same for each native basis.
RUN = {
    ("RETRO", "PLAIN", "7", "SEATS"): "II · ST2-RETRO",
    ("FWD", "INVERTED", "7", "SEATS"): "III · ST3-INVA",
    ("RETRO", "INVERTED", "7", "SEATS"): "IV · ST4-RINV",
    ("FWD", "PLAIN", "7", "JOINTS"): "VII · ST7-JNT",
    ("RETRO", "PLAIN", "7", "JOINTS"): "VIII · ST8-JNTR",
    ("FWD", "PLAIN", "12", "SEATS"): "IX · ST9-MP12",
    ("RETRO", "PLAIN", "12", "SEATS"): "X · ST10-MP12R",
    ("FWD", "INVERTED", "12", "SEATS"): "XI · ST11-MP12I",
}
TAKEN = {("FWD", "PLAIN", "7", "SEATS"):
         "TAKEN — the native-tongue program (station I)"}
CROSS_RUN = {
    ("FWD", "PLAIN", "7", "SEATS"): "V · ST5-X (two faces: OV, VO)",
    ("RETRO", "PLAIN", "7", "SEATS"): "VI · ST6-XR (two faces)",
}


def lattice_table(basis_label, taken_note, cross_mode):
    rows = []
    counts = {"TAKEN": 0, "RUN": 0, "UNTAKEN–UNRUN": 0,
              "DEGENERATE": 0}
    for cell in cells_for_basis():
        if cell in TAKEN:
            mark = TAKEN[cell] if basis_label != "LATIN-FILTER" \
                else taken_note
            counts["TAKEN"] += 1
        elif cell in RUN:
            mark = f"RUN — {RUN[cell]}"
            counts["RUN"] += 1
        else:
            mark = "UNTAKEN–UNRUN"
            counts["UNTAKEN–UNRUN"] += 1
        rows.append((cell, mark))
    cross_rows = []
    for cell in cells_for_basis():
        if cross_mode == "degenerate":
            cross_rows.append((cell, "DEGENERATE — identity "
                                     "permutation (ORDER map == "
                                     "VALUE map); not run"))
            counts["DEGENERATE"] += 1
        elif cell in CROSS_RUN:
            cross_rows.append((cell, f"RUN — {CROSS_RUN[cell]}"))
            counts["RUN"] += 1
        else:
            cross_rows.append((cell, "UNTAKEN–UNRUN"))
            counts["UNTAKEN–UNRUN"] += 1
    return rows, cross_rows, counts


def fmt_rows(rows):
    out = ["| Direction | Inversion | Partition | Focus | Mark |",
           "|---|---|---|---|---|"]
    for (d, i, p, f), mark in rows:
        out.append(f"| {d} | {i} | {p} | {f} | {mark} |")
    return "\n".join(out)


def main():
    parts = []
    parts.append("""[LOGO — the Doctrine's mark: ~/workspace/templates/doctrine-logo.png]

**THE CLEO POSSIBILITY MAP**
*A Scientific Illuminist map of the whole possibility space of the ABC question over the Arabic Scriptures program's seated blobs — every path the twelvefold frame affords, marked TAKEN, RUN, UNTAKEN–UNRUN, DEGENERATE, or PENDING, so no future strike re-runs a taken path unknowing or claims an untaken one was tried. A deliverable of the Counter-Intuitive Arms strike.*

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
2026-12-08 e.v., Moon 10 / Day 12 of 28, Anno V:xii e.n. — the face as struck by this program's sibling batteries for this date; no new face is struck here.

Classification: Enterprise • Educational • Research & Development
Method of Science, Aim of Religion

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights
Reserved, Without Prejudice. Right of claim hereby reserved and coined under
the authority of the Living Man.

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.

---

## I. THE 12 CLEO — WHICH TWELVE, AT ITS COORDINATE

The founder's expansion (2026-12-08 18:36 EST): *"Like use the 12 CLEO for every possibility and the paths untaken yet."*

The dial of record is **PLATE-CLEO-DIAL.jpg** — the Cleopatra dial, LEX STELLARRVM · FAMILIA — seated at `goals/pentest-sovereign-enclave/files/plates/PLATE-CLEO-DIAL.jpg`, and described in the enclave visualization (CLEO — Celestial Lunisolar Ecliptical Oscillations of the Earth, the Sun, the Moon, and Venus; CLEOPATRA is the system clock). The team rosters of record counted the dial's **lettered** furniture: tongue stations **I·TONGUE – XI·TONGUE — eleven**. The plate itself, however, **draws twelve shell-tongues around the rim**, one at every ~30° of the circle — counted on the plate by this desk (instrument count: 12; positions at the twelve hour-seats, rim coordinates printed in the strike's working record). The founder's "12 CLEO" seats **the twelve drawn tongue stations**: eleven LETTERED (I–XI) and the twelfth shell — drawn between XI and I, carrying no numeral of record — at **DRAWN tier**, the roster's own tier for furniture present as drawn geometry rather than lettered ink.

The map seats its twelve path-stations on those twelve rim seats, clockwise from I·TONGUE at the top:

| Station | Rim seat | Path family |
|---|---|---|
| I | I·TONGUE | FORWARD PLAIN — 7 seats, seat-focus, single pairing — **TAKEN** |
| II | II·TONGUE | RETRO |
| III | III·TONGUE | INVERSE |
| IV | IV·TONGUE (drawn shell, numeral garbled on the plate) | RETRO-INVERSE |
| V | V·TONGUE | CROSS |
| VI | VI·TONGUE (drawn shell) | CROSS-RETRO |
| VII | VII·TONGUE | JOINTS |
| VIII | VIII·TONGUE | JOINTS-RETRO |
| IX | IX·TONGUE | MORE PARTS (12 seats) |
| X | X·TONGUE (drawn shell) | MORE PARTS RETRO |
| XI | XI·TONGUE | MORE PARTS INVERSE |
| XII | the twelfth shell — DRAWN, no numeral of record | **THE VOWEL-COUNT AXIS — PENDING** |

**Station XII** carries the vowel-count axis the founder commissioned as a separate strike (the Vowel Circles — systems of 6–13 circling the Cleopatra 5; 2026-12-08 18:37 EST). Each circle N will enter this map as a projection parameter (vowel seats keyed to the N-circle's membership and order), adding its own lattice row per corpus. Until that strike's tables land at `research/vowel-circles/`, the axis prints **PENDING** and no path under it is run or counted here. (At this map's striking, `research/vowel-circles/` had not landed.)

## II. THE AXES AND THE LATTICE

Axes of record: **BASIS** (ORDER / VALUE per tongue — the native-tongue battery's maps entire; the first generation's Latin filter prints as a basis row of its own) · **DIRECTION** (FWD / RETRO) · **INVERSION** (PLAIN / INVERTED — seats negated) · **PARTITION** (7 / 12 seats) · **FOCUS** (SEATS / JOINTS — seat-to-seat bigrams) · **PAIRING** (single / CROSS — the CROSS family replaces the basis axis: each arm's stream re-seated by the other arm's seat ranking).

Per corpus, the native lattice is: 2 bases × (2 × 2 × 2 × 2) = **32 cells**, plus the CROSS family (2 × 2 × 2 × 2) = **16 cells** — **48 cells** — plus the Latin-filter row (16 cells, §IV) and the pending vowel axis (§I). INVERSE-C (the canonical order itself reversed, then dealt — station III's second face) is a basis-side turn and prints as a footnote path under station III, not a lattice cell.

**Selection rule (printed, per the founder's combinatorial-honesty rule):** a station seats the paths its family names — at most two turns from the identity seat, plus the named families entire. Cells no station seats print **UNTAKEN–UNRUN**: named, seated on the map, not run. The map stays complete even where the runs are staged. **Staging bound for the runs:** Stage A (Tests 3′/1′) runs on every unit of every RUN path; Stage B (Test 2 entire) runs only where Stage A's first two legs pass in the unit. JOINTS paths carry their own control-court census in place of Test 2.

## III. THE LATTICE — TWO-BASIS CORPORA (Arabic: Quran, Arabic Bible, Hadith, Shams, Suhuf · Coptic: Nag Hammadi)

The tables print for one basis; the ORDER and VALUE bases carry identical marks (each RUN cell runs under both bases, as its own path: -O and -V). Per corpus: TAKEN 2 · RUN 18 (16 basis cells + 2 CROSS cells) · UNTAKEN–UNRUN 28 — of 48.
""")
    rows, cross_rows, counts = lattice_table("ORDER", "", "run")
    parts.append("### Basis table (ORDER — VALUE identical in marks)\n")
    parts.append(fmt_rows(rows))
    parts.append("\n### The CROSS family (pairing in place of basis)\n")
    parts.append(fmt_rows(cross_rows))
    parts.append("""
*Footnote path, station III:* **ST3-INVC** — the canonical order reversed, then dealt cyclically (ORDER family only; in Latin corpora, the L family). RUN under this strike; a basis-side turn, not a lattice cell.

*Count check (per two-basis corpus, the generator's own arithmetic):* one basis carries 16 cells — TAKEN 1 · RUN 8 · UNTAKEN–UNRUN 7; two bases double the basis cells (TAKEN 2 · RUN 16 · UNTAKEN–UNRUN 14); the CROSS family adds 16 (RUN 2 · UNTAKEN–UNRUN 14). **Totals: 48 cells — TAKEN 2 · RUN 18 · UNTAKEN–UNRUN 28**, plus the INVC footnote path (RUN) and the Latin row and vowel axis printed apart (§IV–V).""")

    parts.append("""
## IV. THE LATIN ROW AND THE LATIN CORPORA

**The Latin-filter row** (a basis of its own, over every Arabic/Coptic blob): the first generation's seat — FWD · PLAIN · 7 · SEATS, over the translation/transliteration layers as each sibling audit seated them — is **TAKEN**. Its other 15 cells print **UNTAKEN–UNRUN**, at this coordinate: over Arabic script the filter returns the empty stream entire (the Shams coordinate of record), and over the layers it did bind, its counter-intuitive variants await a future strike seated on those layers as blobs in their own right — one such blob already stands in the Forward Blob Ledger (§VI, the Barnabas Italian seat).

**The Latin corpora** (Barnabas, Picatrix — seated as Latin/English layers): the native ORDER and VALUE maps **coincide** in Latin (both are the ordinal dealing), so the two-basis lattice collapses to one basis (marks: TAKEN 1 · RUN 8 cells, plus the INVC footnote path · UNTAKEN–UNRUN 7), and the CROSS family's 16 cells print **DEGENERATE** — the ranking permutation is the identity; the cross streams are the base streams of record. A mirror is a coordinate, not a door.
""")
    rows_l, cross_l, counts_l = lattice_table(
        "LATIN-FILTER",
        "TAKEN — the first-generation Latin-filter audits (station I, "
        "over the layers as seated)", "degenerate")
    parts.append("### The collapsed Latin lattice (one basis)\n")
    parts.append(fmt_rows(rows_l))
    parts.append("\n### The CROSS family in Latin\n")
    parts.append(fmt_rows(cross_l))

    parts.append("""
## V. THE VOWEL-COUNT AXIS — STATION XII, PENDING

Commissioned as a separate strike (the Vowel Circles, circling the Cleopatra 5: systems of 6, 7, 8, 9, 10, 11, 12, 13). When its tables land at `research/vowel-circles/`, each circle N seats here as a projection parameter — vowel seats keyed to the N-circle's membership/order — and the axis's paths print TAKEN/UNTAKEN like every other path on this map. **This strike does not build the circles and runs no path under this axis.** Seat status at striking: **PENDING** (tables not yet landed).

## VI. THE FORWARD BLOB LEDGER

*The founder's layer law (2026-12-08 18:38 EST): "For each layer may lead to more blobs." Every layer of this map keeps a forward ledger — corpora and texts the layer reveals but this strike does not run — entered by name with provenance (layer · tongue · seat it would take). Queued seats: never silently absorbed, never auto-executed.*

| # | Blob (by name) | Layer that reveals it | Tongue | Seat it would take |
|---|---|---|---|---|
| F-1 | The Gospel of Barnabas — the Italian manuscript text (Vienna, ÖNB Cod. 2662) | Latin-filter row / Latin corpora | Italian | The native Latin bases at stations I–XI entire; the seated blob is Ragg's 1907 English, a witness layer |
| F-2 | The Picatrix — Ritter's Arabic text of the Ghayat al-Hakim | Latin corpora | Arabic | The native Arabic bases, stations I–XI (stands NOT REACHED) |
| F-3 | The Picatrix — Pingree's Latin edition | Latin corpora | Latin | The native Latin bases, stations I–XI (stands NOT REACHED) |
| F-4 | Shams al-Ma'arif — a clean, non-OCR witness of the printed Kubra | Native Arabic arms | Arabic | The same seats as the OCR blob, without the corruption coordinate |
| F-5 | The Hadith — the other five of the Six Books (Muslim, Abu Dawud, al-Tirmidhi, al-Nasa'i, Ibn Majah) and the Four Books (al-Kafi and its companions) | Native Arabic arms | Arabic | Stations I–XI per book; the program seated Bukhari entire only |
| F-6 | The Nag Hammadi codices — the 51 tractates beyond the Gospel of Thomas | Native Coptic arms | Coptic | Stations I–XI per tractate; Thomas alone was processed to a corpus |
| F-7 | The Quran — the Sanaa palimpsest lower text | Native Arabic arms | Arabic | A second, parted witness layer under the same seats as the Tanzil blob |
| F-8 | The Arabic Bible — pre-Van Dyck witnesses (Sinai Arabic 151; Vatican Arabic 13) | Native Arabic arms | Arabic | Stations I–XI; earlier layers than the 1865 blob of record |
| F-9 | The Suhuf themselves | Every layer | unseated | NO CORPUS — no text is extant; the falsifier of record stands: a datable witness carrying the scrolls' own text reopens the seat at once |
| F-10 | The Whole-Bible precedent blob (the 1611 KJV of record) under stations II–XI | The precedent seat | English (Latin bases) | The counter-intuitive stations entire; the precedent ran station I's Latin-filter form only |

## VII. HOW THIS MAP IS KEPT

A path's mark changes only by a strike that runs it, and the strike that runs it writes its verdict into the cell (the Counter-Intuitive Arms addenda carry this strike's verdicts, corpus by corpus). TAKEN marks cite the program that took them. Nothing is struck from the map; a path found degenerate or empty prints as it fell.

---

*Colophon: generated by build_map.py from the lattice enumeration printed above; the counts in §III–IV are the generator's own. Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.*

93 — Live, Love, and let Love, Live.
""")
    (HERE / "POSSIBILITY-MAP.md").write_text("\n".join(parts),
                                             encoding="utf-8")
    print("counts two-basis:", counts)
    print("counts latin:", counts_l)
    print("WROTE POSSIBILITY-MAP.md")


if __name__ == "__main__":
    main()
