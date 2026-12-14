#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — house gematria doctrine, 2026-10-07.
#
# LUTHER_FAUST_CORPUS.PY — Europe Source 7 corpus machinery.
# MECHANISM: German fold + banks (frozen in CLAIMS-FROZEN),
# Luther witness segmentation (66-book shelf censused entire;
# NT + Psalms battery core; remainder queued as a number,
# Septuagint precedent), Faust spoken-text extraction from DTA
# TEI (speaker/stage/head/fw excluded from the battery stream,
# counted in census), witness censuses (Septembertestament
# 1522 diplomatic, 1545 archive OCR). Counting law printed in
# CORPUS-SEAT; every number recomputes from the seated files.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 22° 40' Sagittarius, Luna in 23° 41' Aquarius,
# dies Lunae, Moon 10 / Day 18, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================

import re
import unicodedata
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
CORPUS = HERE / "data" / "corpus"
NS = "{http://www.tei-c.org/ns/1.0}"

# DOCTRINE: the German 30-letter inventory, recitation order with
# the four appended chairs (CLAIMS-FROZEN reasoning). Ordinal-30
# is this order counted. Agrippa-on-German is DERIVED (Sources
# 5-6 precedent): umlauts take the base vowel's value, ß takes
# ss summed (2 x 90), W has no Agrippa seat — the empty chair.
DE30 = "ABCDEFGHIJKLMNOPQRSTUVWXYZÄÖÜß"
ORDINAL = {ch: i + 1 for i, ch in enumerate(DE30)}
AGRIPPA_LATIN = {
    "A": 1, "B": 2, "C": 3, "D": 4, "E": 5, "F": 6, "G": 7,
    "H": 8, "I": 9, "K": 10, "L": 20, "M": 30, "N": 40, "O": 50,
    "P": 60, "Q": 70, "R": 80, "S": 90, "T": 100, "U": 200,
    "V": 200, "X": 300, "Y": 400, "Z": 500, "J": 9,
}
AGRIPPA = dict(AGRIPPA_LATIN)
AGRIPPA.update({"Ä": 1, "Ö": 50, "Ü": 200, "ß": 180})
# W deliberately absent: no Agrippa value. Dropped and counted.


def fold(text):
    """MECHANISM: German fold of record. Case folded up; long s
    to s (period allograph, CLAIMS-FROZEN); combining umlaut
    (a + U+0364, the diplomatic seat's dress) composed to ä/ö/ü;
    other combining marks stripped with base kept; ꝛ (r rotunda)
    to r; everything outside DE30 dropped."""
    text = unicodedata.normalize("NFC", text)
    text = text.replace("a\u0364", "ä").replace("o\u0364", "ö")
    text = text.replace("u\u0364", "ü").replace("A\u0364", "Ä")
    text = text.replace("O\u0364", "Ö").replace("U\u0364", "Ü")
    text = text.replace("ſ", "s").replace("ꝛ", "r")
    out = []
    for ch in text:
        if unicodedata.category(ch) == "Mn":
            continue
        up = ch.upper()
        if up in DE30:
            out.append(up)
        elif ch == "ß":
            out.append("ß")
    return "".join(out)


def words_of(text):
    """MECHANISM: word = maximal letter run (German letters incl.
    ſ/ꝛ/combining umlaut) with at least one DE30 letter folded.
    Hyphens and apostrophes are joints, per the freeze."""
    raw = re.findall(r"[^\W\d_]+(?:\u0364[^\W\d_]*)*", text,
                     flags=re.UNICODE)
    return [w for w in raw if fold(w)]


