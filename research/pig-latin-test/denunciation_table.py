#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "Method of Science, Aim of Religion." — the house
# classification line, seated on every Doctrine instrument.
#
# DENUNCIATION_TABLE.PY — TASK D of THE PIG LATIN TEST (founder's
# extension 2026-12-14 10:17 EST, verbatim: "But it does the
# decoding on every term in the dictionary though? I mean even the
# Latin pronunciation and can we develop the denunciation table
# from the pronunciation table? If yes lets try to develop a
# denunciation system for reference.")
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# 2026-12-14 e.v. — no Thelemic date face is struck here: the house
# date mechanism (doctrine_date.py) raised on this date in the run
# shell, so no face is invented (Task A's precedent, same strike).
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
#
# ---------------------------------------------------------------------
# DOCTRINE: WHAT "DENUNCIATION" IS, OPERATIONALLY
# ---------------------------------------------------------------------
# "Denunciation" is the founder's coinage (2026-12-14); his word is
# kept, never renamed. Operational definition seated for this
# strike: denunciation(term) = the seated Pig Latin decode
# transform (Task A's rules R1-R10, IMPORTED from pig_latin_test.py
# so the whole strike speaks one instrument — never re-implemented
# here) applied to the term, and, where a printed pronunciation
# respelling exists, to that respelling also, producing the
# reference form. Tier: CONSTRUCTED (the seating is the desk's,
# printed whole; the transform rules are Task A's, reasoned there).
#
# INPUTS:  (1) the base parse of record, entries.json, 13,145
#          entries {headword, raw_headword, line, page, head_line,
#          body} — the house's shipped parse of Black's 2e (1910,
#          public domain); (2) the OCR corpus itself for the
#          pronunciation-seat census and the appendix table.
# PROCESSES: classify every headword; transform every headword;
#          measure collision/ambiguity against the dictionary's own
#          headword list; census the pronunciation apparatus;
#          transform the appendix abbreviation candidates; run the
#          constructed respelling-mark probe.
# OUTPUTS: denunciation-table.csv + .json (every term),
#          denunciation-abbreviations.csv (appendix candidates),
#          denunciation-stats.json (every number the Reference
#          prints), stdout log.
# TOLERANCES: extraction must equal 13,145 exactly or the run
#          stops (assert); classification is heuristic and printed
#          as such, with flags beside the primary type so no
#          heuristic hides inside a single label; OCR-corrupted
#          headwords transform as printed (TRVVTH method: the scan
#          decides corrections, the desk does not silently repair).
# ---------------------------------------------------------------------
# CLASSIFICATION (primary type, priority order, each reasoned)
# ---------------------------------------------------------------------
# numeral      a standalone digit token stands in the headword
#              (A 1). Digit-BEARING headwords whose digits sit
#              inside a letter token (AB ANT1QUO) are OCR
#              corruption, not numerals; they carry the separate
#              ocr_digit flag so the corruption is counted, not
#              laundered into a type.
# abbreviation a period stands in the headword (A. D), or every
#              alphabetic token is a single letter (X, A B).
# Greek        the body opens with a Greek marker in its first
#              200 chars, or the headword is a Greek letter name.
#              Greek SCRIPT cannot seat: the OCR layer carries
#              zero Greek characters (censused below).
# Latin        the body opens with a Latin marker (Lat. / Lat /
#              L. Lat / L. Lot / Let / Eat. — the last three are
#              OCR readings of "Lat."/"L. Lat.", counted and
#              named, not hidden). Marker-seated only: a term of
#              Latin origin without the marker is NOT claimed
#              Latin here; the expanded heuristic count prints
#              beside it in the stats so the parting is measured.
# multiword    two or more alphabetic tokens, none of the above.
# single       one alphabetic token, none of the above.
# other        everything else (comma forms, symbol forms).
# Flags (independent of primary type): is_multiword, is_hyphenated,
# is_latin_marked, is_greek_marked, ocr_digit, vowel_initial,
# onset_length (first token), ends_us_um, contains_ae_oe.
#
# AMBIGUITY (decode_ambiguity): TRUE if the transformed form,
# normalized to lowercase letters only, either (a) equals another
# DISTINCT source term's transformed form (collision: two terms
# denunciate to one form, so the form cannot decode uniquely), or
# (b) equals an existing headword's normalized form (the
# denunciated form masquerades as a real dictionary term). The two
# seats print as separate columns; the combined flag is their OR.
# =====================================================================

