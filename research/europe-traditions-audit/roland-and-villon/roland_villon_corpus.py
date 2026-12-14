#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — house gematria doctrine, 2026-10-07.
#
# ROLAND_VILLON_CORPUS.PY — Europe Source 6 corpus machinery.
# MECHANISM: verse lines are the <poem> lines of the seated
# Wikisource proofread-page wikitext entire (Bedier 1922 Roland
# text pages; Jannet 1876 Villon Testament and Lais pages),
# templates resolved by the published rules below: NumVers
# anchors and em indents dropped as edition furniture, Lettrine
# and sc resolved to their letters, corr resolved to the
# corrected reading. DOCTRINE: edition orthography is the seat —
# accents, j/v, c-cedilla stand as the editions print them and
# fold only by the frozen accent law (CLAIMS-FROZEN); the Oxford
# diplomatic transcription is the orthography witness, counted
# for glyph economy, never folded into the battery. Roland
# counting law, printed: poem-block lines entire, less one bare
# laisse heading (XXVI) and the dotted lacuna lines, are the
# verse-bearing lines; Bedier's own numbering runs to 4002 and
# the parting between numbering and seated lineation prints in
# CORPUS-SEAT, never silently reconciled.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 22° 40' Sagittarius, Luna in 23° 34' Aquarius,
# dies Lunae, Moon 10 / Day 18, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================
import pathlib
import re
import unicodedata

HERE = pathlib.Path(__file__).resolve().parent
FR26 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"  # French recitation order
# Agrippa's Latin bank (De occulta philosophia II.xix, Source 4
# precedent) applied to French letters, tier DERIVED; W carries
# no Agrippa value and stands unseated in the VALUE arm, dropped
# and counted (Source 5 empty-chair form).
AGRIPPA = dict(zip("ABCDEFGHIKLMNOPQRSTVXYZ",
                   [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 20, 30, 40, 50,
                    60, 70, 80, 90, 100, 200, 300, 400, 500]))
AGRIPPA.update({"J": 9, "U": 200, "W": None})
ORDINAL = {c: i + 1 for i, c in enumerate(FR26)}

FILES = {
    "roland": "roland_bedier1922_pages.txt",
    "oxford": "roland_oxford_transcription_pages.txt",
    "testament": "villon_testament_jannet1876_pages.txt",
    "lais": "villon_lais_jannet1876_pages.txt",
}


def words_of(text):
    # MECHANISM: word = letter run with internal apostrophes;
    # hyphens and punctuation are joints, not letters.
    return re.findall(r"[A-Za-zÀ-ÖØ-öø-ÿŒœÆæ']+", text)


def fold(word):
    # MECHANISM: the frozen accent law — oe/ae ligatures expand,
    # accents strip to base letter, case folds, A-Z kept.
    w = (word.replace("œ", "oe").replace("æ", "ae")
             .replace("Œ", "OE").replace("Æ", "AE"))
    w = unicodedata.normalize("NFD", w.upper())
    return "".join(c for c in w if "A" <= c <= "Z")


def _clean(raw):
    # MECHANISM: template resolution, published entire above.
    s = re.sub(r"\{\{NumVers\|[^}]*\}\}", "", raw)
    s = re.sub(r"\{\{[Ll]ettrine\|([^|}]+)[^}]*\}\}", r"\1", s)
    s = re.sub(r"\{\{sc\|([^}]+)\}\}", r"\1", s)
    s = re.sub(r"\{\{em\|[^}]*\}\}", "", s)
    s = re.sub(r"\{\{corr\|[^|]*\|([^}]*)\}\}", r"\1", s)
    s = re.sub(r"\{\{[^}]*\}\}", "", s)
    s = re.sub(r"<[^>]+>", "", s)
    return s.strip()


def poem_lines(key):
    # MECHANISM: every non-empty <poem> line of the seated file,
    # in order; headings outside <poem> are not verse lines.
    text = (HERE / "data" / "corpus" / FILES[key]).read_text(
        encoding="utf-8")
    out = []
    for m in re.finditer(r"<poem[^>]*>(.*?)</poem>", text, re.S):
        for raw in m.group(1).splitlines():
            c = _clean(raw)
            if c:
                out.append(c)
    return out


def verse_lines(key):
    # DOCTRINE: Roland's bare laisse heading and dotted lacuna
    # lines carry no verse and sound no notes; they stand
    # counted in the census, silent in the streams.
    return [l for l in poem_lines(key)
            if not re.fullmatch(r"[IVXLCDM]+", l)
            and not set(l) <= set(". ")]


def headings(key):
    # MECHANISM: centred {{c|...}} headings of the edition —
    # huitain numbers, ballade titles, envois — in order.
    text = (HERE / "data" / "corpus" / FILES[key]).read_text(
        encoding="utf-8")
    return re.findall(r"\{\{c\|([^{}]+?)(?:\|[^{}]*)?\}\}", text)


def load_units():
    # MECHANISM: Roland entire in 8 sequential blocks, Testament
    # entire in 4, line-balanced; segments are line-quarters.
    # The Lais is witness seat (census), not a battery unit —
    # scope printed in ABC-ANALYSIS. Frequency Court pools other
    # blocks of the same work (the two strata judge themselves,
    # companion-pool form of Sources 1/4 parted by century).
    units = []
    for key, label, group, n_blocks in (
            ("roland", "Roland", "roland", 8),
            ("testament", "Testament", "testament", 4)):
        lines = verse_lines(key)
        bounds = [round(i * len(lines) / n_blocks)
                  for i in range(n_blocks + 1)]
        for b in range(n_blocks):
            block = lines[bounds[b]:bounds[b + 1]]
            qb = [round(j * len(block) / 4) for j in range(5)]
            segs = [(f"{label} block {b + 1} quarter {j + 1}",
                     [w for l in block[qb[j]:qb[j + 1]]
                      for w in words_of(l)])
                    for j in range(4) if block[qb[j]:qb[j + 1]]]
            units.append({"label": f"{label} block {b + 1}",
                          "group": group, "segments": segs,
                          "lines": len(block)})
    return units


if __name__ == "__main__":
    for key in ("roland", "testament", "lais"):
        pl, vl = poem_lines(key), verse_lines(key)
        words = [w for l in vl for w in words_of(l)]
        letters = sum(len(fold(w)) for w in words)
        print(key, "poem lines", len(pl), "verse lines", len(vl),
              "words", len(words), "letters", letters)

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