# ---------------------------------------------------------------------
# Luther witness: 66-book shelf, headings of record (the seated
# edition's own TOC titles, body headings identical).
# ---------------------------------------------------------------------
LUTHER_BOOKS = [
    "Das erste Buch Mose", "Das zweite Buch Mose",
    "Das dritte Buch Mose", "Das vierte Buch Mose",
    "Das fünfte Buch Mose", "Das Buch Josua",
    "Das Buch der Richter", "Das Buch Ruth",
    "Das erste Buch Samuel", "Das zweite Buch Samuel",
    "Das erste Buch der Könige", "Das zweite Buch der Könige",
    "Das erste Buch der Chronik", "Das zweite Buch der Chronik",
    "Das Buch Esra", "Das Buch Nehemia", "Das Buch Esther",
    "Das Buch Hiob", "Der Psalter", "Die Sprüche Salomos",
    "Der Prediger Salomo", "Das Hohelied Salomos",
    "Der Prophet Jesaja", "Der Prophet Jeremia",
    "Die Klagelieder Jeremias", "Der Prophet Hesekiel",
    "Der Prophet Daniel", "Der Prophet Hosea", "Der Prophet Joel",
    "Der Prophet Amos", "Der Prophet Obadja", "Der Prophet Jona",
    "Der Prophet Micha", "Der Prophet Nahum", "Der Prophet Habakuk",
    "Der Prophet Zephanja", "Der Prophet Haggai",
    "Der Prophet Sacharja", "Der Prophet Maleachi",
    "Das Evangelium nach Matthäus", "Das Evangelium nach Markus",
    "Das Evangelium nach Lukas", "Das Evangelium nach Johannes",
    "Die Geschichte der Apostel", "Der Brief des Paulus an die Römer",
    "Der erste Brief des Paulus an die Korinther",
    "Der zweite Brief des Paulus an die Korinther",
    "Der Brief des Paulus an die Galater",
    "Der Brief des Paulus an die Epheser",
    "Der Brief des Paulus an die Philipper",
    "Der Brief des Paulus an die Kolosser",
    "Der erste Brief des Paulus an die Thessalonicher",
    "Der zweite Brief des Paulus an die Thessalonicher",
    "Der erste Brief des Paulus an Timotheus",
    "Der zweite Brief des Paulus an Timotheus",
    "Der Brief des Paulus an Titus", "Der Brief des Paulus an Philemon",
    "Der Brief an die Hebräer", "Der Brief des Jakobus",
    "Der erste Brief des Petrus", "Der zweite Brief des Petrus",
    "Der erste Brief des Johannes", "Der zweite Brief des Johannes",
    "Der dritte Brief des Johannes", "Der Brief des Judas",
    "Die Offenbarung Jesu Christi an Johannes",
]
# First-chapter heading anchors (the edition's added headings),
# aligned with LUTHER_BOOKS: some body book headings do not
# print (page-top seat), so the chapter anchor seats the book.
CHAPTER_ANCHORS = [
    "1. Mose 1", "2. Mose 1", "3. Mose 1", "4. Mose 1", "5. Mose 1",
    "Josua 1", "Richter 1", "Ruth 1", "1. Samuel 1", "2. Samuel 1",
    "1. Könige 1", "2. Könige 1", "1. Chronik 1", "2. Chronik 1",
    "Esra 1", "Nehemia 1", "Esther 1", "Hiob 1", "Psalm 1",
    "Sprüche 1", "Prediger 1", "Hoheslied 1", "Jesaja 1",
    "Jeremia 1", "Klagelieder 1", "Hesekiel 1", "Daniel 1",
    "Hosea 1", "Joel 1", "Amos 1", "Obadja 1", "Jona 1",
    "Micha 1", "Nahum 1", "Habakuk 1", "Zephanja 1", "Haggai 1",
    "Sacharja 1", "Maleachi 1", "Matthäus 1", "Markus 1",
    "Lukas 1", "Johannes 1", "Apostelgeschichte 1", "Römer 1",
    "1. Korinther 1", "2. Korinther 1", "Galater 1", "Epheser 1",
    "Philipper 1", "Kolosser 1", "1. Thessalonicher 1",
    "2. Thessalonicher 1", "1. Timotheus 1", "2. Timotheus 1",
    "Titus 1", "Philemon 1", "Hebräer 1", "Jakobus 1",
    "1. Petrus 1", "2. Petrus 1", "1. Johannes 1",
    "2. Johannes 1", "3. Johannes 1", "Judas 1", "Offenbarung 1",
]
PSALMS_IDX = 18          # Der Psalter, 0-based
NT_START = 39            # Matthäus, 0-based
VERSE_RE = re.compile(r"^(\d+):(\d+)\s+(.*)$")
CHAPTER_RE = re.compile(r"^.+ \d+$")
PAGENUM_RE = re.compile(r"^\d+$")