import collections
import csv
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
# MECHANISM: one instrument for the whole strike — Task A's seated
# transform, imported, never copied. DOCTRINE: if Task A's rules
# are ever re-seated, this table re-runs under the new seating by
# import alone; a copied transform would drift and lie.
import pig_latin_test as plt  # noqa: E402

CORPUS = Path.home() / "workspace/blacks-2e/source/blacks-2e-1910_djvu.txt"
ENTRIES = (Path.home()
           / "workspace/your_files/blacks-teachers-editions/2e/entries.json")
ENTRIES_OF_RECORD = 13145

GREEK_LETTERS = set(
    "ALPHA BETA GAMMA DELTA EPSILON ZETA ETA THETA IOTA KAPPA "
    "LAMBDA MU NU XI OMICRON PI RHO SIGMA TAU UPSILON PHI CHI PSI "
    "OMEGA".split())
# MECHANISM: Latin opening markers, OCR variants included and named.
# "Let"/"Eat."/"L. Lot" are the OCR layer's readings of Lat./L. Lat.
LATIN_MARKER = re.compile(
    r"^\s*\(?\s*(Lat\.?|L\.\s*Lat\.?|L\.\s*Lot\.?|Let\b|Eat\.)\b")
GREEK_MARKER = re.compile(r"\b(Greek|Gr\.)\b")


def norm(form):
    """Lowercase letters only — the collision court's normal form.
    Reasoning: case and punctuation are face, not identity, under
    R6/R7; two forms differing only in face decode to one term."""
    return re.sub(r"[^a-z]", "", form.lower())


def alpha_tokens(headword):
    return re.findall(r"[A-Za-z]+", headword)


def onset_length(word):
    """MECHANISM: letters Task A's R1-R3 move, counted by replaying
    the rule's own walk. DOCTRINE: the count describes the seated
    instrument, not English phonology."""
    w = word.lower()
    if not w or w[0] in plt.VOWELS:
        return 0
    i = 0
    while i < len(w):
        c = w[i]
        if c in plt.VOWELS or (c == "y" and i > 0):
            break
        if c == "q" and i + 1 < len(w) and w[i + 1] == "u":
            i += 2
            continue
        i += 1
    return min(i, len(w))


def classify(entry):
    hw = entry["headword"].strip()
    body = entry.get("body", "") or ""
    toks = alpha_tokens(hw)
    flags = {
        "is_multiword": len(toks) > 1,
        "is_hyphenated": "-" in hw,
        "is_latin_marked": bool(LATIN_MARKER.match(body)),
        "is_greek_marked": bool(GREEK_MARKER.search(body[:200]))
                           or hw in GREEK_LETTERS,
        "ocr_digit": any(c.isdigit() for c in hw),
        "vowel_initial": bool(toks) and toks[0][0].lower() in plt.VOWELS,
        "onset_length": onset_length(toks[0]) if toks else 0,
        "ends_us_um": bool(toks) and toks[-1].lower().endswith(("us", "um")),
        "contains_ae_oe": bool(re.search(r"(ae|oe)", hw, re.I)),
    }
    # MECHANISM: priority order seated in the header. DOCTRINE: a
    # Latin multiword phrase is counted Latin (its tongue is the
    # founder's question) and still carries is_multiword=TRUE, so
    # no count is lost to the priority.
    if re.search(r"(?<!\S)\d+(?!\S)", hw):
        htype = "numeral"
    elif "." in hw or (toks and all(len(t) == 1 for t in toks)):
        htype = "abbreviation"
    elif flags["is_greek_marked"]:
        htype = "Greek"
    elif flags["is_latin_marked"]:
        htype = "Latin"
    elif len(toks) > 1:
        htype = "multiword"
    elif len(toks) == 1:
        htype = "single"
    else:
        htype = "other"
    return htype, flags


