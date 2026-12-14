#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — the house gematria doctrine, seated 2026-10-07.
#
# PONTIFEX_WEIGHING.PY — Source 4 of the Europe Traditions Audit
# Program: Virgil's Aeneid and Lucretius' De Rerum Natura. The
# seat-words weighed letter by letter in Latin's own two banks:
# ordinal A=1..Z=26 (ATTESTED house seat, the working Latin
# table) and Agrippa, De occulta philosophia II.xix (ATTESTED;
# J=I=9, U=V=200, W absent), both imported from pontifex.tables,
# the one source of truth. Greek kin weighed in Greek isopsephy
# (ATTESTED) and English names in English ordinal (DERIVED) for
# the bridge courts — each word in its own tongue; a shared
# number across honest banks is a FIND, never doctrine by a
# bench's own authority.
#
# MECHANISM: folding as published in CORPUS-SEAT SIV (classical
# 23; U seats as V, J as I before weighing, printed). Named-seat
# distances to the house numbers 93 / 77 / 436 print whether
# exact, near, or absent — absence is a finding, as Sources 1-3
# printed theirs. VL-36 (the bridge seat) recomputes here.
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

import unicodedata
from collections import defaultdict
from pathlib import Path

from latin_corpus import fold, weigh_agrippa, weigh_ordinal

HERE = Path(__file__).resolve().parent

LATIN_SEATS = [
    # the frame: poets, poems, offices
    "VERGILIVS", "VIRGILIVS", "LVCRETIVS", "AENEIS", "AENEAS",
    "NATVRA", "RERVM", "ARMA", "VIRVMQVE", "CANO", "EPOS",
    "CARMEN", "POETA", "FABVLA",
    # Aeneid seats
    "DIDO", "CARTHAGO", "TROIA", "ROMA", "ITALIA", "ANCHISES",
    "AVGVSTVS", "MARCELLVS", "SIBYLLA", "RAMVS", "AVREVS",
    "SORTES", "PIETAS", "PIVS", "FVROR", "IRA", "FATVM", "FATA",
    "IVNO", "VENVS", "IVPPITER", "NEPTVNVS", "TVM", "TVRNVS",
    "LAVINIA", "CREVSA", "ASCANIVS", "IVLVS", "PALINVRVS",
    "CAMILLA", "EVANDER", "CLYPEVS", "ACTIVM", "VMbrae".upper(),
    "ELYSIVM", "TARTARVS", "LETHE", "STYX", "CHARON",
    # Lucretius seats
    "PRIMORDIA", "CORPORA", "ATOMVS", "INANE", "VACVVM",
    "CLINAMEN", "SIMVLACRA", "ANIMA", "ANIMVS", "MORS",
    "RELIGIO", "EPICVRVS", "MEMMIVS", "VOLVPTAS", "GENETRIX",
    "AENEADVM", "PESTIS", "PLAGA", "SEMEN", "SEMINA", "DECLINATIO",
    "FOEDERA", "NATVRAE", "RATIO", "LVX", "TENEBRAE", "MACHINA",
    # transmission seats
    "OBLONGVS", "QVADRATVS", "POGGIVS", "CICERO", "HIERONYMVS",
    "VARIVS", "TVCCA", "DONATVS", "SERVIVS", "GREENOVGH",
]

# Greek kin, weighed in Greek isopsephy (their own tongue).
GREEK_SEATS = ["Αἰνείας", "Ἀφροδίτη", "Ἔρως", "ἄτομος", "κενόν",
               "εἴδωλον", "ψυχή", "θάνατος", "Ἐπίκουρος", "Ῥώμη",
               "Τροία", "Καρχηδών", "Διδώ", "Σίβυλλα", "κλῖμαξ"]
ISOPSEPHY = dict(zip("αβγδεϛζηθικλμνξοπϟρστυφχψωϡ",
                     [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 20, 30, 40,
                      50, 60, 70, 80, 90, 100, 200, 300, 400,
                      500, 600, 700, 800, 900]))

