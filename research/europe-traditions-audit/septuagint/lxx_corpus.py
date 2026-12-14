#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — the house gematria doctrine, seated 2026-10-07.
#
# LXX_CORPUS.PY — Source 3 of the Europe Traditions Audit
# Program: the Septuagint. The shared corpus loader every
# instrument of this source reads through, so the census, the
# Pontifex weighing, the ABC battery, the survivor accounting,
# and the Vestigator all count the SAME seat the same way.
#
# THE SEAT: Swete's Greek Old Testament (1887-1894; 4th ed.
# 1909-1912, repr. to 1930; public domain entire) in the
# eliranwong/LXX-Swete-1930 word-list form, seated hashed at
# data/corpus/ (fetch_corpus.py is the road of record;
# CORPUS-SEAT.md prints the edition seat honestly: Swete follows
# Codex Vaticanus in the main, Alexandrinus where Vaticanus is
# lacking — a diplomatic text, not an eclectic reconstruction;
# Rahlfs/Goettingen are apparatus, exhibit quotation only).
#
# MECHANISM: the versification file gives, for each verse, the
# 1-based number of its first word; the word file gives every
# word in order, punctuation riding on the word it closes. A
# verse is therefore a slice of the word list; a book-seat is a
# maximal run of verses under one book code, in Swete's order —
# doublets included as Swete prints them (Tobit twice, Daniel
# Old Greek and Theodotion, Susanna and Bel twice), because the
# census answers "what the seated edition prints" (the counting
# law of Sources 1-2, carried entire).
#
# NORMALIZATION, published, never silent: case folded; accents,
# breathings, iota subscript and diaeresis stripped (NFD, Mn
# dropped); final sigma folded to sigma; punctuation and
# editorial marks dropped; only the 24 letters alpha-omega
# sound in the folded stream. The digamma, koppa, and sampi
# seats print in the bank though the corpus carries none of
# them as letters (Vestigator counts them).
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 22° 39' Sagittarius (262° 39' ecliptical), Luna in
# 23° 21' Aquarius (323° 21' ecliptical), dies Lunae,
# Moon 10 / Day 18 of 28, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================

import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
CORPUS = HERE / "data" / "corpus"

ALPHABET = list("αβγδεζηθικλμνξοπρστυφχψω")          # 24 seats
ISOPSEPHY = dict(zip("αβγδεϛζηθικλμνξοπϟρστυφχψωϡ",
                     [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 20, 30, 40,
                      50, 60, 70, 80, 90, 100, 200, 300, 400,
                      500, 600, 700, 800, 900]))
# Hebrew bank (mispar hechrechi, final forms at their base
# values — the house bank of record) for the bridge seats:
# each word weighed in its own tongue, the bridge a find.
HEBREW = dict(zip("אבגדהוזחטיךכלםמןנסעףפץצקרשת",
                  [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 20, 20, 30,
                   40, 40, 50, 50, 60, 70, 80, 80, 90, 90, 100,
                   200, 300, 400]))

# Book codes in Swete's seated order, with the names the audit
# prints. Reasoning rides with the assignment: the code is the
# digitisation's; the name is the tradition's; doublets print
# both their seats because Swete prints both.
BOOK_NAMES = {
    "Gen": "Genesis", "Exo": "Exodus", "Lev": "Leviticus",
    "Num": "Numbers", "Deu": "Deuteronomy", "Jos": "Joshua",
    "Jdg": "Judges", "Rut": "Ruth", "1Sa": "1 Kingdoms (1 Samuel)",
    "2Sa": "2 Kingdoms (2 Samuel)", "1Ki": "3 Kingdoms (1 Kings)",
    "2Ki": "4 Kingdoms (2 Kings)", "1Ch": "1 Chronicles",
    "2Ch": "2 Chronicles", "1Es": "1 Esdras", "Ezr": "2 Esdras (Ezra)",
    "Neh": "Nehemiah", "Psa": "Psalms", "Pro": "Proverbs",
    "Ecc": "Ecclesiastes", "Sol": "Song of Songs", "Job": "Job",
    "Wis": "Wisdom of Solomon", "Sip": "Sirach, prologue",
    "Sir": "Sirach", "Est": "Esther", "Jdt": "Judith",
    "Tob": "Tobit (Vaticanus form)", "Tbs": "Tobit (Sinaiticus form)",
    "Hos": "Hosea", "Amo": "Amos", "Mic": "Micah", "Joe": "Joel",
    "Oba": "Obadiah", "Jon": "Jonah", "Nah": "Nahum",
    "Hab": "Habakkuk", "Zep": "Zephaniah", "Hag": "Haggai",
    "Zec": "Zechariah", "Mal": "Malachi", "Isa": "Isaiah",
    "Jer": "Jeremiah", "Bar": "Baruch", "Lam": "Lamentations",
    "Epj": "Epistle of Jeremiah", "Eze": "Ezekiel",
    "Dan": "Daniel (Old Greek)", "Dat": "Daniel (Theodotion)",
    "Sus": "Susanna (Old Greek)", "Sut": "Susanna (Theodotion)",
    "Bel": "Bel and the Dragon (Old Greek)",
    "Bet": "Bel and the Dragon (Theodotion)",
    "1Ma": "1 Maccabees", "2Ma": "2 Maccabees",
    "3Ma": "3 Maccabees", "4Ma": "4 Maccabees",
    "Pss": "Psalms of Solomon", "1En": "1 Enoch (fragment seat)",
    "Ode": "Odes",
}

CORE_BOOKS = ["Gen", "Exo", "Lev", "Num", "Deu", "Psa", "Isa"]


def fold(text):
    """MECHANISM: the published normalization — case folded,
    diacritics stripped, final sigma seated as sigma, only the
    24 letters kept."""
    w = unicodedata.normalize("NFD", text.lower())
    w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    return "".join(c for c in w.replace("ς", "σ") if c in ALPHABET)


def weigh_greek(word):
    """Pontifex: Greek isopsephy, ATTESTED bank."""
    return sum(ISOPSEPHY[c] for c in fold(word))


def weigh_hebrew(word):
    """Pontifex bridge court: Hebrew mispar hechrechi."""
    return sum(HEBREW[c] for c in word if c in HEBREW)


def load_words():
    words = []
    for line in (CORPUS / "01-Swete_word_with_punctuations.csv"
                 ).read_text(encoding="utf-8").splitlines():
        _n, _tab, w = line.partition("\t")
        words.append(w)
    return words


def load_verses(words=None):
    """Returns [(ref, book, chapter, verse, [words]), ...] in
    seated order. A verse is the slice from its first-word
    number to the next verse's first word (or the list's end)."""
    if words is None:
        words = load_words()
    index = []
    for line in (CORPUS / "00-Swete_versification.csv"
                 ).read_text(encoding="utf-8").splitlines():
        n, _tab, ref = line.partition("\t")
        index.append((int(n), ref))
    verses = []
    for j, (start, ref) in enumerate(index):
        end = (index[j + 1][0] - 1 if j + 1 < len(index)
               else len(words))
        book, _dot, cv = ref.partition(".")
        chap, _colon, ver = cv.partition(":")
        verses.append((ref, book, chap, ver, words[start - 1:end]))
    return verses


def book_seats(verses):
    """Maximal runs of verses under one book code, seated order:
    [(code, [verse tuples]), ...]. Doublets keep both seats."""
    seats = []
    for v in verses:
        if not seats or seats[-1][0] != v[1]:
            seats.append((v[1], []))
        seats[-1][1].append(v)
    return seats


def verse_text(verses_by_ref, ref):
    return " ".join(verses_by_ref[ref][4])


# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