def load_luther():
    """MECHANISM: segment the seated witness by its own book
    headings (sequential search from the body start, so TOC
    occurrences never seat a book), then verses by the edition's
    added chapter:verse markers. Verse text only: chapter
    headings, page numbers, and book headings excluded, counted
    as apparatus. Returns {book: [(ch, v, text), ...]}."""
    # MECHANISM: split on \n only — splitlines() also breaks at
    # the form-feed page marks and inflates the lineation
    # (failure measured at first run, marked never vanished).
    lines = (CORPUS / "luther1545_sermon_online.txt").read_text(
        encoding="utf-8", errors="replace").split("\n")
    # Body start: first "1. Mose 1" chapter heading line.
    start = next(i for i, ln in enumerate(lines)
                 if ln.strip() == "1. Mose 1")
    # Book heading positions: search sequentially from start-2.
    pos = []
    cursor = start
    for title, anchor in zip(LUTHER_BOOKS, CHAPTER_ANCHORS):
        found = None
        for i in range(cursor, len(lines)):
            if lines[i].strip().strip("\f").strip() == anchor:
                found = i
                break
        if found is None:
            raise RuntimeError(f"chapter anchor not found: {anchor}")
        pos.append(found)
        cursor = found + 1
    books = {}
    for bi, title in enumerate(LUTHER_BOOKS):
        end = pos[bi + 1] if bi + 1 < len(pos) else len(lines)
        verses = []
        cur = None
        for ln in lines[pos[bi] + 1:end]:
            s = ln.strip().strip("\f").strip()
            m = VERSE_RE.match(s)
            if m:
                cur = [int(m.group(1)), int(m.group(2)), m.group(3)]
                verses.append(cur)
            elif not s or PAGENUM_RE.match(s) or CHAPTER_RE.match(s):
                continue
            elif cur is not None:
                cur[2] += " " + s
        books[title] = [(c, v, t) for c, v, t in verses]
    # MECHANISM: the seated edition stacks the 2./3. Johannes
    # chapter headings before both texts (layout parting,
    # printed in CORPUS-SEAT), so the anchor seats both books'
    # verses under 3. Johannes. Split at the second 1:1 reset:
    # 13 verses to 2. Johannes, 15 to 3. Johannes.
    two = "Der zweite Brief des Johannes"
    three = "Der dritte Brief des Johannes"
    if not books[two] and books[three]:
        vs = books[three]
        resets = [i for i, (c, v, _) in enumerate(vs)
                  if (c, v) == (1, 1)]
        if len(resets) >= 2:
            books[two] = vs[:resets[1]]
            books[three] = vs[resets[1]:]
    return books


def luther_census(books):
    rows = []
    for title in LUTHER_BOOKS:
        vs = books[title]
        words = [w for _, _, t in vs for w in words_of(t)]
        letters = sum(len(fold(w)) for w in words)
        rows.append({"book": title, "verses": len(vs),
                     "words": len(words), "letters": letters,
                     "types": len({fold(w) for w in words})})
    return rows


