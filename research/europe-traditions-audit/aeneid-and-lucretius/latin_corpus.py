#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — the house gematria doctrine, seated 2026-10-07.
#
# LATIN_CORPUS.PY — Source 4 of the Europe Traditions Audit
# Program: Virgil's Aeneid and Lucretius' De Rerum Natura. The
# shared loader of record, so every instrument (census, Pontifex,
# ABC battery, Vestigator) counts the same seat the same way.
#
# DOCTRINE — THE ALPHABET SEAT, printed with reasoning: the
# authors' own alphabet is the classical 23-letter order
# ABCDEFGHIKLMNOPQRSTVXYZ (no J, no U, no W; K a marginal Greek
# loan-letter, Y and Z Greek letters admitted in the 1st century
# BCE — both occur in the seated texts, counted in TABVLA).
# The editions print the later u/v and i/j glyph distinctions;
# the fold below seats u as V and j as I, because in the
# authors' tongue those are one letter each, not two. Corpus
# quotations keep edition orthography entire; only counting,
# weighing, and the native ABC arms fold. That distinction is
# itself a seat of this audit (CORPUS-SEAT SIV).
#
# DOCTRINE — THE BANKS: Latin ordinal A=1..Z=26 and Agrippa
# (De occulta philosophia II.xix; J=I=9, U=V=200, W absent) are
# the attested house seats, imported from pontifex.tables, the
# one source of truth, never re-keyed by hand.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 22° 39' Sagittarius (262° 39' ecliptical), Luna in
# 23° 27' Aquarius (323° 27' ecliptical), dies Lunae,
# Moon 10 / Day 18 of 28, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================

import re
import sys
import unicodedata
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent
CORPUS = HERE / "data" / "corpus"
sys.path.insert(0, str(HERE.parents[2]))          # pontifex/
from pontifex.tables import LATIN_ORDINAL, AGRIPPA  # noqa: E402

NS = {"t": "http://www.tei-c.org/ns/1.0"}
FILES = {
    "Aeneid": "phi0690.phi003.perseus-lat2.xml",
    "Lucretius": "phi0550.phi001.perseus-lat1.xml",
}
# MECHANISM: the classical 23-letter order, the authors' alphabet.
ALPHABET23 = list("ABCDEFGHIKLMNOPQRSTVXYZ")


def fold(text):
    """MECHANISM: the published normalization — case folded up,
    diacritics stripped (e-diaeresis seats as E, etc.), ae-ligature
    expanded to AE (printed: 5 occurrences, Lucretius), J seated
    as I and U as V (one letter each in the authors' alphabet),
    only the 23 classical letters kept. Punctuation, lacuna
    asterisks, and editorial marks drop; they are not letters."""
    w = unicodedata.normalize("NFD", text.upper().replace("Æ", "AE"))
    w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    w = w.replace("J", "I").replace("U", "V")
    return "".join(c for c in w if c in ALPHABET23)


def fold_edition(text):
    """MECHANISM: edition-orthography fold for the Latin-filter
    and ordinal readings — case folded, diacritics stripped, but
    u/v and i/j kept as the edition prints them, because those
    readings weigh the edition's glyphs, not the authors'
    alphabet. The parting between the two folds is the
    degenerate-path coordinate printed in ABC-ANALYSIS."""
    w = unicodedata.normalize("NFD", text.lower().replace("æ", "ae"))
    w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    return "".join(c for c in w if "a" <= c <= "z")


def load_books(work):
    """MECHANISM: parse the seated TEI; return [(book_n, lines)]
    where each line is (n_attr, part_attr, text). The Aeneid's
    outer edition div carries subtype=book with no n and is
    excluded by the [@n] seat; Lucretius' unnumbered empty line
    elements and lettered lacuna markers ride along, counted,
    never silently dropped (CORPUS-SEAT SIII)."""
    root = ET.parse(CORPUS / FILES[work]).getroot()
    out = []
    for b in root.findall('.//t:div[@subtype="book"][@n]', NS):
        lines = [(l.get("n"), l.get("part"),
                  "".join(l.itertext()).strip())
                 for l in b.findall(".//t:l", NS)]
        out.append((b.get("n"), lines))
    return out


def words_of(text):
    """MECHANISM: a word is a maximal letter sequence (diacritic
    letters included); lacuna asterisks and punctuation are not
    words. The counting law prints wherever a count prints."""
    return re.findall(r"[^\W\d_]+", text, flags=re.UNICODE)


def weigh_ordinal(word):
    """DOCTRINE: Latin ordinal on the folded classical form
    (V=22; the U glyph seats as V before weighing, printed)."""
    return sum(LATIN_ORDINAL[c] for c in fold(word))


def weigh_agrippa(word):
    """DOCTRINE: Agrippa's bank as published (U=V=200, J=I=9);
    the fold seats the classical letters, the table values them."""
    return sum(AGRIPPA[c] for c in fold(word))


def census(work):
    """MECHANISM: the census of record for one work — books,
    line elements, numbered lines, lettered/unnumbered seats,
    half-line tags, words, folded letters, folded types."""
    books = load_books(work)
    rows = []
    for bn, lines in books:
        numbered = [l for l in lines if (l[0] or "").isdigit()]
        words = [w for _, _, t in lines for w in words_of(t)]
        rows.append({
            "book": bn, "elements": len(lines),
            "numbered": len(numbered),
            "max_n": max(int(l[0]) for l in numbered),
            "lettered": [l[0] for l in lines
                         if l[0] and not l[0].isdigit()],
            "unnumbered": sum(1 for l in lines if not l[0]),
            "half_tagged": [l[0] for l in lines if l[1]],
            "words": len(words),
            "letters": sum(len(fold(w)) for w in words),
        })
    all_words = [w for _, lines in books for _, _, t in lines
                 for w in words_of(t)]
    return {"work": work, "books": rows,
            "elements": sum(r["elements"] for r in rows),
            "words": len(all_words),
            "letters": sum(len(fold(w)) for w in all_words),
            "types": len({fold(w) for w in all_words})}


if __name__ == "__main__":
    # OBSERVATION: print the census entire; CORPUS-SEAT.md and
    # the Vestigator read these numbers, never re-derive them
    # by a second road.
    import json
    for work in FILES:
        print(json.dumps(census(work), indent=1, ensure_ascii=False))

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