ENGLISH_SEATS = [
    "VIRGIL", "LUCRETIUS", "AENEID", "DIDO", "CARTHAGE", "ROME",
    "AUGUSTUS", "SIBYL", "GOLDEN", "BOUGH", "ATOM", "VOID",
    "SWERVE", "CLINAMEN", "SIMULACRA", "VENUS", "PLAGUE",
    "POGGIO", "CICERO", "JEROME", "DANTE", "EPICURUS", "MEMMIUS",
    "OBLONGUS", "QUADRATUS", "SORTES", "PIETY", "FURY", "FATE",
]

PHRASES = [
    "ARMA VIRVMQVE CANO",
    "AENEADVM GENETRIX HOMINVM DIVOMQVE VOLVPTAS",
    "TANTAE MOLIS ERAT ROMANAM CONDERE GENTEM",
    "ITALIAM NON SPONTE SEQVOR",
    "TV REGERE IMPERIO POPVLOS ROMANE MEMENTO",
    "PARCERE SVBIECTIS ET DEBELLARE SVPERBOS",
    "EXIGVVM CLINAMEN PRINCIPIORVM",
    "NIL IGITVR MORS EST AD NOS",
    "HVMANA ANTE OCVLOS FOEDE CVM VITA IACERET",
]


def weigh_greek(word):
    w = unicodedata.normalize("NFD", word.lower())
    w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    return sum(ISOPSEPHY[c] for c in w.replace("ς", "σ")
               if c in ISOPSEPHY)


def english_ordinal(word):
    return sum(ord(c) - 64 for c in word.upper() if c.isalpha())


def main():
    lines = []

    def emit(s=""):
        lines.append(s)
        print(s)
    emit("PONTIFEX — THE AENEID AND DE RERVM NATVRA")
    emit("=" * 64)
    emit("\nLATIN SEATS (ordinal / Agrippa):")
    ord_map, agr_map = defaultdict(list), defaultdict(list)
    for w in LATIN_SEATS:
        o, a = weigh_ordinal(w), weigh_agrippa(w)
        ord_map[o].append(w)
        agr_map[a].append(w)
        emit(f"  {w:<14} ordinal {o:>5}   Agrippa {a:>5}")
    emit("\nAGREEMENTS, ordinal bank:")
    for v in sorted(ord_map):
        if len(ord_map[v]) > 1:
            emit(f"  {v} = {' = '.join(ord_map[v])}")
    emit("AGREEMENTS, Agrippa bank:")
    for v in sorted(agr_map):
        if len(agr_map[v]) > 1:
            emit(f"  {v} = {' = '.join(agr_map[v])}")
    emit("\nNAMED-SEAT DISTANCES (93 / 77 / 436):")
    for target in (93, 77, 436):
        for name, mp in (("ordinal", ord_map), ("Agrippa", agr_map)):
            near = [(abs(v - target), v, ws) for v, ws in mp.items()
                    if abs(v - target) <= 2]
            emit(f"  {target} {name}: " +
                 ("; ".join(f"{v} {'/'.join(ws)} (d={d})"
                            for d, v, ws in sorted(near))
                  or "none within distance 2"))
    emit("\nGREEK KIN (isopsephy, their own tongue):")
    for w in GREEK_SEATS:
        emit(f"  {w:<12} {weigh_greek(w)}")
    emit("\nENGLISH BRIDGE COURT (ordinal, DERIVED):")
    eng = defaultdict(list)
    for w in ENGLISH_SEATS:
        v = english_ordinal(w)
        eng[v].append(w)
        emit(f"  {w:<12} {v}")
    for v in sorted(eng):
        if len(eng[v]) > 1:
            emit(f"  AGREEMENT {v} = {' = '.join(eng[v])}")
    emit("\nPHRASES (ordinal / Agrippa):")
    for p in PHRASES:
        emit(f"  {p}  =  {weigh_ordinal(p)} / {weigh_agrippa(p)}")
    (HERE / "pontifex_weighing_output.txt").write_text(
        "\n".join(lines) + "\n", encoding="utf-8")
    emit("\nWROTE pontifex_weighing_output.txt")


if __name__ == "__main__":
    main()

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