def build_table(entries):
    rows = []
    for idx, e in enumerate(entries):
        hw = e["headword"].strip()
        htype, flags = classify(e)
        # MECHANISM: Task A's text-face transform (R6 case, R7
        # punctuation, R8 numerals untouched, R9 hyphens split).
        transformed = plt.transform_text(hw)
        rows.append({
            "index": idx + 1,
            "term": hw,
            "transformed": transformed,
            "headword_type": htype,
            **flags,
            "line": e.get("line"),
            "page": e.get("page"),
            "_norm_src": norm(hw),
            "_norm_out": norm(transformed),
        })
    # MECHANISM: collision court. A transformed form collides when
    # >=2 DISTINCT source norms produce it; duplicate entries of
    # one term (the parse's 117 duplicate-key extras) do not by
    # themselves make a form ambiguous.
    by_out = collections.defaultdict(set)
    for r in rows:
        by_out[r["_norm_out"]].add(r["_norm_src"])
    headword_norms = {r["_norm_src"] for r in rows}
    for r in rows:
        r["collides_with_other_transform"] = len(by_out[r["_norm_out"]]) > 1
        r["collides_with_existing_headword"] = (
            r["_norm_out"] in headword_norms
            and r["_norm_out"] != r["_norm_src"])
        r["decode_ambiguity"] = bool(
            r["collides_with_other_transform"]
            or r["collides_with_existing_headword"])
    return rows, by_out


def pronunciation_census(text, entries):
    """MECHANISM: census the pronunciation apparatus where it would
    stand — front matter, diacritics, Greek script, parenthetical
    respellings, 'pronounced' glosses. DOCTRINE: an empty seat is
    printed with its proof (counts at coordinates), never filled
    by invention; every gate carries reasoning + proof + lift."""
    front_end = text.find("BLACK’S  DICTIONARY  OF  LAW")
    front = text[:front_end] if front_end > 0 else ""
    diacritics = {name: sum(text.count(c) for c in chars) for name, chars in {
        "macron (āēīōū)": "āēīōūĀĒĪŌŪ",
        "breve (ăĕĭŏŭ)": "ăĕĭŏŭ",
        "diaeresis (äëïöü)": "äëïöü",
        "acute/grave (áéíóúàè)": "áéíóúàèìòù",
        "stress marks (´`)": "´`",
        "schwa (ə)": "ə",
    }.items()}
    greek_chars = sum(1 for c in text if "Ͱ" <= c <= "Ͽ")
    # Parenthetical immediately after a caps headword: respelling
    # seat candidate. Classified by opening word.
    paren = re.findall(
        r"(?m)^([A-Z][A-Z'’\-]{1,}(?: +[A-Z][A-Z'’\-]+){0,5})\.\s+"
        r"(\([^)]{0,80}\))", text)
    paren_openers = collections.Counter(
        p[1].lstrip("(").split()[0].strip(".,") if p[1].split() else ""
        for p in paren)
    pronounced = [m.start() for m in re.finditer(r"pronounced", text, re.I)]
    # The one phonetic gloss: (pronounced "gauntlett") — located in
    # its entry so the Reference can cite the coordinate.
    gloss = []
    for e in entries:
        if re.search(r'pronounced\s*[“"]', e.get("body", ""), re.I):
            gloss.append({"term": e["headword"],
                          "body_opening": (e["body"][:160]
                                           .replace("\n", " "))})
    return {
        "front_matter_chars": len(front),
        "front_matter_has_pronunciation_key": bool(
            re.search(r"pronun", front, re.I)),
        "front_matter_tables": re.findall(
            r"(?m)^A TABLE.*$|^TABLE.*$", front)[:5],
        "pronun_occurrences_whole_corpus": len(
            re.findall(r"pronun", text, re.I)),
        "pronounced_occurrences": len(pronounced),
        "diacritic_counts": diacritics,
        "greek_script_chars": greek_chars,
        "headword_parentheticals": len(paren),
        "parenthetical_openers_top": paren_openers.most_common(12),
        "respellings_seated": 0,
        "phonetic_glosses": gloss,
    }


