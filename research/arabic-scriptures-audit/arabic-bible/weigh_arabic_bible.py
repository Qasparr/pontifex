#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "at the mouth of two witnesses, or at the mouth of three
# witnesses, shall the matter be established" — Deuteronomy 19:15.
#
# WEIGH_ARABIC_BIBLE.PY — the PONTIFEX battery for SOURCE 2 of the
# Arabic Scriptures Audit Program: the Van Dyck Arabic Bible's
# title, its parts, its sixty-six book titles, the foundational
# terms its own text foregrounds, and the cast of Ruth — every form
# weighed in the Arabic abjad bank by the house engine, with the
# bank's provenance and the form's unpriced letters riding each
# result, and the cross-bank bridge register computed over the
# terms that carry honest forms in more than one tongue.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 16° 46' Sagittarius (256° 46' ecliptical), Luna in 14° 49'
# Sagittarius (254° 49' ecliptical), dies Martis, Moon 10 / Day 12
# of 28, Anno V:xii e.n. (2026-12-08 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
#
# MECHANISM: every Arabic form is weighed at the house engine's
# arabic_abjad door (engine.weigh, tables.py ARABIC_ABJAD,
# provenance ATTESTED). Forms are seated only where a tradition
# carries them: book titles are the Van Dyck text's own \h titles
# (diacritics stripped by vd_corpus, published rule); foundational
# terms are seated only if the stripped form occurs in the corpus's
# verse text, and its occurrence count is printed as its witness;
# a term the corpus does not carry prints NOT-SEATED, never a
# transliteration fabricated for the grid. Cross-bank forms for
# Ruth's cast are the Ruth pilot's own seated forms
# (pontifex/research/ruth-pilot/weigh_ruth_apparatus.py), credited;
# the JESUS / MESSIAH / TORAH seats carry the traditions' own
# spellings, with the Greek TORAH seat refused in the open (the
# Greek tradition translates Torah as νόμος; it does not
# transliterate it, so no Greek form is seated).
# DOCTRINE: each word is weighed in its own tongue; the purpose is
# the bridge — a shared number across honest banks. A bridge is
# printed only where two banks agree on the same term; a value with
# no bridge stands at its own tier without apology, and a foreign
# bank with no other link that agrees is a find, not a failure.
# The exhibit of record, راعوث = 777, is recomputed here from its
# letters by the engine, never assumed.
# =====================================================================

import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path.home() / "workspace" / "pontifex"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from pontifex import engine  # noqa: E402
import vd_corpus  # noqa: E402

HERE = Path(__file__).resolve().parent
HOUSE_NUMBERS = (13, 31, 77, 93, 777)


def weigh_ar(form):
    """Weigh one Arabic form at the engine's abjad door.

    Returns value, letter-by-letter breakdown, and the letters the
    bank does not price (printed, never repaired — the pilot's
    silence discipline).
    """
    r = engine.weigh(form, "arabic_abjad")
    bd = [[tok, val] for tok, val in r["breakdown"]]
    want = Counter(form.replace(" ", ""))
    got = Counter(tok for tok, _ in bd)
    unpriced = sorted((want - got).elements())
    return {"form": form, "value": r["value"], "breakdown": bd,
            "unpriced": unpriced, "provenance": r["provenance"]}


def weigh_phrase(forms):
    """A phrase's weight is the sum of its words' weights, each
    word weighed separately — spaces carry no letter and no value.
    """
    parts = [weigh_ar(f) for f in forms]
    return {"forms": forms, "value": sum(p["value"] for p in parts),
            "parts": parts}


# -------------------------------------------------------------------
# MECHANISM: the title and the parts. الكتاب المقدس is the Van Dyck
# edition's own title for itself (its copr.htm: «الكتاب المقدس
# باللغة العربية، فان دايك»); العهد القديم / العهد الجديد are the
# tradition's own names for its two parts; الإنجيل and التوراة are
# the names the text itself uses for the Gospel and the Law.
# -------------------------------------------------------------------
TITLE_TERMS = [
    ("THE TITLE", ["الكتاب", "المقدس"]),
    ("OLD TESTAMENT", ["العهد", "القديم"]),
    ("NEW TESTAMENT", ["العهد", "الجديد"]),
    ("THE GOSPEL (bare)", ["إنجيل"]),
    ("THE GOSPEL (articled)", ["الإنجيل"]),
    ("THE TORAH (articled, as the text cites it)", ["التوراة"]),
    ("THE TORAH (bare)", ["توراة"]),
    ("THE PSALTER (the tradition's other name)", ["الزبور"]),
]

