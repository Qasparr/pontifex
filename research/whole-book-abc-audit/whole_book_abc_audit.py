#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "No key is in the text, no rhythm is in the text, no
# barlines are in the text. The filter is the experiment." — the
# Method of the front sheets, WHOLE-BOOK ABC AUDIT | Teacher's
# Revision | 1611 Bible (the founder's upload, 2026-12-02).
#
# WHOLE_BOOK_ABC_AUDIT.PY — runs the Whole-Book ABC Audit entire:
# the A-G filter over all 66 books of the Bible in the house's text
# seat, and the front sheets' three tests in every book — (1) a key
# that holds, (2) a repeated 8+ phrase that is musical and not just
# a repeated English word, (3) a distribution that is not English
# letter frequency. Commissioned by the founder's tap, 2026-12-02
# 22:20 EST: "Run the whole-Bible ABC audit."
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 10° 58′ Sagittarius (250° 58′ ecliptical), Luna in 4° 07′
# Libra (184° 07′ ecliptical), dies Jovis, Moon 10 / Day 7 of 28,
# Anno V:xii e.n. (the amended CLEO mechanism's face for the run
# instant, 2026-12-03 03:40 UTC; dies as the mechanism returns it).
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
#
# HOUSE RULE (printed on the front sheets, governing this run):
# TRVVTH BUILT vs UNBUILT — RAW == RECONSTRUCTED — Synergy Not
# Argument. ADMITTED does not mean ATTESTED.
#
# MECHANISM — THE CORPUS. The verse text is Project Gutenberg #10,
# "The King James Version of the Bible," the house's seated Bible
# text (~/workspace/your_files/blacks-teachers-editions/final/
# work-kjv/pg10.txt; SHA-256 verified at run time against the
# KJV-PROVENANCE record: 0204adae…83c0). The verse parser is the
# house-validated mechanism of kjv_diff.py (31,102 verses / 66
# books, key set identical to the structured cross-check source);
# its header table and verse-mark logic are carried here entire so
# this script stands alone, credited to that precedent. PG #10
# prints no psalm superscriptions; the sheets' Psalm 23 sample
# (150 notes) exceeds PG #10's verse text (144) by exactly the six
# notes of "A Psalm of David." — so the corpus carries a HEADINGS
# LAYER for the Psalms: the superscriptions as printed in the KJV
# tradition (the 1611 first edition prints them as each psalm's
# heading; the Ruth pilot likewise carries heading_1611 as its own
# layer), transcribed at Wikisource's KJV Psalms and seated beside
# this script as data/psalm_superscriptions.json (117 of 150
# psalms titled; 33 orphan). The layer is published, never silent:
# every Psalms figure in the output names whether the headings
# layer is inside it. No other normalization is applied anywhere:
# the 1611-spelling question is printed in the instrument at the
# Revelation coordinate (PG #10 reads "Nicolaitanes" at Rev 2:6
# and 2:15, +1 note each against the sheets' sample, which follows
# the "Nicolaitans" printing) — spelling variants are reported,
# never silently repaired.
#
# MECHANISM — THE FILTER. For each book, in verse order: keep only
# characters A-G / a-g, map to uppercase. Verse references, book
# titles, chapter summaries and all other letters vanish. The
# stream of notes per book is published entire (data/streams/) so
# any reader can reconstruct every number — RAW == RECONSTRUCTED.
#
# MECHANISM — THE THREE TESTS, STATED BEFORE THE RUN (the run may
# not fit them after; they are printed here, in the code of record,
# before a single book is measured):
#   TEST 3 (distribution) runs first in the code because the other
#   verdicts cite its numbers. Reference: standard English letter
#   frequency — A 8.17, B 1.49, C 2.78, D 4.25, E 12.70, F 2.23,
#   G 2.02 (the published English table; sum over A-G = 33.64),
#   renormalized over the seven letters. Statistic: chi-square
#   goodness of fit (df = 6) of the book's A-G counts against the
#   reference proportions, plus total variation distance (TVD).
#   A book reads NOT ENGLISH FREQUENCY only if BOTH hold: the
#   chi-square p < 0.0007 (≈ Bonferroni 0.05 over 66 books) AND
#   TVD >= 0.05 (an effect-size floor, so a very long book cannot
#   "reject" English on a trivial deviation). Otherwise the book
#   reads ENGLISH FREQUENCY. E%, A% and E+A% print for every book,
#   for continuity with the sheets' samples.
#   TEST 2 (phrases): every maximal repeated substring of length
#   >= 8 in the book's note stream, occurring >= 2 times. Each
#   occurrence is mapped back to the words it came from; the
#   leading and trailing partial words are stripped, leaving the
#   occurrence's full-word core. If every occurrence of a phrase
#   shares the identical core word-sequence, the phrase is a
#   PROSE REPEAT (a repeated English formula in disguise — the
#   sheets' own rule; Vol III: "Genealogy and refrain repeats are
#   prose repeats, not composed phrases"). A phrase whose
#   occurrences arise from different word-sequences is a MUSICAL
#   CANDIDATE. A book passes test 2 only if at least one musical
#   candidate survives.
#   TEST 1 (key): the tonal centre is the book's modal note.
#   Segments are the book's chapters (a one-chapter book is split
#   at its verse midpoint). A KEY HOLDS only if BOTH hold: the
#   whole-book modal note is also the modal note in >= 2/3 of
#   segments, AND its whole-book share is >= 20%. The finalis
#   (last note of each segment) agreement with the modal note is
#   measured and printed as supporting data, never as a gate.
#   No key, rhythm or barline is added by the desk at any stage:
#   the filter is the experiment.
#
# MECHANISM — THE PSALMS REGISTER. Vol II's sheet claims the real
# music of the Psalms stands in the text itself (Selah,
# superscriptions, the Psalm 150 ensemble). The run measures that
# register on its own terms — Selah counted, superscriptions
# counted, the instruments named in the Psalms text listed —
# distinct from anything the filter finds, and printed so.
#
# DOCTRINE: a negative result at full size is the project's
# honour, not its embarrassment (the sheets print their samples
# the same way). Where the data refuses a seat, this script
# prints the refusal; it does not tune a threshold to manufacture
# a hit.
# =====================================================================