# MECHANISM: constructed respelling probe. DOCTRINE: these forms
# are the desk's CONSTRUCTION (tier printed), built to measure
# what the seated transform does to pronunciation MARKS — syllable
# hyphens, stress ´, macron/breve/diaeresis — since Black's 2e
# prints none to measure. They are never presented as Black's.
RESPELLING_PROBE = [
    ("SOVEREIGN", "sŏv´er-ĭn"),
    ("RESERVATION", "rĕz-er-vā´shŭn"),
    ("CERTIORARI", "sûr-shē-ō-rä´rē"),
    ("HABEAS CORPUS", "hā´bē-ăs kôr´pŭs"),
    ("MANDAMUS", "măn-dā´mŭs"),
    ("SUBPOENA", "sŭb-pē´nă"),
    ("IOTA", "ī-ō´tă"),
    ("FLAGPOLE", "flăg´pōl"),
    ("LIVING MAN", "lĭv´ĭng măn"),
    ("GAUNTLET (the one gloss)", "gauntlett"),
    ("NAÏVE (diaeresis seat)", "nä-ēv´"),
    ("QUEUE (qu seat)", "kū"),
]


def respelling_probe():
    out = []
    for term, resp in RESPELLING_PROBE:
        den = plt.transform_text(resp)
        marks = {k: sum(resp.count(c) for c in v) for k, v in {
            "hyphen": "-", "stress": "´`",
            "macron": "āēīōū", "breve": "ăĕĭŏŭ",
            "diaeresis": "äëïöü", "circumflex": "âêîôû"}.items()}
        marks_out = {k: sum(den.count(c) for c in v) for k, v in {
            "hyphen": "-", "stress": "´`",
            "macron": "āēīōū", "breve": "ăĕĭŏŭ",
            "diaeresis": "äëïöü", "circumflex": "âêîôû"}.items()}
        out.append({"term": term, "respelling_constructed": resp,
                    "denunciated_respelling": den,
                    "marks_in": marks, "marks_out": marks_out,
                    "components_in": len(re.split(r"[\s\-]+", resp)),
                    "suffixes_added": len(re.findall(r"(ay|way)\b", den))})
    return out


def appendix_abbreviations(text):
    """MECHANISM: the book's one real table — APPENDIX, TABLE OF
    ABBREVIATIONS (corpus offset of the appendix heading). Line-
    initial candidate entries, OCR-fragile, labelled candidate.
    DOCTRINE: the denunciation table the founder asked to develop
    'from the pronunciation table' seats here in part: no
    pronunciation table stands in this edition (census above), so
    the abbreviation table — the table that DOES stand — is
    denunciated entire beside the every-term table."""
    start = text.find("\nAPPENDIX \n\n\nTABLE  OF  ABBREVIATIONS")
    app = text[start:] if start > 0 else ""
    pat = re.compile(r"^([A-Z][A-Za-z0-9.'’&\- ]{0,35}?)\.\s\s(\S.*)$")
    rows = []
    for line in app.splitlines():
        m = pat.match(line)
        if m:
            abbr = re.sub(r"\s+", " ", m.group(1)).strip() + "."
            rows.append({
                "abbreviation": abbr,
                "denunciated": plt.transform_text(abbr),
                "expansion_opening": m.group(2).strip()[:80],
                "reasoning": "appendix candidate line; transform "
                             "per R1-R8, periods stand (R7)",
            })
    return {"appendix_offset": start, "candidates": len(rows)}, rows


