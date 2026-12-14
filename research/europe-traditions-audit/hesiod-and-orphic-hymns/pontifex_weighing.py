#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — the house gematria doctrine, seated 2026-10-07.
#
# PONTIFEX_WEIGHING.PY — Source 2, Europe Traditions: Hesiod's
# Theogony (Works and Days witness) and the Orphic Hymns.
# DOCTRINE: each word weighed in its own tongue. Greek words in
# the Greek isopsephy bank (ATTESTED: alpha 1, beta 2, gamma 3,
# delta 4, epsilon 5, digamma 6, zeta 7, eta 8, theta 9, iota
# 10, kappa 20, lambda 30, mu 40, nu 50, xi 60, omicron 70, pi
# 80, koppa 90, rho 100, sigma 200, tau 300, upsilon 400, phi
# 500, chi 600, psi 700, omega 800, sampi 900) — the same bank
# Source 1 seated, its three numeral-only chairs (digamma,
# koppa, sampi) standing empty in these corpora as in Homer's
# (HO-35). English names in English ordinal (native for
# English), printed DERIVED as a bridge court, never as the
# poems' bank. Agreements are finds; near misses print at their
# distances; tiers ride every value.
# MECHANISM: fold (case, diacritics, final sigma) then sum.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 22° 38' Sagittarius (262° 38' ecliptical), Luna in
# 23° 14' Aquarius (323° 14' ecliptical), dies Lunae,
# Moon 10 / Day 18 of 28, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================
import unicodedata
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
VAL = dict(zip("αβγδεϛζηθικλμνξοπϟρστυφχψωϡ",
               [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 20, 30, 40, 50,
                60, 70, 80, 90, 100, 200, 300, 400, 500, 600,
                700, 800, 900]))


def fold(w):
    w = unicodedata.normalize("NFD", w.lower())
    return "".join(c for c in w
                   if unicodedata.category(c) != "Mn").replace("ς", "σ")


def iso(w):
    return sum(VAL[c] for c in fold(w) if c in VAL)


def eng(w):
    return sum(ord(c) - 64 for c in w.upper() if c.isalpha())


# DOCTRINE: the seat-words are the two corpora's own load-bearing
# names and nouns — Hesiod's first things and succession seats,
# the Muses entire, Pandora's two tellings, the Orphic frame and
# its first powers — weighed in the tongue that made them.
GREEK = ("Ἡσίοδος Θεογονία Ἔργα Ἡμέραι Ὀρφεύς Μουσαῖος "
         "Ὀρφικοί ὕμνοι ὕμνος θυηπολίη θυμίαμα μύστης "
         "Χάος Γαῖα Τάρταρος Ἔρως Νύξ Ἔρεβος Αἰθήρ Ἡμέρη "
         "Οὐρανός Κρόνος Ζεύς Ῥέα Τιτᾶνες Ὠκεανός Τηθύς "
         "Κοῖος Κρεῖος Ὑπερίων Ἰαπετός Θεία Φοίβη Μνημοσύνη "
         "Προμηθεύς Ἐπιμηθεύς Πανδώρα Ἐλπίς πίθος πῦρ "
         "Μοῦσα Μοῦσαι Κλειώ Εὐτέρπη Θάλεια Μελπομένη "
         "Τερψιχόρη Ἐρατώ Πολύμνια Οὐρανία Καλλιόπη "
         "Ἑλικών Ἄσκρη Κύμη Πέρσης ποιμήν ἀοιδός "
         "Ἑκάτη Προθυραία Πρωτογόνος Φάνης Διόνυσος Βάκχος "
         "Σαβάζιος Λικνίτης Περικιόνιος Ἵππα Μίση "
         "Περσεφόνη Φερσεφόνη Δήμητηρ Ἀθηνᾶ Ἀπόλλων Ἄρτεμις "
         "Ποσειδῶν Ἥρα Ἑστία Ἑρμῆς Ἀφροδίτη Ἄρης Ἥφαιστος "
         "Ἀσκληπιός Ὑγεία Τύχη Δαίμων Ὕπνος Ὄνειρος Θάνατος "
         "Νέμεσις Δίκη Δικαιοσύνη Νόμος Μοῖραι Χάριτες "
         "Ἐρινύες Εὐμενίδες Κουρῆτες Κορύβας Νύμφαι Πάν "
         "Ἡρακλῆς Πλούτων Θέμις Ὧραι Σεμέλη Ἄδωνις "
         "γένος γυνή κακόν ἀγαθόν δῶρον κλέος ἀλήθεια ψεῦδος "
         "θεός θεά δαίμων μάκαρ θνητός ἀθάνατος οὐρανός "
         "θάλασσα ἥλιος σελήνη ἄστρον φύσις ψυχή θυμός νόος "
         "λόγος μῦθος ἔπος ἀοιδή κλῦθι ἐλθέ").split()
PHRASES = ["Μουσάων Ἑλικωνιάδων ἀρχώμεθʼ ἀείδειν",
           "ποιμένες ἄγραυλοι κάκʼ ἐλέγχεα γαστέρες οἶον",
           "καλὸν κακόν",
           "πατὴρ ἀνδρῶν τε θεῶν τε",
           "Μάνθανε δή Μουσαῖε θυηπολίην περισέμνην",
           "κλῦθί μοι ὦ πολύσεμνε θεά"]
ENGLISH = ["HESIOD", "THEOGONY", "ORPHEUS", "MUSAEUS", "CHAOS",
           "GAIA", "EROS", "ZEUS", "KRONOS", "OURANOS",
           "PROMETHEUS", "PANDORA", "MUSE", "MUSES", "CALLIOPE",
           "DIONYSOS", "BACCHUS", "HEKATE", "PROTOGONOS",
           "PHANES", "NYX", "THANATOS", "HYPNOS", "ASKRA",
           "HELICON", "PERSES"]


def main():
    lines = ["HESIOD AND THE ORPHIC HYMNS — PONTIFEX WEIGHING "
             "(Greek isopsephy, ATTESTED)", "=" * 64]
    by_value = defaultdict(list)
    seen = []
    for w in GREEK:
        if w in seen:
            continue
        seen.append(w)
        v = iso(w)
        by_value[v].append(w)
        lines.append(f"{w} ({fold(w)}) = {v}")
    lines.append("\n-- internal agreements (finds, ATTESTED bank) --")
    for v in sorted(by_value):
        if len(by_value[v]) > 1:
            lines.append(f"{v} = " + " = ".join(by_value[v]))
    lines.append("\n-- formula phrases (sum of words) --")
    for p in PHRASES:
        lines.append(f"{p} = {sum(iso(w) for w in p.split())} "
                     f"({' + '.join(str(iso(w)) for w in p.split())})")
    lines.append("\n-- English ordinal bridge court (DERIVED) --")
    eby = defaultdict(list)
    for w in ENGLISH:
        eby[eng(w)].append(w)
        lines.append(f"{w} = {eng(w)}")
    for v in sorted(eby):
        if len(eby[v]) > 1:
            lines.append(f"AGREEMENT {v} = " + " = ".join(eby[v]))
    lines.append("\n-- named-seat distances (93 / 77 / 436) --")
    for w in seen:
        for seat in (93, 77, 436):
            if abs(iso(w) - seat) <= 1:
                lines.append(f"{w} = {iso(w)} (distance "
                             f"{abs(iso(w) - seat)} from {seat})")
    out = "\n".join(lines) + "\n"
    (HERE / "pontifex_weighing_output.txt").write_text(
        out, encoding="utf-8")
    print(out)


if __name__ == "__main__":
    main()

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