import hashlib
import json
import math
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"
PG_PATH = (Path.home() / "workspace/your_files/blacks-teachers-editions"
           / "final/work-kjv/pg10.txt")
PG_SHA256_WANT = ("0204adaed1f25700aa854218cae63c7172228c41088"
                  "f335e99167a071eed83c0")
SUP_PATH = DATA / "psalm_superscriptions.json"

AG = set("abcdefg")
LETTERS = "ABCDEFG"

# Standard English letter frequency (published English table),
# restricted to A-G and renormalized inside the run.
ENGLISH_FREQ = {"A": 8.17, "B": 1.49, "C": 2.78, "D": 4.25,
                "E": 12.70, "F": 2.23, "G": 2.02}

# Test thresholds — stated in the header before the run.
CHI2_P_MAX = 0.0007      # ≈ Bonferroni 0.05 / 66 books
TVD_MIN = 0.05           # effect-size floor for test 3
KEY_SEGMENT_MIN = 2.0 / 3.0   # modal-note segment agreement
KEY_SHARE_MIN = 0.20          # whole-book modal share floor
PHRASE_MIN_LEN = 8
TOP_PHRASES = 25         # detailed source classification per book

VOLUMES = [
    ("I", "Law and History", [
        "Genesis", "Exodus", "Leviticus", "Numbers", "Deuteronomy",
        "Joshua", "Judges", "Ruth", "1 Samuel", "2 Samuel",
        "1 Kings", "2 Kings", "1 Chronicles", "2 Chronicles", "Ezra",
        "Nehemiah", "Esther"]),
    ("II", "Wisdom and Prophets", [
        "Job", "Psalms", "Proverbs", "Ecclesiastes",
        "Song of Solomon", "Isaiah", "Jeremiah", "Lamentations",
        "Ezekiel", "Daniel", "Hosea", "Joel", "Amos", "Obadiah",
        "Jonah", "Micah", "Nahum", "Habakkuk", "Zephaniah",
        "Haggai", "Zechariah", "Malachi"]),
    ("III", "New Testament", [
        "Matthew", "Mark", "Luke", "John", "Acts", "Romans",
        "1 Corinthians", "2 Corinthians", "Galatians", "Ephesians",
        "Philippians", "Colossians", "1 Thessalonians",
        "2 Thessalonians", "1 Timothy", "2 Timothy", "Titus",
        "Philemon", "Hebrews", "James", "1 Peter", "2 Peter",
        "1 John", "2 John", "3 John", "Jude", "Revelation"]),
]
CANONICAL_BOOKS = [b for _, _, bs in VOLUMES for b in bs]

