#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "In the beginning was the Word" — John 1:1, in the Van
# Dyck Arabic: «فِي ٱلْبَدْءِ كَانَ ٱلْكَلِمَةُ».
#
# VD_CORPUS.PY — the shared corpus mechanism for SOURCE 2 of the
# Arabic Scriptures Audit Program: the Van Dyck Arabic Bible entire
# (66 books), parsed from the eBible.org USFM edition seated beside
# this file, with every normalization stated in the open.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 16° 46' Sagittarius (256° 46' ecliptical), Luna in 14° 49'
# Sagittarius (254° 49' ecliptical), dies Martis, Moon 10 / Day 12
# of 28, Anno V:xii e.n. (2026-12-08 e.v., the doctrine_date.py face
# for the strike instant)
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
#
# MECHANISM: parse_book() reads one USFM file and returns its verse
# text as a list of (chapter, verse, raw_text) in file order, plus
# the book's \h title. Only \v lines carry verse text in this
# export; chapter heads ride \c lines; \cl psalm chapter labels,
# \s section heads, \h / \toc / \mt titles and all other furniture
# are NOT verse text and never enter a stream or a weighing.
# DOCTRINE: the seated text is the base layer; every normalization
# is published here, never silent (the Ruth pilot's precedent).
# strip_diacritics() removes the vowel marks (U+064B–U+0652), the
# superscript alif (U+0670) and the tatweel (U+0640) — the Van Dyck
# printing is fully vocalized, and both the abjad bank and the ABC
# filter read consonantal letters, so the marks are noise to both
# instruments and are removed by stated rule, identically, in both.
# Letter-variant folding for the ABC filter (NOT for the abjad
# weighing, which reads the engine's own seats and prints its
# unpriced letters): أ إ آ ٱ ى -> ا ; ؤ -> و ; ئ -> ي ; ة -> ه.
# Reasoning: the filter asks which of the tongue's first seven
# letters a graph carries; a hamza-seat or a maqsura is that letter
# in another dress, and ة is the hā'-form of the tā' marbūṭa —
# folded to ه, its written base, and the fold is printed wherever
# the filter's numbers are printed.
# =====================================================================

import re
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
USFM_DIR = HERE / "data" / "usfm"

# MECHANISM: the canon in the export's own file order — 39 Old
# Testament books (files 02–40) and 27 New Testament books (files
# 70–96), 66 entire, neither book more nor book less.
BOOK_ORDER = [
    "GEN", "EXO", "LEV", "NUM", "DEU", "JOS", "JDG", "RUT", "1SA",
    "2SA", "1KI", "2KI", "1CH", "2CH", "EZR", "NEH", "EST", "JOB",
    "PSA", "PRO", "ECC", "SNG", "ISA", "JER", "LAM", "EZK", "DAN",
    "HOS", "JOL", "AMO", "OBA", "JON", "MIC", "NAM", "HAB", "ZEP",
    "HAG", "ZEC", "MAL",
    "MAT", "MRK", "LUK", "JHN", "ACT", "ROM", "1CO", "2CO", "GAL",
    "EPH", "PHP", "COL", "1TH", "2TH", "1TI", "2TI", "TIT", "PHM",
    "HEB", "JAS", "1PE", "2PE", "1JN", "2JN", "3JN", "JUD", "REV",
]

_DIACRITICS = re.compile(r"[ً-ٰٟـ]")


def strip_diacritics(text):
    """Remove Arabic vowel marks, superscript alif and tatweel."""
    return _DIACRITICS.sub("", unicodedata.normalize("NFC", text))


# MECHANISM: the ABC filter's variant fold (see header). Applied
# after strip_diacritics, before the seven-letter map.
FOLD = str.maketrans({
    "أ": "ا", "إ": "ا", "آ": "ا", "ٱ": "ا", "ى": "ا",
    "ؤ": "و", "ئ": "ي", "ة": "ه",
})


def fold_variants(text):
    return text.translate(FOLD)


def book_file(code):
    hits = sorted(USFM_DIR.glob(f"*-{code}arb-vd.usfm"))
    if len(hits) != 1:
        raise FileNotFoundError(f"{code}: {len(hits)} files")
    return hits[0]


def parse_book(code):
    """Return dict(code, title_raw, title, chapters, verses).

    verses: list of (chapter:int, verse:int, raw_text) in order.
    title: the book's backslash-h title, diacritics stripped.
    """
    path = book_file(code)
    title_raw = ""
    chapters = 0
    verses = []
    chapter = 0
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("\\h "):
            title_raw = line[3:].strip()
        elif line.startswith("\\c "):
            chapter = int(line[3:].strip().split()[0])
            chapters = chapter
        elif line.startswith("\\v "):
            m = re.match(r"\\v (\d+) (.*)", line)
            if m:
                verses.append((chapter, int(m.group(1)),
                               m.group(2).strip()))
    return {"code": code, "file": path.name, "title_raw": title_raw,
            "title": strip_diacritics(title_raw),
            "chapters": chapters, "verses": verses}


def verse_text(book):
    """The book's verse text entire, diacritics stripped, in order."""
    return "\n".join(strip_diacritics(v[2]) for v in book["verses"])


if __name__ == "__main__":
    # MECHANISM: a seat check, not a test — the corpus must resolve
    # to 66 books before any instrument reads it.
    total = 0
    for code in BOOK_ORDER:
        b = parse_book(code)
        total += len(b["verses"])
        print(code, b["chapters"], "ch,", len(b["verses"]), "v,",
              b["title"])
    print("BOOKS", len(BOOK_ORDER), "VERSES", total)