# -------------------------------------------------------------------
# MECHANISM: foundational terms — the words the text itself
# foregrounds (its God, its Lord, its Christ, its Spirit, and the
# John 1 / John 14 nouns: الكلمة، النور، الحياة، الحق، الطريق).
# Each is seated only on a corpus occurrence witness.
# -------------------------------------------------------------------
FOUNDATIONAL = [
    ("ALLAH", "الله"), ("THE LORD", "الرب"), ("JESUS", "يسوع"),
    ("THE MESSIAH", "المسيح"), ("MESSIAH (bare)", "مسيح"),
    ("THE HOLY SPIRIT", None),  # phrase, handled below
    ("THE WORD", "الكلمة"), ("THE LIGHT", "النور"),
    ("THE LIFE", "الحياة"), ("THE TRUTH", "الحق"),
    ("PEACE", "السلام"), ("LOVE", "المحبة"), ("FAITH", "الإيمان"),
    ("THE PROPHET", "النبي"), ("THE KING", "الملك"),
    ("THE SHEPHERD", "الراعي"), ("THE DOOR", "الباب"),
    ("THE WAY", "الطريق"), ("THE BREAD", "الخبز"),
    ("THE WATER", "الماء"), ("THE LAW (Van Dyck's word)", "الناموس"),
]

# -------------------------------------------------------------------
# MECHANISM: the Ruth cast's Arabic forms — the Ruth pilot's seated
# forms, credited entire (weigh_ruth_apparatus.py, FORMS["arabic"]).
# EPHRATH stands NOT-SEATED by absence, as the pilot seats it.
# -------------------------------------------------------------------
RUTH_ARABIC = {
    "ELIMELECH": "أليمالك", "NAOMI": "نعمي", "MAHLON": "محلون",
    "CHILION": "كليون", "ORPAH": "عرفة", "RUTH": "راعوث",
    "MARA": "مرة", "BOAZ": "بوعز", "OBED": "عوبيد", "JESSE": "يسى",
    "DAVID": "داود", "PHAREZ": "فارص", "HEZRON": "حصرون",
    "RAM": "رام", "AMMINADAB": "عميناداب", "NAHSHON": "نحشون",
    "SALMON": "سلمون", "TAMAR": "ثامار", "RACHEL": "راحيل",
    "LEAH": "ليئة", "MOAB": "موآب", "BETHLEHEM": "بيت لحم",
    "JUDAH": "يهوذا", "ISRAEL": "إسرائيل",
    # EPHRATH: NOT-SEATED by absence (the pilot's seat stands).
}

# -------------------------------------------------------------------
# MECHANISM: the cross-bank register. Hebrew / Greek / Latin forms
# are the Ruth pilot's seated forms for the cast terms; JESUS,
# MESSIAH and TORAH carry the traditions' own spellings: Hebrew
# ישוע / משיח / תורה (the Masoretic words themselves), Greek
# Ιησους / Μεσσιας (the New Testament's own forms — Μεσσίας is its
# transliteration, John 1:41 and 4:25, where Χριστός is its
# translation and is not seated as the same word), Latin IESVS /
# MESSIAS / — (the Vulgate translates Torah as lex; no Latin
# transliteration is seated), English the received names.
# -------------------------------------------------------------------
CROSS = {
    "RUTH": {"arabic": "راعوث", "hebrew": "רות", "greek": "Ρουθ",
             "latin": "RVTH", "english": "RUTH"},
    "DAVID": {"arabic": "داود", "hebrew": "דוד", "greek": "Δαυιδ",
              "latin": "DAVID", "english": "DAVID"},
    "MOAB": {"arabic": "موآب", "hebrew": "מואב", "greek": "Μωαβ",
             "latin": "MOAB", "english": "MOAB"},
    "ISRAEL": {"arabic": "إسرائيل", "hebrew": "ישראל",
               "greek": "Ισραηλ", "latin": "ISRAEL",
               "english": "ISRAEL"},
    "JUDAH": {"arabic": "يهوذا", "hebrew": "יהודה", "greek": "Ιουδα",
              "latin": "IVDA", "english": "JUDAH"},
    "BETHLEHEM": {"arabic": None, "hebrew": "בית לחם",
                  "greek": "Βηθλεεμ", "latin": "BETHLEEM",
                  "english": "BETHLEHEM"},
    "JESUS": {"arabic": "يسوع", "hebrew": "ישוע", "greek": "Ιησους",
              "latin": "IESVS", "english": "JESUS"},
    "MESSIAH": {"arabic": "مسيح", "hebrew": "משיח",
                "greek": "Μεσσιας", "latin": "MESSIAS",
                "english": "MESSIAH"},
    "TORAH": {"arabic": "توراة", "hebrew": "תורה", "greek": None,
              "latin": None, "english": "TORAH"},
}
DOORS = {
    "arabic": lambda w: engine.weigh(w, "arabic_abjad"),
    "hebrew": lambda w: engine.weigh(w, "hebrew"),
    "greek": lambda w: engine.weigh(w, "greek"),
    "latin_ordinal": lambda w: engine.weigh(w, "latin_ordinal"),
    "agrippa": lambda w: engine.weigh(w, "agrippa"),
}