# ---------------------------------------------------------------------
# The verse parser — mechanism carried from the house-validated
# kjv_diff.py (Black's Teacher's Edition final build, 2026-10-25;
# validated there to exactly 31,102 verses across 66 books, key set
# identical to the structured cross-check source). Header table and
# verse-mark logic unchanged; the parser skips the PG license
# header/footer and the table of contents.
# ---------------------------------------------------------------------
PG_HEADERS = {
    "The First Book of Moses: Called Genesis": "Genesis",
    "The Second Book of Moses: Called Exodus": "Exodus",
    "The Third Book of Moses: Called Leviticus": "Leviticus",
    "The Fourth Book of Moses: Called Numbers": "Numbers",
    "The Fifth Book of Moses: Called Deuteronomy": "Deuteronomy",
    "The Book of Joshua": "Joshua",
    "The Book of Judges": "Judges",
    "The Book of Ruth": "Ruth",
    "The First Book of Samuel": "1 Samuel",
    "The Second Book of Samuel": "2 Samuel",
    "The First Book of the Kings": "1 Kings",
    "The Second Book of the Kings": "2 Kings",
    "The First Book of the Chronicles": "1 Chronicles",
    "The Second Book of the Chronicles": "2 Chronicles",
    "Ezra": "Ezra",
    "The Book of Nehemiah": "Nehemiah",
    "The Book of Esther": "Esther",
    "The Book of Job": "Job",
    "The Book of Psalms": "Psalms",
    "The Proverbs": "Proverbs",
    "Ecclesiastes": "Ecclesiastes",
    "The Song of Solomon": "Song of Solomon",
    "The Book of the Prophet Isaiah": "Isaiah",
    "The Book of the Prophet Jeremiah": "Jeremiah",
    "The Lamentations of Jeremiah": "Lamentations",
    "The Book of the Prophet Ezekiel": "Ezekiel",
    "The Book of Daniel": "Daniel",
    "Hosea": "Hosea",
    "Joel": "Joel",
    "Amos": "Amos",
    "Obadiah": "Obadiah",
    "Jonah": "Jonah",
    "Micah": "Micah",
    "Nahum": "Nahum",
    "Habakkuk": "Habakkuk",
    "Zephaniah": "Zephaniah",
    "Haggai": "Haggai",
    "Zechariah": "Zechariah",
    "Malachi": "Malachi",
    "The Gospel According to Saint Matthew": "Matthew",
    "The Gospel According to Saint Mark": "Mark",
    "The Gospel According to Saint Luke": "Luke",
    "The Gospel According to Saint John": "John",
    "The Acts of the Apostles": "Acts",
    "The Epistle of Paul the Apostle to the Romans": "Romans",
    "The First Epistle of Paul the Apostle to the Corinthians":
        "1 Corinthians",
    "The Second Epistle of Paul the Apostle to the Corinthians":
        "2 Corinthians",
    "The Epistle of Paul the Apostle to the Galatians": "Galatians",
    "The Epistle of Paul the Apostle to the Ephesians": "Ephesians",
    "The Epistle of Paul the Apostle to the Philippians":
        "Philippians",
    "The Epistle of Paul the Apostle to the Colossians": "Colossians",
    "The First Epistle of Paul the Apostle to the Thessalonians":
        "1 Thessalonians",
    "The Second Epistle of Paul the Apostle to the Thessalonians":
        "2 Thessalonians",
    "The First Epistle of Paul the Apostle to Timothy": "1 Timothy",
    "The Second Epistle of Paul the Apostle to Timothy": "2 Timothy",
    "The Epistle of Paul the Apostle to Titus": "Titus",
    "The Epistle of Paul the Apostle to Philemon": "Philemon",
    "The Epistle of Paul the Apostle to the Hebrews": "Hebrews",
    "The General Epistle of James": "James",
    "The First Epistle General of Peter": "1 Peter",
    "The Second General Epistle of Peter": "2 Peter",
    "The First Epistle General of John": "1 John",
    "The Second Epistle General of John": "2 John",
    "The Third Epistle General of John": "3 John",
    "The General Epistle of Jude": "Jude",
    "The Revelation of Saint John the Divine": "Revelation",
}
VERSE_MARK = re.compile(r"(\d{1,3}):(\d{1,3})(?:\s+|$)")


