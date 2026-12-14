#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — the house gematria doctrine, seated 2026-10-07.
#
# PONTIFEX_WEIGHING.PY — Source 3 of the Europe Traditions Audit
# Program: the Septuagint. The seat-words weighed letter by
# letter in the tongue's own bank: Greek isopsephy (ATTESTED,
# the Milesian numeral bank alpha 1 ... omega 800, digamma 6,
# koppa 90, sampi 900 seated though absent from the corpus);
# the Hebrew bank (mispar hechrechi, ATTESTED) for the bridge
# seats, where a Hebrew word and a Greek word are each weighed
# in their own tongue and a shared number is a FIND, never a
# doctrine by a bench's own authority; English ordinal
# (DERIVED) for the bridge court of names. Tiers ride every
# value; reasoning rides with every assignment in
# PONTIFEX-WEIGHING.md, which this script's output feeds.
#
# MECHANISM: folding as published in CORPUS-SEAT.md SIV (case
# folded, diacritics stripped, final sigma as sigma). Named-seat
# distances to the house numbers 93 / 77 / 436 print whether
# exact, near, or absent — absence is a finding, as Sources 1-2
# printed theirs. The bridge seat LX-36 (semeion = shevuah =
# 383, the Twelve-Tongue Concordance's bridge standing at
# Isaiah 7:14) recomputes here in both banks.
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

from collections import defaultdict
from pathlib import Path

from lxx_corpus import fold, weigh_greek, weigh_hebrew

HERE = Path(__file__).resolve().parent

GREEK_SEATS = [
    # the frame: the Seventy, the king, the city, the letter
    "ἑβδομήκοντα", "Ἀριστέας", "Πτολεμαῖος", "Φιλάδελφος",
    "Ἀλεξάνδρεια", "Φάρος", "βιβλιοθήκη", "ἑρμηνεύς",
    "διερμηνεύω", "μεταφράζω", "νόμος", "διαθήκη",
    # the Name seats and the sign seats (LX-17/LX-18/LX-36)
    "κύριος", "θεός", "Ἰαώ", "παρθένος", "νεᾶνις", "σημεῖον",
    "Ἐμμανουήλ", "ὁ ὤν", "ἐγώ εἰμι",
    # first things and the patriarchs (LX-19)
    "ἀρχή", "οὐρανός", "γῆ", "Ἀδάμ", "Σήθ", "Ἐνώς", "Νῶε",
    "Ἀβραάμ", "Ἰσαάκ", "Ἰακώβ", "Ἰσραήλ", "Μωυσῆς", "Ἀαρών",
    "Δαυείδ", "Σολομών", "Ἠσαΐας", "Ἰερεμίας", "Ἰεζεκιήλ",
    "Δανιήλ", "Ἰώβ", "Ἐσθήρ", "Ἰουδίθ", "Τωβίτ", "Σουσάννα",
    "Βήλ", "Μακκαβαῖοι", "σοφία", "ψαλμός", "ψαλτήριον",
    "ὠδή", "προφήτης", "ἱερεύς", "βασιλεύς", "λαός", "ἔθνος",
    "ἁμαρτία", "δικαιοσύνη", "ἔλεος", "ἀλήθεια", "εἰρήνη",
    "ζωή", "θάνατος", "φῶς", "σκότος", "πνεῦμα", "ψυχή",
    "καρδία", "λόγος", "ῥῆμα", "ἀγάπη", "πίστις", "ἐλπίς",
    "χάρις", "δόξα", "ὄνομα", "αἰών", "ἡμέρα", "νύξ",
    "ἥλιος", "σελήνη", "ἄστρον", "θάλασσα", "ὕδωρ", "πῦρ",
    "ἄρτος", "οἶνος", "ἔλαιον", "αἷμα", "σάρξ", "ὀστοῦν",
    "καιρός", "χρόνος", "ἀριθμός", "ἑβδομάς", "σάββατον",
    "πάσχα", "ἔξοδος", "γένεσις", "ἀριθμοί", "δευτερονόμιον",
    "Ἀκύλας", "Σύμμαχος", "Θεοδοτίων", "Ὠριγένης", "ἑξαπλᾶ",
    "καιγε", "ἀστερίσκος", "ὀβελός",
]