def main():
    books = [vd_corpus.parse_book(c) for c in vd_corpus.BOOK_ORDER]
    # MECHANISM: occurrence witnesses are counted on the FOLDED
    # corpus (vd_corpus.fold_variants) — the Van Dyck printing
    # writes the article with the wasla alif (ٱلله، ٱلناموس), and a
    # witness that cannot see the text's own dress is no witness.
    # The weighing itself never folds: it reads the engine's seats.
    corpus_text = vd_corpus.fold_variants(
        "\n".join(vd_corpus.verse_text(b) for b in books))

    out = {"title_terms": [], "books": [], "foundational": [],
           "ruth_cast": [], "cross": [], "bridges": [],
           "house_number_seats": []}

    def note_house(seat, form, value):
        if value in HOUSE_NUMBERS:
            out["house_number_seats"].append(
                {"seat": seat, "form": form, "value": value})

    # The title and the parts.
    for label, words in TITLE_TERMS:
        w = weigh_phrase(words)
        out["title_terms"].append({"label": label, **w})
        note_house(label, " ".join(words), w["value"])

    # The sixty-six book titles, the text's own \h forms.
    for b in books:
        words = b["title"].split()
        w = weigh_phrase(words)
        out["books"].append({"code": b["code"], "title": b["title"],
                              **w})
        note_house("BOOK " + b["code"], b["title"], w["value"])

    # The foundational terms, on corpus witness.
    for label, form in FOUNDATIONAL:
        if label == "THE HOLY SPIRIT":
            forms = ["الروح", "القدس"]
            occ = corpus_text.count("الروح القدس")
            w = weigh_phrase(forms)
            out["foundational"].append(
                {"label": label, "occurrences_phrase": occ, **w})
            note_house(label, " ".join(forms), w["value"])
            continue
        occ = corpus_text.count(vd_corpus.fold_variants(form))
        if occ == 0:
            out["foundational"].append(
                {"label": label, "form": form,
                 "status": "NOT-SEATED",
                 "reason": "form does not occur in the corpus"})
            continue
        w = weigh_ar(form)
        out["foundational"].append(
            {"label": label, "occurrences": occ, **w})
        note_house(label, form, w["value"])

    # The Ruth cast in Arabic.
    for term, form in RUTH_ARABIC.items():
        w = weigh_ar(form)
        out["ruth_cast"].append({"term": term, **w})
        note_house("RUTH-CAST " + term, form, w["value"])
    out["ruth_cast"].append(
        {"term": "EPHRATH", "status": "NOT-SEATED",
         "reason": "no independent Arabic place-form verified; the "
                   "text seats the adjective الأفراتي (the pilot's "
                   "seat stands)"})

    # THE EXHIBIT OF RECORD, recomputed from its letters.
    ruth = weigh_ar("راعوث")
    out["exhibit_ruth_777"] = {
        **ruth, "expected_arithmetic": "200+1+70+6+500",
        "agrees_with_record": ruth["value"] == 777}

    # The cross-bank register and its bridges.
    for term, forms in CROSS.items():
        seats = {}
        if term == "BETHLEHEM":
            seats["arabic"] = weigh_phrase(["بيت", "لحم"])
        for bank in ("arabic", "hebrew", "greek"):
            if term == "BETHLEHEM" and bank == "arabic":
                continue
            form = forms.get(bank)
            if form is None:
                seats[bank] = {"status": "NOT-SEATED",
                               "reason": "the tradition translates, "
                                         "does not transliterate"}
                continue
            if bank == "arabic":
                seats[bank] = weigh_ar(form)
            else:
                r = DOORS[bank](form)
                seats[bank] = {"form": form, "value": r["value"],
                               "breakdown": [[t, v] for t, v in
                                             r["breakdown"]],
                               "provenance": r["provenance"]}
        for bank in ("latin_ordinal", "agrippa"):
            form = forms.get("latin")
            if form is None:
                seats[bank] = {"status": "NOT-SEATED",
                               "reason": "the tradition translates, "
                                         "does not transliterate"}
                continue
            r = DOORS[bank](form)
            seats[bank] = {"form": form, "value": r["value"],
                           "breakdown": [[t, v] for t, v in
                                         r["breakdown"]],
                           "provenance": r["provenance"]}
        r = DOORS["latin_ordinal"](forms["english"])
        seats["english_ordinal"] = {
            "form": forms["english"], "value": r["value"],
            "breakdown": [[t, v] for t, v in r["breakdown"]],
            "provenance": r["provenance"]}
        out["cross"].append({"term": term, "seats": seats})
        filled = [(k, s) for k, s in seats.items()
                  if s.get("value") is not None]
        for i in range(len(filled)):
            for j in range(i + 1, len(filled)):
                if filled[i][1]["value"] == filled[j][1]["value"]:
                    rec = {
                        "term": term, "value": filled[i][1]["value"],
                        "bank_a": filled[i][0],
                        "form_a": filled[i][1].get("form"),
                        "bank_b": filled[j][0],
                        "form_b": filled[j][1].get("form")}
                    # DOCTRINE: the Latin-ordinal and English-
                    # ordinal seats are one table in two dresses
                    # (IESVS / JESUS is the same name in classical
                    # and English spelling) — an identity, not a
                    # bridge. A bridge needs two honest banks and
                    # two tongues' own forms.
                    if ({rec["bank_a"], rec["bank_b"]} ==
                            {"latin_ordinal", "english_ordinal"}):
                        rec["class"] = "IDENTITY (same form, same " \
                                       "table family) — not a bridge"
                        out.setdefault("identities", []).append(rec)
                    else:
                        rec["class"] = "BRIDGE"
                        out["bridges"].append(rec)

    (HERE / "data" / "weighing.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=1),
        encoding="utf-8")

    # The printed battery face.
    print("=== TITLE AND PARTS (abjad, ATTESTED bank) ===")
    for t in out["title_terms"]:
        print(f'{t["label"]}: {" ".join(t["forms"])} = {t["value"]}')
    print("=== BOOK TITLES: 66 weighed ===")
    for b in out["books"]:
        print(f'{b["code"]}: {b["title"]} = {b["value"]}')
    print("=== FOUNDATIONAL ===")
    for f in out["foundational"]:
        if f.get("status") == "NOT-SEATED":
            print(f'{f["label"]}: NOT-SEATED — {f["reason"]}')
        elif "forms" in f:
            print(f'{f["label"]}: {" ".join(f["forms"])} = '
                  f'{f["value"]} (phrase occurs '
                  f'{f["occurrences_phrase"]}x)')
        else:
            print(f'{f["label"]}: {f["form"]} = {f["value"]} '
                  f'(occurs {f["occurrences"]}x, unpriced '
                  f'{f["unpriced"]})')
    print("=== RUTH CAST (Arabic) ===")
    for s in out["ruth_cast"]:
        if s.get("status") == "NOT-SEATED":
            print(f'{s["term"]}: NOT-SEATED — {s["reason"]}')
        else:
            print(f'{s["term"]}: {s["form"]} = {s["value"]} '
                  f'(unpriced {s["unpriced"]})')
    e = out["exhibit_ruth_777"]
    print("=== EXHIBIT OF RECORD ===")
    print("RUTH راعوث breakdown:", e["breakdown"], "=", e["value"],
          "| agrees with 777 of record:", e["agrees_with_record"])
    print("=== CROSS-BANK ===")
    for c in out["cross"]:
        row = {k: (s.get("value", "NOT-SEATED"))
               for k, s in c["seats"].items()}
        print(c["term"], row)
    print("=== BRIDGES (same term, equal value, two banks) ===")
    for b in out["bridges"]:
        print("BRIDGE", b["term"], b["value"], b["bank_a"], "<->",
              b["bank_b"])
    if not out["bridges"]:
        print("(none — printed, not repaired)")
    print("=== IDENTITIES (same form, same table family) ===")
    for b in out.get("identities", []):
        print("IDENTITY", b["term"], b["value"], b["bank_a"], "<->",
              b["bank_b"], "— not a bridge")
    print("=== HOUSE-NUMBER SEATS (13/31/77/93/777) ===")
    for s in out["house_number_seats"]:
        print(" ", s["seat"], s["form"], "=", s["value"])
    n = (len(out["title_terms"]) + len(out["books"]) +
         len(out["foundational"]) + len(out["ruth_cast"]))
    filled = n - sum(1 for grp in ("title_terms", "foundational",
                                   "ruth_cast")
                     for s in out[grp] if s.get("status") ==
                     "NOT-SEATED")
    print(f"SEATS TOTAL {n} | FILLED {filled} | "
          f"NOT-SEATED {n - filled}")


if __name__ == "__main__":
    main()