def parse_pg10(path: Path) -> dict:
    """Parse PG #10 into {(book, chapter, verse): text}.

    MECHANISM: the body begins at the second occurrence of the OT
    title line (the first is the table of contents). A standalone
    header line opens a book; a header seen while the current book
    still holds no verses is an alternate title, not a new book.
    Verse markers (C:V) split the text; wrapped lines join their
    verse. Copied in mechanism from kjv_diff.py, see header note.
    """
    text = path.read_text(encoding="utf-8", errors="replace")
    lines = text.splitlines()
    title = "The Old Testament of the King James Version of the Bible"
    occ = [i for i, ln in enumerate(lines) if ln.strip() == title]
    start = occ[1] if len(occ) > 1 else 0
    index = {}
    book = None
    cur_key = None
    cur_parts = []
    verses_in_book = 0

    def flush():
        if cur_key is not None:
            index[cur_key] = " ".join(" ".join(cur_parts).split())

    for ln in lines[start:]:
        stripped = ln.strip()
        if stripped in PG_HEADERS:
            if book is not None and verses_in_book == 0:
                continue
            flush()
            cur_key, cur_parts = None, []
            book = PG_HEADERS[stripped]
            verses_in_book = 0
            continue
        if book is None:
            continue
        if stripped.startswith("*** END OF THE PROJECT GUTENBERG"):
            break
        pos = 0
        for m in VERSE_MARK.finditer(ln):
            seg = ln[pos:m.start()].strip()
            if seg and cur_key is not None:
                cur_parts.append(seg)
            flush()
            cur_key = (book, int(m.group(1)), int(m.group(2)))
            cur_parts = []
            verses_in_book += 1
            pos = m.end()
        tail = ln[pos:].strip()
        if tail and cur_key is not None:
            cur_parts.append(tail)
    flush()
    return index


# ---------------------------------------------------------------------
# Statistics — the chi-square survival function, computed in-house
# (regularized upper incomplete gamma, Numerical Recipes series /
# continued-fraction roads) so the run depends on no statistics
# package whose version the reader cannot see.
# ---------------------------------------------------------------------
def _gser(a, x):
    """Series representation of the incomplete gamma (x < a + 1)."""
    ap = a
    total = 1.0 / a
    delta = total
    for _ in range(1000):
        ap += 1.0
        delta *= x / ap
        total += delta
        if abs(delta) < abs(total) * 1e-12:
            break
    return total * math.exp(-x + a * math.log(x) - math.lgamma(a))


def _gcf(a, x):
    """Continued-fraction representation (x >= a + 1)."""
    tiny = 1e-300
    b = x + 1.0 - a
    c = 1.0 / tiny
    d = 1.0 / b
    h = d
    for i in range(1, 1000):
        an = -i * (i - a)
        b += 2.0
        d = an * d + b
        if abs(d) < tiny:
            d = tiny
        c = b + an / c
        if abs(c) < tiny:
            c = tiny
        d = 1.0 / d
        delta = d * c
        h *= delta
        if abs(delta - 1.0) < 1e-12:
            break
    return math.exp(-x + a * math.log(x) - math.lgamma(a)) * h


def chi2_sf(chi2, df):
    """Survival function P(X > chi2) for chi-square with df d.o.f."""
    if chi2 <= 0:
        return 1.0
    a, x = df / 2.0, chi2 / 2.0
    if x < a + 1.0:
        return 1.0 - _gser(a, x)
    return _gcf(a, x)


# ---------------------------------------------------------------------
# The note stream, with provenance. Every note remembers the unit
# (superscription or verse) and the word it came from, so test 2 can
# print a phrase's source words beside it — the sheets' own demand.
# ---------------------------------------------------------------------
WORD_RE = re.compile(r"[A-Za-z]+(?:'[A-Za-z]+)?")