# ---------------------------------------------------------------------
# Faust: DTA TEI spoken text. Battery stream = sp content minus
# speaker and stage, plus lg/l verse outside sp (Zueignung).
# ---------------------------------------------------------------------
def _spoken_text(elem):
    """MECHANISM: itertext with speaker/stage/fw subtrees pruned.
    lb becomes a space (print lineation is not verse lineation;
    the parting prints in CORPUS-SEAT)."""
    parts = []

    def walk(e):
        tag = e.tag.replace(NS, "")
        if tag in ("speaker", "stage", "fw", "head", "pb"):
            if e.tail:
                parts.append(e.tail)
            return
        if tag == "lb":
            parts.append(" ")
        if e.text:
            parts.append(e.text)
        for child in e:
            walk(child)
        if e.tail:
            parts.append(e.tail)

    walk(elem)
    return re.sub(r"\s+", " ", "".join(parts)).strip()


def load_faust(part):
    """Returns (scenes, census) — scenes = [(head, words)] in
    document order for divs carrying spoken text; census counts
    sp/stage/head/lb seats entire."""
    fname = ("faust1_dta_1808.xml" if part == 1
             else "faust2_dta_1832.xml")
    root = ET.parse(CORPUS / fname).getroot()
    body = root.find(f".//{NS}body")
    scenes = []
    # Top-level and nested divs: take leaf divs with sp/lg content.
    for div in body.iter(f"{NS}div"):
        if div.find(f".//{NS}div") is not None:
            continue
        if div.get("type") == "imprint":
            continue  # printer's imprint seat, not spoken text
        head_el = div.find(f"{NS}head")
        head = (re.sub(r"\s+", " ", "".join(head_el.itertext())).strip()
                if head_el is not None else "(no head)")
        words = []
        for child in div:
            tag = child.tag.replace(NS, "")
            if tag in ("sp", "lg", "p"):
                words.extend(words_of(_spoken_text(child)))
        if words:
            scenes.append((head, words))
    census = {
        "sp": len(list(body.iter(f"{NS}sp"))),
        "stage": len(list(body.iter(f"{NS}stage"))),
        "head": len(list(body.iter(f"{NS}head"))),
        "lb": len(list(body.iter(f"{NS}lb"))),
        "l": len(list(body.iter(f"{NS}l"))),
        "pb": len(list(body.iter(f"{NS}pb"))),
        "scenes": len(scenes),
        "words": sum(len(w) for _, w in scenes),
        "letters": sum(len(fold(w)) for _, ws in scenes for w in ws),
    }
    return scenes, census


def witness_census():
    """MECHANISM: Septembertestament + 1545 OCR witnesses counted,
    never folded into the battery. Glyph seats printed."""
    out = {}
    root = ET.parse(
        CORPUS / "septembertestament_dta_1522.xml").getroot()
    text = "".join(root.itertext())
    words = words_of(text)
    out["septembertestament"] = {
        "words": len(words),
        "letters": sum(len(fold(w)) for w in words),
        "long_s": text.count("ſ"), "r_rotunda": text.count("ꝛ"),
        "combining_umlaut": text.count("\u0364"),
        "stroern": unicodedata.normalize("NFC", text).count("ſtroern"),
    }
    ocr = (CORPUS / "luther1545_archive_ocr.txt").read_text(
        encoding="utf-8", errors="replace")
    owords = words_of(ocr)
    out["ocr1545"] = {
        "words": len(owords),
        "letters": sum(len(fold(w)) for w in owords),
        "long_s": ocr.count("ſ"),
        "replacement": ocr.count("\ufffd"),
        "lines": ocr.count("\n"),
    }
    return out