def main():
    entries = json.loads(ENTRIES.read_text(encoding="utf-8"))
    text = CORPUS.read_text(encoding="utf-8", errors="replace")
    # TOLERANCE GATE: extraction equals the entries of record or
    # the run stops and prints the parting. Reasoning: the
    # founder's question is EVERY term; a silent shortfall would
    # falsify the table's claim. Proof: assert below. Lift: a
    # re-seated parse with its own count, named by the coordinator.
    assert len(entries) == ENTRIES_OF_RECORD, (
        f"extraction {len(entries)} != {ENTRIES_OF_RECORD}")
    print(f"EXTRACTION {len(entries)} == entries of record "
          f"{ENTRIES_OF_RECORD} ✓")

    # Independent-parse parting, printed with reasoning: Task A's
    # candidate headword regex, from its body anchor and from the
    # true body opening.
    for label, anchor in (("taskA anchor AB AOTIS", "AB  AOTIS"),
                          ("body opening", "BLACK’S  DICTIONARY")):
        body = text[text.find(anchor):]
        cand = plt.HEADWORD_RE.findall(body)
        print(f"INDEPENDENT PARSE [{label}]: {len(cand)} candidates "
              f"(parting from 13,145: regex misses single-letter, "
              f"digit-bearing, comma and lowercase-maxim headwords, "
              f"and counts running heads; the base parse of record "
              f"governs)")

    rows, by_out = build_table(entries)
    types = collections.Counter(r["headword_type"] for r in rows)
    print("TYPES", dict(types), "sum", sum(types.values()))
    amb = [r for r in rows if r["decode_ambiguity"]]
    coll = [r for r in rows if r["collides_with_other_transform"]]
    exist = [r for r in rows if r["collides_with_existing_headword"]]
    print(f"AMBIGUITY combined {len(amb)} ({100*len(amb)/len(rows):.2f}%) "
          f"· transform-collision {len(coll)} · existing-headword "
          f"{len(exist)}")
    coll_groups = {k: sorted(v) for k, v in by_out.items() if len(v) > 1}
    print(f"COLLISION GROUPS {len(coll_groups)}")
    for k, v in list(sorted(coll_groups.items()))[:15]:
        print(f"  {k} <- {v}")
    print("EXISTING-HEADWORD EXAMPLES",
          [(r["term"], r["transformed"]) for r in exist[:15]])

    latin = [r for r in rows if r["is_latin_marked"]]
    print(f"LATIN-MARKED {len(latin)} · vowel-initial "
          f"{sum(r['vowel_initial'] for r in latin)} · ends -us/-um "
          f"{sum(r['ends_us_um'] for r in latin)} · ae/oe "
          f"{sum(r['contains_ae_oe'] for r in latin)} · onset>=2 "
          f"{sum(r['onset_length'] >= 2 for r in latin)} · onset>=3 "
          f"{sum(r['onset_length'] >= 3 for r in latin)}")
    # Expanded Latin heuristic: Latinate endings, unmarked — the
    # parting between marker-seated and form-guessed, measured.
    expanded = [r for r in rows if not r["is_latin_marked"]
                and re.search(r"(us|um|io|is|ae|orum|arum)$",
                              norm(r["term"]))]
    print(f"LATIN EXPANDED-HEURISTIC (unmarked, Latinate ending) "
          f"{len(expanded)} — NOT seated as Latin, printed as parting")

    pron = pronunciation_census(text, entries)
    print("PRONUNCIATION CENSUS", json.dumps(pron, ensure_ascii=False))
    probe = respelling_probe()
    for p in probe:
        print(f"PROBE {p['term']}: {p['respelling_constructed']} -> "
              f"{p['denunciated_respelling']}")
    app_stats, app_rows = appendix_abbreviations(text)
    print("APPENDIX", app_stats)

    # ---- write outputs -------------------------------------------
    cols = ["index", "term", "transformed", "headword_type",
            "decode_ambiguity", "collides_with_other_transform",
            "collides_with_existing_headword", "is_multiword",
            "is_hyphenated", "is_latin_marked", "is_greek_marked",
            "ocr_digit", "vowel_initial", "onset_length",
            "ends_us_um", "contains_ae_oe", "line", "page"]
    with open(HERE / "denunciation-table.csv", "w", newline="",
              encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        for r in rows:
            w.writerow({c: r[c] for c in cols})
    (HERE / "denunciation-table.json").write_text(json.dumps(
        [{c: r[c] for c in cols} for r in rows],
        ensure_ascii=False, indent=0), encoding="utf-8")
    with open(HERE / "denunciation-abbreviations.csv", "w",
              newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(app_rows[0].keys()))
        w.writeheader()
        w.writerows(app_rows)

    def ex(pred, n=12):
        return [(r["term"], r["transformed"]) for r in rows if pred(r)][:n]

    stats = {
        "entries": len(rows),
        "types": dict(types),
        "flags": {f: sum(bool(r[f]) for r in rows) for f in
                  ("is_multiword", "is_hyphenated", "is_latin_marked",
                   "is_greek_marked", "ocr_digit", "vowel_initial",
                   "ends_us_um", "contains_ae_oe")},
        "ambiguity": {
            "combined": len(amb),
            "combined_pct": round(100 * len(amb) / len(rows), 2),
            "transform_collision_rows": len(coll),
            "existing_headword_rows": len(exist),
            "collision_groups": len(coll_groups),
            "collision_examples": dict(list(
                sorted(coll_groups.items()))[:25]),
            "existing_examples": [(r["term"], r["transformed"])
                                  for r in exist[:25]],
            "uniquely_decodable_pct": round(
                100 * (len(rows) - len(coll)) / len(rows), 2),
        },
        "latin": {
            "marked": len(latin),
            "vowel_initial": sum(r["vowel_initial"] for r in latin),
            "ends_us_um": sum(r["ends_us_um"] for r in latin),
            "ae_oe": sum(r["contains_ae_oe"] for r in latin),
            "onset_ge2": sum(r["onset_length"] >= 2 for r in latin),
            "onset_ge3": sum(r["onset_length"] >= 3 for r in latin),
            "onset_dist": dict(collections.Counter(
                r["onset_length"] for r in latin)),
            "expanded_heuristic_unmarked": len(expanded),
            "examples": ex(lambda r: r["is_latin_marked"], 20),
            "ae_oe_examples": ex(
                lambda r: r["is_latin_marked"] and r["contains_ae_oe"]),
            "us_um_examples": ex(
                lambda r: r["is_latin_marked"] and r["ends_us_um"]),
        },
        "pronunciation": pron,
        "respelling_probe": probe,
        "appendix": app_stats,
        "failure_examples": {
            "numeral": ex(lambda r: r["headword_type"] == "numeral"),
            "abbreviation": ex(
                lambda r: r["headword_type"] == "abbreviation"),
            "ocr_digit": ex(lambda r: r["ocr_digit"]),
            "hyphenated": ex(lambda r: r["is_hyphenated"]),
            "x_initial": ex(lambda r: r["term"].startswith("X")),
            "y_initial": ex(lambda r: r["term"].startswith("Y")),
            "silent_kn_wr_ps": ex(lambda r: r["term"].startswith(
                ("KN", "WR", "PS"))),
            "greek": ex(lambda r: r["headword_type"] == "Greek", 20),
            "multiword": ex(lambda r: r["headword_type"] == "multiword"),
        },
        "worked": {t: plt.transform_text(t) for t in (
            "SOVEREIGN", "LIVING MAN", "FLAGPOLE", "RESERVATION",
            "CERTIORARI", "IOTA", "U.S.", "HABEAS CORPUS",
            "MANDAMUS", "SUBPOENA", "ALL RIGHTS RESERVED",
            "WITHOUT PREJUDICE", "X", "Y", "KNIGHT", "QUEUE",
            "ABLE-BODIED", "A. D.")},
    }
    (HERE / "denunciation-stats.json").write_text(
        json.dumps(stats, ensure_ascii=False, indent=1), encoding="utf-8")
    print("WROTE denunciation-table.csv/.json, "
          "denunciation-abbreviations.csv, denunciation-stats.json")
    print("WORKED", stats["worked"])


if __name__ == "__main__":
    main()

# =====================================================================
# Closing motto: "Method of Science. Aim of Religion."
# 93 — Live, Love, and let Love, Live.
# =====================================================================