class BookStream:
    """One book's filtered note stream + word provenance.

    units: [(label, [words])] in reading order; a Psalms chapter's
    superscription is a unit of its own, labelled 'heading', ahead
    of its verses — the headings layer, visible in the data.
    notes: the A-G stream as one string.
    note_unit / note_word: parallel arrays mapping each note to
    (unit index, word index within unit).
    """

    def __init__(self, book, index, superscriptions):
        self.book = book
        self.units = []
        chapters = sorted({ch for (b, ch, v) in index if b == book})
        for ch in chapters:
            if book == "Psalms":
                sup = superscriptions.get(str(ch), "")
                if sup:
                    self.units.append(
                        (f"Psalm {ch} heading", WORD_RE.findall(sup)))
            verses = sorted(v for (b, c, v) in index
                            if b == book and c == ch)
            for v in verses:
                self.units.append(
                    (f"{ch}:{v}", WORD_RE.findall(index[(book, ch, v)])))
        self.notes = []
        self.note_unit = []
        self.note_word = []
        # (unit, word) -> (first, last) note positions of that word.
        self.word_spans = {}
        self.unit_chapter = []
        for ui, (label, words) in enumerate(self.units):
            ch = int(label.split(":")[0]) if ":" in label else \
                int(label.split()[1])
            self.unit_chapter.append(ch)
            for wi, w in enumerate(words):
                first = None
                for c in w:
                    if c.lower() in AG:
                        if first is None:
                            first = len(self.notes)
                        self.notes.append(c.upper())
                        self.note_unit.append(ui)
                        self.note_word.append(wi)
                if first is not None:
                    self.word_spans[(ui, wi)] = (first,
                                                  len(self.notes) - 1)
        self.notes = "".join(self.notes)
        # Chapter -> (start, end) note offsets, headings included in
        # their chapter (they are part of the psalm as printed).
        self.chapter_spans = {}
        starts = {}
        for pos, ui in enumerate(self.note_unit):
            ch = self.unit_chapter[ui]
            if ch not in starts:
                starts[ch] = pos
        ordered = sorted(starts)
        for j, ch in enumerate(ordered):
            end = (starts[ordered[j + 1]] if j + 1 < len(ordered)
                   else len(self.notes))
            self.chapter_spans[ch] = (starts[ch], end)

    def words_touched(self, start, length):
        """The (unit, word) pairs a stream occurrence spans."""
        out = []
        for p in range(start, start + length):
            key = (self.note_unit[p], self.note_word[p])
            if not out or out[-1] != key:
                out.append(key)
        return out

    def core_words(self, start, length):
        """Full-word core of an occurrence: the touched words whose
        whole A-G span lies inside the occurrence window — i.e. the
        touched words minus any leading/trailing word the
        occurrence only partly covers."""
        end = start + length - 1
        core = []
        for ui, wi in self.words_touched(start, length):
            a, b = self.word_spans[(ui, wi)]
            if a >= start and b <= end:
                core.append(self.units[ui][1][wi].lower())
        return core

    def span_text(self, start, length):
        """A readable source citation for an occurrence: the words
        it touches, joined, with their first unit label."""
        touched = self.words_touched(start, length)
        words = [self.units[ui][1][wi] for ui, wi in touched]
        return self.units[touched[0][0]][0], " ".join(words)


# ---------------------------------------------------------------------
# Test 2 machinery — maximal repeated substrings of length >= 8.
# MECHANISM: index every 8-gram's positions; extend each repeated
# 8-gram's occurrence set right and left by subgroup (occurrences
# that agree on the next character extend together); a string that
# cannot be extended on either side over >= 2 occurrences is a
# maximal repeat. Results dedupe by string. A safety cap records
# itself in the output if ever reached (it is not expected to be:
# prose-derived streams are repetitive in formulas, not in bulk).
# ---------------------------------------------------------------------
def maximal_repeats(stream, min_len=PHRASE_MIN_LEN, cap=20000):
    n = len(stream)
    if n < min_len * 2:
        return {}
    grams = defaultdict(list)
    for i in range(n - min_len + 1):
        grams[stream[i:i + min_len]].append(i)
    found = {}   # string -> sorted positions

    def extend_right(positions, s):
        groups = defaultdict(list)
        for p in positions:
            q = p + len(s)
            groups[stream[q] if q < n else None].append(p)
        extendable = {ch: ps for ch, ps in groups.items()
                      if ch is not None and len(ps) >= 2}
        for ch, ps in extendable.items():
            extend_right(ps, s + ch)
        if len(groups) > 1 or not extendable:
            # The whole occurrence set cannot move right together
            # (it splits, or every road ends): s over this set is a
            # maximal repeat candidate — register() checks the left.
            register(positions, s)

    def register(positions, s):
        # try left extension over the same occurrence set
        prevs = {stream[p - 1] if p > 0 else None for p in positions}
        if len(prevs) == 1 and None not in prevs and len(positions) >= 2:
            ch = prevs.pop()
            register([p - 1 for p in positions], ch + s)
            return
        if s not in found or len(positions) > len(found[s]):
            found[s] = sorted(positions)

    for g, ps in grams.items():
        if len(ps) >= 2:
            extend_right(ps, g)
        if len(found) > cap:
            break
    return found


