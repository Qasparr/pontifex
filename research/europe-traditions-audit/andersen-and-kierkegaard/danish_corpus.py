#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — house gematria doctrine, 2026-10-07.
#
# DANISH_CORPUS.PY — Europe Source 8 (FINAL), Andersen and
# Kierkegaard. MECHANISM: seated Wikisource DA texts (manifest in
# data/corpus) cleaned of Wikisource furniture by printed rules,
# folded to the Danish 29-letter inventory, unitised (Andersen
# tale = unit; Enten-Eller subpage = unit; segments word-quarters,
# house form). DOCTRINE: bank law frozen in CLAIMS-FROZEN —
# ORDER-29 æøå at end; VALUE Agrippa-on-Danish DERIVED (æ=a+e=6
# ligature law, ø=o=50 stroke law, å=a=1 ring law, W unseated
# foreign chair); aa in period dress sounds as two a-letters,
# counted, never folded to å silently.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 22° 41' Sagittarius, Luna in 23° 47' Aquarius,
# dies Lunae, Moon 10 / Day 18, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================

import json, re, unicodedata
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
CORPUS = HERE / "data" / "corpus"

# DOCTRINE: the Danish seats. DA29 is the tongue's recitation
# order (æ ø å last, that order). Agrippa Latin ATTESTED for
# Latin (Source 4); on Danish DERIVED (Sources 5-7 precedent).
DA29 = "ABCDEFGHIJKLMNOPQRSTUVWXYZÆØÅ"
ORDINAL = {ch: i + 1 for i, ch in enumerate(DA29)}
AGRIPPA_LATIN = {
    "A": 1, "B": 2, "C": 3, "D": 4, "E": 5, "F": 6, "G": 7,
    "H": 8, "I": 9, "K": 10, "L": 20, "M": 30, "N": 40, "O": 50,
    "P": 60, "Q": 70, "R": 80, "S": 90, "T": 100, "U": 200,
    "V": 200, "X": 300, "Y": 400, "Z": 500, "J": 9,
}
AGRIPPA = dict(AGRIPPA_LATIN)
# æ ligature a+e summed; ø stroke over o; å ring over a.
AGRIPPA.update({"Æ": 6, "Ø": 50, "Å": 1})
# W deliberately absent: no Agrippa value, foreign chair in
# Danish. Dropped from VALUE and counted.


def fold(text):
    """MECHANISM: Danish fold of record. Case folded up (capital
    nouns are dress); accents stripped to base (é->e, diacritic
    dress, freeze law); everything outside DA29 dropped. aa is
    NOT folded to å — period dress sounds two a-letters."""
    text = unicodedata.normalize("NFD", text)
    out = []
    for ch in text:
        if unicodedata.category(ch) == "Mn":
            continue
        up = ch.upper()
        if up in DA29:
            out.append(up)
    return "".join(out)


def words_of(text):
    """MECHANISM: word = maximal letter run with at least one
    DA29 letter folded. Hyphens/apostrophes are joints."""
    raw = re.findall(r"[^\W\d_]+", text, flags=re.UNICODE)
    return [w for w in raw if fold(w)]


FURNITURE = ("Public domain", "djvu", "Dette værk er ikke",
             "Udgivet første gang", "HCA-nummer", "→",
             "Kategori:", "ikke beskyttet")


def clean(text):
    """MECHANISM: drop Wikisource furniture lines (licence box,
    djvu index lines, navigation, HCA apparatus head) — rules
    printed, text otherwise untouched."""
    lines = [ln for ln in text.splitlines()
             if not any(f in ln for f in FURNITURE)]
    return "\n".join(lines)


def load_manifest():
    return json.loads((CORPUS / "manifest.json").read_text(
        encoding="utf-8"))


def load_units():
    """MECHANISM: units = 17 seated Andersen tales + 13
    Enten-Eller seats (title/Forord + subpages); segments =
    word-quarters (house form). Labels carry the group seat."""
    man = load_manifest()
    units = []
    for group, key in (("Andersen", "andersen"),
                       ("Kierkegaard", "kierkegaard")):
        for r in man[key]:
            if r["status"] != "SEATED":
                continue
            text = clean((CORPUS / r["file"]).read_text(
                encoding="utf-8"))
            words = words_of(text)
            n = len(words)
            segs = []
            for q in range(4):
                a, b = q * n // 4, (q + 1) * n // 4
                segs.append((f"{r['title']} q{q+1}", words[a:b]))
            units.append((f"{group}: {r['title']}", segs))
    return units


def census():
    """MECHANISM: recomputed census per seated scope — words,
    letters, glyph seats (æ/ø/å/aa/w), named seats."""
    man = load_manifest()
    for group, key in (("Andersen", "andersen"),
                       ("Kierkegaard", "kierkegaard")):
        seated = [r for r in man[key] if r["status"] == "SEATED"]
        failed = [r for r in man[key] if r["status"] != "SEATED"]
        words, letters = [], Counter()
        aa = 0
        for r in seated:
            text = clean((CORPUS / r["file"]).read_text(
                encoding="utf-8"))
            ws = words_of(text)
            words.extend(ws)
            aa += len(re.findall(r"aa", text, flags=re.I))
            for w in ws:
                letters.update(fold(w))
        print(f"{group}: {len(seated)} seats, {len(failed)} "
              f"failed {[r['title'] for r in failed]}")
        print(f"  words {len(words)} letters {sum(letters.values())}")
        print("  LETTERS", [(ch, letters.get(ch, 0)) for ch in DA29])
        print(f"  aa digraphs {aa} · å glyphs {letters.get('Å',0)}"
              f" · w letters {letters.get('W',0)}")
        folded = Counter(fold(w) for w in words)
        for seat in ("ÆLLING", "SVANE", "HAVFRUE", "KEISER",
                      "ENTEN", "ELLER", "AESTHETISK", "ÆSTHETISK",
                      "ETHISK", "KJÆRLIGHED", "ANGEST", "GUD",
                      "VICTOR", "EREMITA", "WILHELM", "CORDELIA",
                      "JOHANNES", "DIA PSALMATA".replace(" ", ""),
                      "FORFØRERENS", "DAGBOG", "ANDERSEN",
                      "KIERKEGAARD", "BØRN", "EVENTYR"):
            if folded.get(seat):
                print(f"  seat {seat}: {folded[seat]}")


if __name__ == "__main__":
    census()
    units = load_units()
    print(f"units {len(units)}: {[u[0] for u in units]}")