HEBREW_SEATS = [
    ("שבועה", "oath — the Concordance bridge word (LX-36)"),
    ("יהוה", "the Tetragrammaton (LX-17)"),
    ("עלמה", "almah, young woman (LX-18)"),
    ("בתולה", "betulah, virgin (LX-18's other seat)"),
    ("אות", "ot, sign (Isa 7:14's Hebrew sign-word)"),
    ("תורה", "Torah"),
    ("אלהים", "Elohim"),
    ("אדני", "Adonai"),
    ("שלום", "shalom"),
    ("חכמה", "hokhmah, wisdom"),
    ("משיח", "mashiah, anointed"),
    ("ישראל", "Israel"),
    ("משה", "Moshe"),
    ("דוד", "David"),
    ("אברהם", "Avraham"),
    ("יצחק", "Yitzhaq"),
    ("יעקב", "Yaakov"),
    ("אדם", "Adam"),
    ("נח", "Noah"),
    ("שבת", "Shabbat"),
]

ENGLISH_SEATS = [
    "SEPTUAGINT", "SEVENTY", "ARISTEAS", "PTOLEMY", "PHAROS",
    "ALEXANDRIA", "VIRGIN", "SIGN", "OATH", "LORD", "GOD",
    "ISAIAH", "JEREMIAH", "DANIEL", "ESTHER", "PSALMS",
    "PENTATEUCH", "TORAH", "HEBREW", "GREEK", "AQUILA",
    "SYMMACHUS", "THEODOTION", "ORIGEN", "HEXAPLA",
    "VATICANUS", "SINAITICUS", "ALEXANDRINUS", "SWETE",
    "RAHLFS", "KAIGE", "EMMANUEL",
]

PHRASES = [
    "ἐν ἀρχῇ ἐποίησεν ὁ θεός",
    "ἄκουε Ἰσραήλ κύριος ὁ θεὸς ἡμῶν κύριος εἷς ἐστιν",
    "ἰδοὺ ἡ παρθένος ἐν γαστρὶ λήμψεται",
    "ἐγώ εἰμι ὁ ὤν",
    "κύριος ὁ θεός",
    "καὶ ἐγένετο",
    "οὗτος ὁ ψαλμὸς ἰδιόγραφος εἰς Δαυείδ",
]


def english_ordinal(word):
    return sum(ord(c) - 64 for c in word.upper() if c.isalpha())


def main():
    lines = []

    def emit(s=""):
        lines.append(s)
        print(s)

    emit("THE SEPTUAGINT — PONTIFEX WEIGHING (three banks)")
    emit("=" * 64)
    emit("\nGREEK ISOPSEPHY (ATTESTED bank)")
    greek = {}
    for w in GREEK_SEATS:
        v = sum(weigh_greek(part) for part in w.split())
        greek[w] = v
        emit(f"  {w} = {v}")
    by_value = defaultdict(list)
    for w, v in greek.items():
        by_value[v].append(w)
    emit("\nINTERNAL AGREEMENTS (Greek bank, finds)")
    for v in sorted(by_value):
        if len(by_value[v]) > 1:
            emit(f"  {v} = {' = '.join(by_value[v])}")
    emit("\nNAMED-SEAT DISTANCES (93 / 77 / 436 / 383)")
    for target in (93, 77, 436, 383):
        exact = [w for w, v in greek.items() if v == target]
        near = [(w, v) for w, v in greek.items()
                if 0 < abs(v - target) <= 2]
        emit(f"  {target}: exact {exact or 'none'}; "
             f"within 2 {near or 'none'}")

    emit("\nHEBREW BANK (mispar hechrechi, ATTESTED) — bridge seats")
    hebrew = {}
    for w, gloss in HEBREW_SEATS:
        v = weigh_hebrew(w)
        hebrew[w] = v
        emit(f"  {w} ({gloss}) = {v}")
    emit("\nBRIDGES (shared numbers across honest banks — finds)")
    for hw, hv in hebrew.items():
        for gw, gv in greek.items():
            if hv == gv:
                emit(f"  {hv} = {gw} (Greek) = {hw} (Hebrew)")

    emit("\nENGLISH ORDINAL (DERIVED bridge court)")
    eng = {}
    for w in ENGLISH_SEATS:
        eng[w] = english_ordinal(w)
        emit(f"  {w} = {eng[w]}")
    by_e = defaultdict(list)
    for w, v in eng.items():
        by_e[v].append(w)
    for v in sorted(by_e):
        if len(by_e[v]) > 1:
            emit(f"  agreement {v} = {' = '.join(by_e[v])}")
    for target in (93, 77, 436):
        exact = [w for w, v in eng.items() if v == target]
        emit(f"  {target}: exact {exact or 'none'}")

    emit("\nFORMULA PHRASES (sums of words)")
    for p in PHRASES:
        parts = [weigh_greek(w) for w in p.split()]
        emit(f"  {p} = {sum(parts)} ({'+'.join(map(str, parts))})")

    (HERE / "pontifex_weighing_output.txt").write_text(
        "\n".join(lines) + "\n", encoding="utf-8")
    emit("\nWROTE pontifex_weighing_output.txt")


if __name__ == "__main__":
    main()

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