def test_phrases(bs: BookStream):
    """Run test 2 on one book. Returns (verdict, detail dict)."""
    reps = maximal_repeats(bs.notes)
    detailed = []
    candidates = []
    # Rank by length x occurrences, then length — the phrases a
    # reader would meet first; classification is printed for the
    # top TOP_PHRASES and counted for all.
    ranked = sorted(reps.items(),
                    key=lambda kv: (len(kv[0]) * len(kv[1]),
                                    len(kv[0])), reverse=True)
    n_candidates = 0
    for s, positions in ranked:
        cores = set()
        occ = []
        for p in positions[:6]:
            core = bs.core_words(p, len(s))
            cores.add(tuple(core))
            label, txt = bs.span_text(p, len(s))
            occ.append({"at": label, "words": txt})
        is_prose = len(cores) == 1 and len(next(iter(cores))) > 0
        if not is_prose:
            n_candidates += 1
            candidates.append(s)
        if len(detailed) < TOP_PHRASES:
            detailed.append({
                "phrase": s, "length": len(s),
                "occurrences": len(positions),
                "kind": "prose repeat" if is_prose
                        else "musical candidate",
                "core_words": [" ".join(c) for c in sorted(cores)][:4],
                "examples": occ[:3],
            })
    # Candidate count must cover ALL repeats, not only the top:
    # recount cheaply for the tail beyond TOP_PHRASES.
    if len(ranked) > TOP_PHRASES:
        n_candidates = 0
        candidates = []
        for s, positions in ranked:
            cores = {tuple(bs.core_words(p, len(s)))
                     for p in positions[:6]}
            if not (len(cores) == 1 and len(next(iter(cores))) > 0):
                n_candidates += 1
                candidates.append(s)
    verdict = "MUSICAL PHRASE" if n_candidates else (
        "PROSE REPEATS ONLY" if reps else "NO 8+ REPEATS")
    return verdict, {
        "distinct_maximal_repeats": len(reps),
        "musical_candidates": n_candidates,
        "candidate_phrases": candidates[:10],
        "top": detailed,
    }


def distribution(stream):
    """Counts, percentages, and test 3's statistics for a stream."""
    c = Counter(stream)
    n = len(stream)
    pct = {L: (100.0 * c.get(L, 0) / n if n else 0.0) for L in LETTERS}
    total_ref = sum(ENGLISH_FREQ.values())
    chi2 = 0.0
    tvd = 0.0
    for L in LETTERS:
        p_ref = ENGLISH_FREQ[L] / total_ref
        exp = p_ref * n
        if exp > 0:
            chi2 += (c.get(L, 0) - exp) ** 2 / exp
        tvd += abs((c.get(L, 0) / n if n else 0.0) - p_ref)
    tvd /= 2.0
    p = chi2_sf(chi2, 6) if n else 1.0
    not_english = bool(p < CHI2_P_MAX and tvd >= TVD_MIN)
    return {
        "notes": n,
        "counts": {L: c.get(L, 0) for L in LETTERS},
        "pct": {L: round(pct[L], 1) for L in LETTERS},
        "E_pct": round(pct["E"], 1), "A_pct": round(pct["A"], 1),
        # The sheets print E+A as the sum of the printed tenths
        # (36.1 + 24.0 = 60.1), not the rounded sum of the raw
        # shares (60.2 in Genesis 1) — the run follows the sheets'
        # printed convention so its tables compare like with like.
        "EA_pct": round(round(pct["E"], 1) + round(pct["A"], 1), 1),
        "chi2": round(chi2, 2), "chi2_p": p, "tvd": round(tvd, 4),
        "test3": "NOT ENGLISH FREQUENCY" if not_english
                 else "ENGLISH FREQUENCY",
    }


