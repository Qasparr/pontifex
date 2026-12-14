#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — house gematria doctrine, 2026-10-07.
#
# YORUBA_CORPUS.PY — Africa Source 4, Yoruba: the Ifa corpus.
# MECHANISM: seated Yoruba Wikipedia tongue-witness texts
# (manifest in data/corpus) folded to the Yoruba 25-letter
# inventory, unitised (article = unit; segments word-quarters,
# house form). DOCTRINE: bank law frozen in CLAIMS-FROZEN —
# ORDER-25 dictionary order, gb one chair; VALUE Agrippa-on-
# Yoruba DERIVED (subdot = base value, collapse printed;
# gb = g+b summed; W unseated though native, dropped and
# counted). Tone marks fold away as suprasegmental dress and
# are counted in census, never merged into letter identity.
# The written n of nasal vowels sounds as letter n; the
# phoneme seat parts and prints (YI-24).
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================

import json
import re
import unicodedata
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
CORPUS = HERE / "data" / "corpus"

# DOCTRINE: the Yoruba seats. YO25 is the tongue's dictionary
# order (gb after g as one chair; subdots after base letters).
# GB rides internally as the single glyph Ɓ so the stream
# machinery sees one letter where the tongue seats one letter;
# every printed face renders it GB. Agrippa Latin ATTESTED for
# Latin; on Yoruba DERIVED (Europe Sources 5-8 precedent).
GB = "Ɓ"
YO25 = ["A", "B", "D", "E", "Ẹ", "F", "G", GB, "H", "I", "J",
        "K", "L", "M", "N", "O", "Ọ", "P", "R", "S", "Ṣ", "T",
        "U", "W", "Y"]
DISPLAY = {GB: "GB"}
ORDINAL = {ch: i + 1 for i, ch in enumerate(YO25)}
AGRIPPA_LATIN = {
    "A": 1, "B": 2, "C": 3, "D": 4, "E": 5, "F": 6, "G": 7,
    "H": 8, "I": 9, "K": 10, "L": 20, "M": 30, "N": 40, "O": 50,
    "P": 60, "Q": 70, "R": 80, "S": 90, "T": 100, "U": 200,
    "V": 200, "X": 300, "Y": 400, "Z": 500, "J": 9,
}
AGRIPPA = {ch: AGRIPPA_LATIN[ch] for ch in YO25
           if ch in AGRIPPA_LATIN}
# Subdot = base value (diacritic law; collapse printed);
# gb = g+b summed (ligature law).
AGRIPPA.update({"Ẹ": 5, "Ọ": 50, "Ṣ": 90, GB: 9})
# W deliberately absent: no Agrippa value, though w is a
# native Yoruba letter entire. Dropped from VALUE, counted.

SUBDOT = {"E": "Ẹ", "O": "Ọ", "S": "Ṣ"}


def fold(text):
    """MECHANISM: Yoruba fold of record. NFD; combining dot
    below (U+0323) promotes e/o/s to the subdot letter; tone
    marks (acute/grave/macron) are dress and drop; gb digraph
    (any case) seats as the one GB chair; letters outside
    YO25 (c q v x z and all foreign) drop. Returns the folded
    letter string (GB as Ɓ)."""
    text = unicodedata.normalize("NFD", text)
    out = []
    i = 0
    while i < len(text):
        ch = text[i]
        up = ch.upper()
        # gb digraph: g followed (after any tone marks on g,
        # which Yoruba does not write) directly by b.
        if up == "G" and i + 1 < len(text) \
                and text[i + 1].upper() == "B":
            out.append(GB)
            i += 2
            continue
        if up in YO25 or up in SUBDOT:
            # look ahead for combining dot below
            j = i + 1
            dotted = False
            while j < len(text) and \
                    unicodedata.category(text[j]) == "Mn":
                if text[j] == "̣":
                    dotted = True
                j += 1
            if dotted and up in SUBDOT:
                out.append(SUBDOT[up])
            elif up in YO25:
                out.append(up)
            i = j
            continue
        i += 1
    return "".join(out)


def words_of(text):
    """MECHANISM: word = maximal letter run with at least one
    YO25 letter folded. Hyphens/apostrophes are joints."""
    raw = re.findall(r"[^\W\d_]+", text, flags=re.UNICODE)
    return [w for w in raw if fold(w)]


def load_manifest():
    return json.loads((CORPUS / "manifest.json").read_text(
        encoding="utf-8"))


def load_units():
    """MECHANISM: units = seated witness articles; segments =
    word-quarters (house form). Group seat is the one witness
    corpus entire — Frequency Court pools other units."""
    man = load_manifest()
    units = []
    for r in man["witness"]:
        if r["status"] != "SEATED":
            continue
        text = (CORPUS / r["file"]).read_text(encoding="utf-8")
        words = words_of(text)
        n = len(words)
        segs = []
        for q in range(4):
            a, b = q * n // 4, (q + 1) * n // 4
            segs.append((f"{r['title']} q{q+1}", words[a:b]))
        units.append((f"Yoruba witness: {r['title']}", segs))
    return units


def census():
    """MECHANISM: recomputed census — words, letters, glyph
    seats (subdots, gb, w, foreign c/q/v/x/z), tone-mark
    counts, named seats."""
    man = load_manifest()
    seated = [r for r in man["witness"]
              if r["status"] == "SEATED"]
    failed = [r for r in man["witness"]
              if r["status"] != "SEATED"]
    words, letters = [], Counter()
    foreign, tones = Counter(), Counter()
    for r in seated:
        text = (CORPUS / r["file"]).read_text(encoding="utf-8")
        ws = words_of(text)
        words.extend(ws)
        for w in ws:
            letters.update(fold(w))
        nfd = unicodedata.normalize("NFD", text)
        for ch in nfd:
            if ch == "́":
                tones["acute-high"] += 1
            elif ch == "̀":
                tones["grave-low"] += 1
            elif ch == "̄":
                tones["macron-mid"] += 1
            elif ch.upper() in "CQVXZ":
                foreign[ch.upper()] += 1
    print(f"witness: {len(seated)} seats, {len(failed)} failed "
          f"{[r['title'] for r in failed]}")
    print(f"  words {len(words)} letters "
          f"{sum(letters.values())}")
    print("  LETTERS", [(DISPLAY.get(ch, ch), letters.get(ch, 0))
                        for ch in YO25])
    print(f"  subdots Ẹ {letters.get('Ẹ',0)} Ọ "
          f"{letters.get('Ọ',0)} Ṣ {letters.get('Ṣ',0)} · "
          f"GB {letters.get(GB,0)} · W {letters.get('W',0)}")
    print(f"  tones {dict(tones)} · foreign {dict(foreign)}")
    folded = Counter(fold(w) for w in words)
    for seat in ("IFÁ", "IFA", "ODÙ", "ODU", "ẸSẸ", "ESE",
                 "Ọ̀RÚNMÌLÀ", "ORUNMILA", "BABALÁWO",
                 "BABALAWO", "YORÙBÁ", "YORUBA", "ÀṢẸ", "ASE",
                 "ÈṢÙ", "ESU", "ÒRÌṢÀ", "ORISA", "OLÓDÙMARÈ",
                 "OLODUMARE", "ÌKÍN", "IKIN", "ẸBỌ", "EBO"):
        key = fold(seat)
        if folded.get(key):
            print(f"  seat {seat} (folded {key}): "
                  f"{folded[key]}")


if __name__ == "__main__":
    census()
    units = load_units()
    print(f"units {len(units)}: {[u[0] for u in units]}")

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