def load_units():
    """MECHANISM: battery units at house scale (~9,000 words).
    Luther core = Psalms + NT in canonical order, chunked in
    order with book seats named in the label; Faust = each part
    in scene order chunked likewise. Segments are word-quarters
    per unit (house form). Chunking law printed in CORPUS-SEAT:
    no text reordered, no word dropped, boundaries at word
    counts only."""
    books = load_luther()
    units = []

    def quarters(label, words):
        n = len(words)
        bounds = [round(i * n / 4) for i in range(5)]
        return [(f"{label} quarter {i + 1}",
                 words[bounds[i]:bounds[i + 1]])
                for i in range(4) if bounds[i + 1] > bounds[i]]

    def chunk(stream, prefix):
        """stream: [(seat_name, words)] in order. Emits units of
        >= 9000 words, label naming first/last seat touched."""
        block, seats = [], []
        for name, ws in stream:
            i = 0
            while i < len(ws):
                take = min(len(ws) - i, 9000 - len(block))
                block.extend(ws[i:i + take])
                if name not in seats:
                    seats.append(name)
                i += take
                if len(block) >= 9000:
                    label = f"{prefix} " + (
                        seats[0] if len(seats) == 1
                        else f"{seats[0]}..{seats[-1]}")
                    units.append((label, quarters(label, block)))
                    block, seats = [], []
        if block and len(block) < 2000 and units and \
                units[-1][0].startswith(prefix):
            # Tail seat: a <2000-word remainder joins the prior
            # unit entire (no orphan unit at census scale).
            label, segs = units[-1]
            words = [w for _, ws in segs for w in ws] + block
            units[-1] = (label, quarters(label, words))
        elif block:
            label = f"{prefix} " + (
                seats[0] if len(seats) == 1
                else f"{seats[0]}..{seats[-1]}")
            units.append((label, quarters(label, block)))

    short = {
        "Der Psalter": "Psalter",
        "Das Evangelium nach Matthäus": "Matthäus",
        "Das Evangelium nach Markus": "Markus",
        "Das Evangelium nach Lukas": "Lukas",
        "Das Evangelium nach Johannes": "Johannes",
        "Die Geschichte der Apostel": "Apostelgeschichte",
        "Die Offenbarung Jesu Christi an Johannes": "Offenbarung",
    }

    def seat_name(title):
        if title in short:
            return short[title]
        return title.split(" an ")[-1].split(" des ")[-1] \
            .replace("die ", "").replace("der ", "")

    core_titles = [LUTHER_BOOKS[PSALMS_IDX]] + LUTHER_BOOKS[NT_START:]
    chunk([(seat_name(t),
            [w for _, _, txt in books[t] for w in words_of(txt)])
           for t in core_titles], "Luther")
    for part in (1, 2):
        scenes, _ = load_faust(part)
        chunk([(head.rstrip("."), ws) for head, ws in scenes],
              f"Faust {part}")
    # Duplicate labels (chunked single book) get part numbers.
    seen = Counter(u[0] for u in units)
    counted = Counter()
    out = []
    for label, segs in units:
        if seen[label] > 1:
            counted[label] += 1
            label = f"{label} ({counted[label]}/{seen[label]})"
            segs = [(f"{label} quarter {i + 1}", ws)
                    for i, (_, ws) in enumerate(segs)]
        out.append((label, segs))
    return out


if __name__ == "__main__":
    books = load_luther()
    rows = luther_census(books)
    tot = {k: sum(r[k] for r in rows)
           for k in ("verses", "words", "letters")}
    print("LUTHER shelf", len(rows), "books", tot)
    core = [rows[PSALMS_IDX]] + rows[NT_START:]
    print("core Psalms+NT verses/words/letters",
          sum(r["verses"] for r in core), sum(r["words"] for r in core),
          sum(r["letters"] for r in core))
    rem = [r for i, r in enumerate(rows)
           if i != PSALMS_IDX and i < NT_START]
    print("remainder OT-Psalms books/verses/words",
          len(rem), sum(r["verses"] for r in rem),
          sum(r["words"] for r in rem))
    for r in rows:
        print(r)
    for part in (1, 2):
        scenes, cen = load_faust(part)
        print(f"FAUST {part}", cen)
        print(" scenes:", [h for h, _ in scenes])
    print("WITNESSES", witness_census())
    units = load_units()
    print("UNITS", [(u, sum(len(s[1]) for s in segs))
                     for u, segs in units])
    # Letter census battery scope
    allw = [w for _, segs in units for _, ws in segs for w in ws]
    c = Counter()
    for w in allw:
        c.update(fold(w))
    print("LETTERS", [(ch, c.get(ch, 0)) for ch in DE30])