def test_key(bs: BookStream):
    """Test 1 — tonal-centre stability, as stated in the header."""
    stream = bs.notes
    whole = Counter(stream)
    mode, mode_n = whole.most_common(1)[0]
    mode_share = mode_n / len(stream) if stream else 0.0
    spans = bs.chapter_spans
    if len(spans) >= 2:
        segments = [stream[a:b] for _, (a, b) in sorted(spans.items())]
        finals = [s[-1] for s in segments if s]
    else:
        # One-chapter book: split at the verse midpoint.
        units = bs.units
        half = len(units) // 2
        cut = 0
        seen = Counter()
        # note offset at the end of unit `half`
        # (recompute from the parallel arrays)
        if bs.note_unit:
            idxs = [i for i, u in enumerate(bs.note_unit) if u == half]
            cut = (idxs[-1] + 1) if idxs else len(stream) // 2
        segments = [stream[:cut], stream[cut:]]
        finals = [s[-1] for s in segments if s]
    agree = 0
    for s in segments:
        if s and Counter(s).most_common(1)[0][0] == mode:
            agree += 1
    seg_frac = agree / len(segments) if segments else 0.0
    fin_frac = (sum(1 for f in finals if f == mode) / len(finals)
                if finals else 0.0)
    holds = bool(seg_frac >= KEY_SEGMENT_MIN
                 and mode_share >= KEY_SHARE_MIN)
    return ("KEY HOLDS" if holds else "NO KEY"), {
        "modal_note": mode,
        "modal_share_pct": round(100.0 * mode_share, 1),
        "segments": len(segments),
        "segment_agreement_pct": round(100.0 * seg_frac, 1),
        "finalis_agreement_pct": round(100.0 * fin_frac, 1),
    }


INSTRUMENTS = ["trumpet", "psaltery", "harp", "timbrel", "stringed",
               "organ", "cymbal", "cornet", "flute", "sackbut",
               "dulcimer", "violin", "pipe", "lute"]


def psalms_register(index, superscriptions):
    """The Psalms' own music, as the text carries it — Vol II's
    claim measured on its own terms, apart from the filter."""
    ps_text = " ".join(t for (b, c, v), t in sorted(index.items())
                       if b == "Psalms")
    hab_text = " ".join(t for (b, c, v), t in sorted(index.items())
                        if b == "Habakkuk")
    selah_ps = len(re.findall(r"\bSelah\b", ps_text))
    selah_hab = len(re.findall(r"\bSelah\b", hab_text))
    titled = sum(1 for v in superscriptions.values() if v)
    named = {}
    low = ps_text.lower()
    for inst in INSTRUMENTS:
        k = len(re.findall(r"\b" + inst, low))
        if k:
            named[inst] = k
    ps150 = " ".join(index[("Psalms", 150, v)]
                     for v in range(1, 7) if ("Psalms", 150, v) in index)
    return {
        "selah_in_psalms": selah_ps,
        "selah_in_habakkuk": selah_hab,
        "psalms_with_superscription": titled,
        "psalms_without_superscription": 150 - titled,
        "instruments_named_in_psalms_text": named,
        "psalm_150_text": ps150,
    }


def gate_samples(streams):
    """The sheets' samples, recomputed from the built streams.
    Psalm 23's span includes its heading unit (the headings layer
    is part of the stream by the declared corpus rule)."""
    def span(book, chapters):
        bs = streams[book]
        out = ""
        for ch in chapters:
            a, b = bs.chapter_spans[ch]
            out += bs.notes[a:b]
        return distribution(out)

    gate = [
        ("Genesis 1", "Genesis", [1],
         {"notes": 1248, "E_pct": 36.1, "A_pct": 24.0, "EA_pct": 60.1}),
        ("Exodus 1-3", "Exodus", [1, 2, 3],
         {"notes": 2640, "E_pct": 36.1, "A_pct": 25.6, "EA_pct": 61.7}),
        ("Psalm 23 (heading layer inside)", "Psalms", [23],
         {"notes": 150, "E_pct": 46.7, "A_pct": 21.3, "EA_pct": 68.0}),
    ]
    secondary = [
        ("Matthew 1-2", "Matthew", [1, 2],
         {"notes": 1762, "E_pct": 32.5, "A_pct": 28.0, "EA_pct": 60.5}),
        ("Isaiah 1-2", "Isaiah", [1, 2],
         {"notes": 1799, "E_pct": 37.5, "A_pct": 25.4, "EA_pct": 62.9}),
        ("Revelation 1-2 + 22", "Revelation", [1, 2, 22],
         {"notes": 2578, "E_pct": 37.0, "A_pct": 26.1, "EA_pct": 63.1}),
    ]
    def check(rows):
        out = []
        for name, book, chs, want in rows:
            got = span(book, chs)
            match = all(got[k] == want[k] for k in want)
            out.append({"sample": name, "want": want,
                        "got": {k: got[k] for k in want},
                        "match": match})
        return out
    return check(gate), check(secondary)


