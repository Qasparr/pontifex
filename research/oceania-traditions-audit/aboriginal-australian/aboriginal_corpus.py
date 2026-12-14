#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." -- house gematria doctrine, 2026-10-07.
#
# ABORIGINAL_CORPUS.PY -- Oceania Source 6.
# MECHANISM: seated Grey-1841 headword witness (manifest in
# data/corpus) folded to Grey's own 23-chair inventory, NG one
# chair (Grey: "I have deemed it advisable to give it a place
# as a distinct letter"), unitised by initial letter, segments
# word-quarters (house form).
# DOCTRINE: ORDER deals Grey's alphabetical chairs cyclically;
# VALUE seats Agrippa's Latin bank on Grey's letters, tier
# DERIVED (Agrippa ATTESTED for Latin only); NG = N+G summed
# (ligature law); W unseated in Agrippa though native in the
# witness, dropped and counted. F and S are not Grey chairs
# (his preface: Q is kw, V in one word, C only before H);
# their OCR/loan occurrences drop from the fold and print in
# census. No restricted material is in this seat, by gate.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism -- Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
# =====================================================================

import json
import re
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
CORPUS = HERE / "data" / "corpus"

# DOCTRINE: Grey's chairs in his alphabetical order, NG seated
# after N (the digraph he prints as a distinct letter; entries
# file under N in his book, the parting printed in TABVLA).
# NG rides internally as the single glyph Ŋ so the stream
# machinery sees one letter where Grey seats one letter; every
# printed face renders it NG.
NG = "Ŋ"
GREY23 = ["A", "B", "C", "D", "E", "G", "H", "I", "J", "K", "L",
          "M", "N", NG, "O", "P", "Q", "R", "T", "U", "V", "W",
          "Y"]
DISPLAY = {NG: "NG"}
ORDINAL = {ch: i + 1 for i, ch in enumerate(GREY23)}
AGRIPPA_LATIN = {
    "A": 1, "B": 2, "C": 3, "D": 4, "E": 5, "F": 6, "G": 7,
    "H": 8, "I": 9, "K": 10, "L": 20, "M": 30, "N": 40, "O": 50,
    "P": 60, "Q": 70, "R": 80, "S": 90, "T": 100, "U": 200,
    "V": 200, "X": 300, "Y": 400, "Z": 500, "J": 9,
}
AGRIPPA = {ch: AGRIPPA_LATIN[ch] for ch in GREY23
           if ch in AGRIPPA_LATIN}
AGRIPPA[NG] = 47  # N+G summed, ligature law, printed
# W deliberately absent: no Agrippa value, though w is a
# native chair in the witness. Dropped from VALUE, counted.


def fold(text):
    """MECHANISM: Grey fold of record. Uppercase; NG digraph
    seats as the one NG chair; hyphens/spaces are joints and
    drop; letters outside GREY23 (f, s, x, z and OCR residue)
    drop and are counted in census, never folded in silently."""
    text = text.upper()
    out, i = [], 0
    while i < len(text):
        if text.startswith("NG", i):
            out.append(NG)
            i += 2
            continue
        if text[i] in GREY23:
            out.append(text[i])
        i += 1
    return "".join(out)


def words_of(text):
    """MECHANISM: word = maximal letter run with at least one
    GREY23 letter folded. Headword joints split syllable forms
    exactly as Grey hyphenated them; the fold rejoins."""
    raw = re.findall(r"[^\W\d_]+", text, flags=re.UNICODE)
    return [w for w in raw if fold(w)]


def load_manifest():
    return json.loads((CORPUS / "manifest.json").read_text(
        encoding="utf-8"))


def load_units():
    """MECHANISM: units = 10 interleaved strata of the whole
    headword list (every 10th headword, offset by stratum).
    DOCTRINE: alphabetical order is Grey's filing system, not
    the tongue's; initial-letter units would manufacture a
    frequency parting out of the filing cabinet. Interleaving
    seats each unit across the whole alphabet so the Frequency
    Court tests notation, not filing. Segments word-quarters."""
    man = load_manifest()
    words = []
    for r in man["witness"]:
        text = (CORPUS / r["file"]).read_text(encoding="utf-8")
        words.extend(words_of(text))
    units = []
    for k in range(10):
        stratum = words[k::10]
        n = len(stratum)
        segs = []
        for q in range(4):
            a, b = q * n // 4, (q + 1) * n // 4
            segs.append((f"Grey stratum {k+1} q{q+1}",
                         stratum[a:b]))
        units.append((f"Grey stratum {k+1}", segs))
    return units


def census():
    """MECHANISM: recomputed census -- headwords, folded
    letters, glyph seats (NG, W, Q, V, C/H), dropped foreign
    letters, named seats from Grey's own tables."""
    man = load_manifest()
    words, letters, foreign = [], Counter(), Counter()
    for r in man["witness"]:
        text = (CORPUS / r["file"]).read_text(encoding="utf-8")
        for line in text.splitlines():
            if not line.strip():
                continue
            words.append(line.strip())
            letters.update(fold(line))
            for ch in line.upper():
                if ch.isalpha() and ch not in GREY23:
                    foreign[ch] += 1
    print(f"witness: {len(man['witness'])} initial groups, "
          f"{len(words)} headwords, "
          f"{sum(letters.values())} folded letters")
    print("  LETTERS", [(DISPLAY.get(ch, ch), letters.get(ch, 0))
                        for ch in GREY23])
    print(f"  NG chairs {letters.get(NG,0)} · W "
          f"{letters.get('W',0)} · Q {letters.get('Q',0)} · "
          f"V {letters.get('V',0)} · foreign dropped "
          f"{dict(foreign)}")
    folded = Counter(fold(w) for w in words)
    for seat in ("BOOLA", "GOODJAL", "WARRING", "KALLA",
                 "YOONGAR", "MEERRA", "BAL", "NGALLEE"):
        if folded.get(fold(seat)):
            print(f"  seat {seat}: {folded[fold(seat)]}")


if __name__ == "__main__":
    census()
    units = load_units()
    print(f"units {len(units)}: {[u[0] for u in units]}")

# =====================================================================
# 93 -- Live, Love, and let Love, Live.
# =====================================================================