def main():
    raw = PG_PATH.read_bytes()
    sha = hashlib.sha256(raw).hexdigest()
    if sha != PG_SHA256_WANT:
        print(f"CORPUS HASH MISMATCH: {sha}", file=sys.stderr)
        return 2
    superscriptions = json.loads(SUP_PATH.read_text(encoding="utf-8"))
    index = parse_pg10(PG_PATH)
    n_verses = len(index)
    books_seen = sorted({b for (b, _, _) in index})
    print(f"corpus: PG #10 sha256 verified; {n_verses} verses; "
          f"{len(books_seen)} books")
    if n_verses != 31102 or len(books_seen) != 66:
        print("CORPUS SHAPE MISMATCH — the validated parse reads "
              "31,102 verses / 66 books", file=sys.stderr)
        return 2

    streams = {b: BookStream(b, index, superscriptions)
               for b in CANONICAL_BOOKS}

    gate, secondary = gate_samples(streams)
    print("\n== GATE — the sheets' three samples ==")
    for row in gate:
        print(("MATCH " if row["match"] else "PART  ")
              + row["sample"] + f"  got={row['got']} want={row['want']}")
    print("== secondary samples (the sheets' other printed samples) ==")
    for row in secondary:
        print(("MATCH " if row["match"] else "PART  ")
              + row["sample"] + f"  got={row['got']} want={row['want']}")
    gate_ok = all(r["match"] for r in gate)
    if not gate_ok:
        print("\nGATE FAILED — the full run does not proceed on an "
              "unverified corpus.", file=sys.stderr)
        out = {"gate": gate, "secondary": secondary, "gate_ok": False}
        (DATA / "gate_result.json").write_text(
            json.dumps(out, indent=1), encoding="utf-8")
        return 3
    print("\nGATE PASSED — corpus verified; the full run proceeds.\n")

    streams_dir = DATA / "streams"
    streams_dir.mkdir(exist_ok=True)
    books_out = {}
    for vi, (vnum, vname, book_list) in enumerate(VOLUMES, start=1):
        for book in book_list:
            bs = streams[book]
            dist = distribution(bs.notes)
            key_verdict, key_detail = test_key(bs)
            phrase_verdict, phrase_detail = test_phrases(bs)
            rec = {
                "book": book, "volume": vnum, "volume_name": vname,
                "chapters": len(bs.chapter_spans),
                "distribution": dist,
                "test1_key": key_verdict, "key_detail": key_detail,
                "test2_phrase": phrase_verdict,
                "phrase_detail": phrase_detail,
            }
            books_out[book] = rec
            fname = re.sub(r"[^A-Za-z0-9]+", "_", book) + ".txt"
            (streams_dir / fname).write_text(
                f"# {book} — {len(bs.notes)} notes "
                f"(A-G filter, PG #10 verse text"
                + ("; Psalms headings layer inside" if book == "Psalms"
                   else "") + ")\n" + bs.notes + "\n",
                encoding="utf-8")
            print(f"{book:16s} notes={dist['notes']:6d} "
                  f"E={dist['E_pct']:4.1f} A={dist['A_pct']:4.1f} "
                  f"T3={dist['test3'][:12]:12s} "
                  f"T1={key_verdict:9s} T2={phrase_verdict}")

    register = psalms_register(index, superscriptions)
    result = {
        "corpus": {
            "text": "Project Gutenberg #10, The King James Version "
                    "of the Bible (house seat, work-kjv)",
            "sha256": sha, "verses": n_verses, "books": 66,
            "headings_layer": "Psalms superscriptions (117 of 150) "
                              "from the KJV tradition as transcribed "
                              "at Wikisource; PG #10 prints none",
        },
        "gate": gate, "secondary_samples": secondary,
        "gate_ok": True,
        "books": books_out,
        "psalms_register": register,
    }
    # Volume + whole-Bible descriptive distributions.
    for vnum, vname, book_list in VOLUMES:
        s = "".join(streams[b].notes for b in book_list)
        result.setdefault("volumes", {})[vnum] = {
            "name": vname, "distribution": distribution(s)}
    result["bible"] = distribution(
        "".join(streams[b].notes for b in CANONICAL_BOOKS))
    (DATA / "per_book.json").write_text(
        json.dumps(result, indent=1), encoding="utf-8")
    print("\nwrote data/per_book.json and data/streams/ (66 files)")
    print("whole-Bible:", result["bible"]["notes"], "notes;",
          "E", result["bible"]["E_pct"], "A", result["bible"]["A_pct"],
          result["bible"]["test3"])
    print("psalms register:", register["selah_in_psalms"],
          "Selah in Psalms;", register["psalms_with_superscription"],
          "titled psalms")
    return 0


if __name__ == "__main__":
    sys.exit(main())

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
