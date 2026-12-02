#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "at the mouth of two witnesses, or at the mouth of three
# witnesses, shall the matter be established" — Deuteronomy 19:15.
#
# WEIGH_RUTH_APPARATUS.PY — computes the twelve-tongues witness
# apparatus for THE 1611 RVTH PILOT: every name, place, and renamed
# name in the Book of Ruth weighed in its own tongue's seated bank,
# by the house engine, with the bank's own provenance riding each
# result. Seats the engine refuses are recorded as refusals, never
# repaired here.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
#
# MECHANISM: FORMS (below) carries, per term and per tongue, the
# form the tongue's own Bible tradition carries (Masoretic, LXX,
# Van Dyck, Vulgate in classical spelling, the Japanese / Armenian /
# Georgian / Synodal / Korean Bibles) or, where a tradition carries
# no verified form at this desk, no form at all — the seat then
# prints NOT-SEATED by absence. Each form is weighed at its tongue's
# door (engine.kana / geez / geez_mint / armenian / cyrillic /
# coptic / hangul) or at the raw bank (engine.weigh) as the house
# seats it. Exceptions are caught and recorded with the failing
# coordinate. Output: apparatus.json (every seat: form, value,
# breakdown, bank provenance) + tallies + the bridge register
# (same term, equal value, two tongues) computed over all seats.
# DOCTRINE: the script proposes no value of its own; every number
# in the pilot is the engine's, recomputed at build time, so the
# instrument and its data can never part.
# =====================================================================

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path.home() / "workspace/pontifex"))
from pontifex import engine  # noqa: E402

HERE = Path(__file__).resolve().parent

# MECHANISM: the term register — the persons of the book (including
# the genealogy of chapter 4 and the two women of 4:11), the renamed
# name MARA, and the places. Order follows the book's own order of
# first naming, the genealogy last in its chapter-4 order.
TERMS = [
    "ELIMELECH", "NAOMI", "MAHLON", "CHILION", "ORPAH", "RUTH",
    "MARA", "BOAZ", "OBED", "JESSE", "DAVID",
    "PHAREZ", "HEZRON", "RAM", "AMMINADAB", "NAHSHON", "SALMON",
    "TAMAR", "RACHEL", "LEAH",
    "MOAB", "BETHLEHEM", "EPHRATH", "JUDAH", "ISRAEL",
]

# MECHANISM: per-tongue forms. A missing key = no form carried =
# NOT-SEATED by absence (the section text prints the reason).
FORMS = {
    "hebrew": {
        "ELIMELECH": "אלימלך", "NAOMI": "נעמי", "MAHLON": "מחלון",
        "CHILION": "כליון", "ORPAH": "ערפה", "RUTH": "רות",
        "MARA": "מרא", "BOAZ": "בעז", "OBED": "עובד", "JESSE": "ישי",
        "DAVID": "דוד", "PHAREZ": "פרץ", "HEZRON": "חצרון",
        "RAM": "רם", "AMMINADAB": "עמינדב", "NAHSHON": "נחשון",
        "SALMON": "שלמון", "TAMAR": "תמר", "RACHEL": "רחל",
        "LEAH": "לאה", "MOAB": "מואב", "BETHLEHEM": "בית לחם",
        "EPHRATH": "אפרת", "JUDAH": "יהודה", "ISRAEL": "ישראל",
    },
    "greek": {
        "ELIMELECH": "Ελιμελεχ", "NAOMI": "Νωεμιν", "MAHLON": "Μααλων",
        "CHILION": "Χελαιων", "ORPAH": "Ορφα", "RUTH": "Ρουθ",
        "MARA": "Πικρια", "BOAZ": "Βοοζ", "OBED": "Ωβηδ",
        "JESSE": "Ιεσσαι", "DAVID": "Δαυιδ", "PHAREZ": "Φαρες",
        "HEZRON": "Εσρων", "RAM": "Αραμ", "AMMINADAB": "Αμιναδαβ",
        "NAHSHON": "Ναασσων", "SALMON": "Σαλμων", "TAMAR": "Θαμαρ",
        "RACHEL": "Ραχηλ", "LEAH": "Λεια", "MOAB": "Μωαβ",
        "BETHLEHEM": "Βηθλεεμ", "EPHRATH": "Εφραθα", "JUDAH": "Ιουδα",
        "ISRAEL": "Ισραηλ",
    },
    "arabic": {
        "ELIMELECH": "أليمالك", "NAOMI": "نعمي", "MAHLON": "محلون",
        "CHILION": "كليون", "ORPAH": "عرفة", "RUTH": "راعوث",
        "MARA": "مرة", "BOAZ": "بوعز", "OBED": "عوبيد",
        "JESSE": "يسى", "DAVID": "داود", "PHAREZ": "فارص",
        "HEZRON": "حصرون", "RAM": "رام", "AMMINADAB": "عميناداب",
        "NAHSHON": "نحشون", "SALMON": "سلمون", "TAMAR": "ثامار",
        "RACHEL": "راحيل", "LEAH": "ليئة", "MOAB": "موآب",
        "BETHLEHEM": "بيت لحم", "JUDAH": "يهوذا", "ISRAEL": "إسرائيل",
        # EPHRATH: no form — the Arabic text seats the adjective
        # (الأفراتي, the Ephrathite); no independent place-form is
        # verified at this desk. NOT-SEATED by absence.
    },
    "latin": {
        "ELIMELECH": "ELIMELECH", "NAOMI": "NOEMI", "MAHLON": "MAALON",
        "CHILION": "CHELION", "ORPAH": "ORPHA", "RUTH": "RVTH",
        "MARA": "MARA", "BOAZ": "BOOZ", "OBED": "OBED",
        "JESSE": "ISAI", "DAVID": "DAVID", "PHAREZ": "PHARES",
        "HEZRON": "ESROM", "RAM": "ARAM", "AMMINADAB": "AMINADAB",
        "NAHSHON": "NAASON", "SALMON": "SALMON", "TAMAR": "THAMAR",
        "RACHEL": "RACHEL", "LEAH": "LIA", "MOAB": "MOAB",
        "BETHLEHEM": "BETHLEEM", "EPHRATH": "EPHRATA", "JUDAH": "IVDA",
        "ISRAEL": "ISRAEL",
    },
    "kana": {
        "ELIMELECH": "エリメレク", "NAOMI": "ナオミ", "MAHLON": "マフロン",
        "CHILION": "キリオン", "ORPAH": "オルパ", "RUTH": "ルツ",
        "MARA": "マラ", "BOAZ": "ボアズ", "OBED": "オベデ",
        "JESSE": "エッサイ", "DAVID": "ダビデ", "PHAREZ": "ペレツ",
        "HEZRON": "ヘツロン", "RAM": "ラム", "AMMINADAB": "アミナダブ",
        "NAHSHON": "ナフション", "SALMON": "サルモン", "TAMAR": "タマル",
        "RACHEL": "ラケル", "LEAH": "レア", "MOAB": "モアブ",
        "BETHLEHEM": "ベツレヘム", "EPHRATH": "エフラタ", "JUDAH": "ユダ",
        "ISRAEL": "イスラエル",
    },
    "geez": {
        # Only the forms the Ethiopic tradition itself carries and
        # this desk can stand behind: the book's own title-name and
        # the tradition's David. All other seats NOT-SEATED by
        # absence — no transliteration is fabricated for this grid.
        "RUTH": "ሩት", "DAVID": "ዳዊት",
    },
    "armenian": {
        "ELIMELECH": "Եղիմելէք", "NAOMI": "Նոյեմի", "MAHLON": "Մաաղոն",
        "ORPAH": "Օրփա", "RUTH": "Ռութ", "MARA": "Մարա",
        "BOAZ": "Բոոս", "OBED": "Ոբէդ", "JESSE": "Յեսսէ",
        "DAVID": "Դաւիթ", "PHAREZ": "Փարէս", "HEZRON": "Եսրոմ",
        "AMMINADAB": "Ամինադաբ", "NAHSHON": "Նաասոն",
        "SALMON": "Սաղմոն", "TAMAR": "Թամար", "RACHEL": "Ռաքէլ",
        "LEAH": "Լիա", "MOAB": "Մովաբ", "BETHLEHEM": "Բեթղեհէմ",
        "JUDAH": "Յուդա", "ISRAEL": "Իսրայէլ",
        # CHILION, RAM, EPHRATH: forms not verified at this desk.
    },
    "coptic": {
        # The Sahidic tradition receives its names from the Greek;
        # the seats below are the tradition's received spellings.
        # The rest are NOT-SEATED by absence at this desk.
        "NAOMI": "ⲛⲱⲉⲙⲓⲛ", "RUTH": "ⲣⲟⲩⲑ", "BOAZ": "ⲃⲟⲟⲍ",
        "DAVID": "ⲇⲁⲩⲉⲓⲇ", "MOAB": "ⲙⲱⲁⲃ",
        "BETHLEHEM": "ⲃⲏⲑⲗⲉⲉⲙ", "ISRAEL": "ⲓⲥⲣⲁⲏⲗ",
    },
    "georgian": {
        "ELIMELECH": "ელიმელექი", "NAOMI": "ნოემი", "MAHLON": "მაჰლონი",
        "CHILION": "ქილიონი", "ORPAH": "ორფა", "RUTH": "რუთი",
        "MARA": "მარა", "BOAZ": "ბოოსი", "OBED": "ობედი",
        "JESSE": "იესი", "DAVID": "დავითი", "PHAREZ": "ფარესი",
        "HEZRON": "ესრომი", "RAM": "არამი", "AMMINADAB": "ამინადაბი",
        "NAHSHON": "ნაასონი", "SALMON": "სალმონი", "TAMAR": "თამარი",
        "RACHEL": "რაქელი", "LEAH": "ლეა", "MOAB": "მოაბი",
        "BETHLEHEM": "ბეთლემი", "EPHRATH": "ეფრათა", "JUDAH": "იუდა",
        "ISRAEL": "ისრაელი",
    },
    "cyrillic": {
        "ELIMELECH": "Елимелех", "NAOMI": "Ноеминь", "MAHLON": "Махлон",
        "CHILION": "Хилеон", "ORPAH": "Орфа", "RUTH": "Руфь",
        "MARA": "Мара", "BOAZ": "Вооз", "OBED": "Овид",
        "JESSE": "Иессей", "DAVID": "Давид", "PHAREZ": "Фарес",
        "HEZRON": "Есром", "RAM": "Арам", "AMMINADAB": "Аминадав",
        "NAHSHON": "Наассон", "SALMON": "Салмон", "TAMAR": "Фамарь",
        "RACHEL": "Рахиль", "LEAH": "Лия", "MOAB": "Моав",
        "BETHLEHEM": "Вифлеем", "EPHRATH": "Ефрафа", "JUDAH": "Иуда",
        "ISRAEL": "Израиль",
    },
    "hangul": {
        "ELIMELECH": "엘리멜렉", "NAOMI": "나오미", "MAHLON": "말론",
        "CHILION": "기룐", "ORPAH": "오르바", "RUTH": "룻",
        "MARA": "마라", "BOAZ": "보아스", "OBED": "오벳",
        "JESSE": "이새", "DAVID": "다윗", "PHAREZ": "베레스",
        "HEZRON": "헤스론", "RAM": "람", "AMMINADAB": "아미나답",
        "NAHSHON": "나손", "SALMON": "살몬", "TAMAR": "다말",
        "RACHEL": "라헬", "LEAH": "레아", "MOAB": "모압",
        "BETHLEHEM": "베들레헴", "EPHRATH": "에브라다", "JUDAH": "유다",
        "ISRAEL": "이스라엘",
    },
}

# MECHANISM: Glagolitic forms are built letter-by-letter from the
# Synodal forms above — a transliteration, tier CONSTRUCTED, its
# reasoning printed in the instrument. Mapping by the Glagolitic
# alphabet's own seats (az, buky, vede, ...).
GLAG_MAP = {
    "А": "Ⰰ", "Б": "Ⰱ", "В": "Ⰲ", "Г": "Ⰳ", "Д": "Ⰴ", "Е": "Ⰵ",
    "Ж": "Ⰶ", "З": "Ⰸ", "И": "Ⰹ", "І": "Ⰺ", "К": "Ⰻ", "Л": "Ⰼ",
    "М": "Ⰽ", "Н": "Ⰿ", "О": "Ⱀ", "П": "Ⱁ", "Р": "Ⱂ", "С": "Ⱃ",
    "Т": "Ⱄ", "У": "Ⱅ", "Ф": "Ⱆ", "Х": "Ⱇ", "Ц": "Ⱋ", "Ч": "Ⱌ",
    "Ш": "Ⱍ", "Ъ": "Ⱎ", "Ы": "Ⱏ", "Ь": "Ⱐ", "Э": "Ⰵ", "Ю": "Ⱑ",
    "Я": "Ⱓ",
}
FORMS["glagolitic"] = {}
for _term, _cyr in FORMS["cyrillic"].items():
    try:
        FORMS["glagolitic"][_term] = "".join(
            GLAG_MAP[ch] for ch in _cyr.upper())
    except KeyError:
        pass  # unmapped letter: seat stays NOT-SEATED by absence

# MECHANISM: the door or bank each tongue is weighed at, as the
# house seats it. Latin carries two banks (ordinal + Agrippa) under
# one tongue; Ge'ez carries the mint door beside the raw bank.
DOORS = {
    "hebrew": lambda w: engine.weigh(w, "hebrew"),
    "greek": lambda w: engine.weigh(w, "greek"),
    "arabic": lambda w: engine.weigh(w, "arabic_abjad"),
    "latin_ordinal": lambda w: engine.weigh(w, "latin_ordinal"),
    "agrippa": lambda w: engine.weigh(w, "agrippa"),
    "kana": engine.kana,
    "geez": engine.geez,
    "geez_mint": engine.geez_mint,
    "armenian": engine.armenian,
    "coptic": engine.coptic,
    "georgian": lambda w: engine.weigh(w, "georgian"),
    "cyrillic": engine.cyrillic,
    "glagolitic": lambda w: engine.weigh(w, "glagolitic"),
    "hangul": engine.hangul,
}

# Tongue -> list of (bank-seat, forms-key). Latin expands to two
# seats over one forms table; Ge'ez likewise (bank + mint door).
SEATS = [
    ("hebrew", "hebrew"), ("greek", "greek"), ("arabic", "arabic"),
    ("latin_ordinal", "latin"), ("agrippa", "latin"),
    ("kana", "kana"), ("geez", "geez"), ("geez_mint", "geez"),
    ("armenian", "armenian"), ("coptic", "coptic"),
    ("georgian", "georgian"), ("cyrillic", "cyrillic"),
    ("glagolitic", "glagolitic"), ("hangul", "hangul"),
    ("english_ordinal", None), ("english_agrippa", None),
]


def abc_value(word):
    """The ABC apparatus seat: A=1 ... G=7, every other letter 0.

    Declared rule of the house ABC bank; computed here, in the open,
    physically separate from the tongue apparatus.
    """
    return sum((ord(ch) - 64) if "A" <= ch <= "G" else 0
               for ch in word.upper())


def _norm_form(seat_name, form):
    """The form as the door itself dresses it, for silence-counting.

    Greek doors read lowercase; the Armenian and Cyrillic doors read
    uppercase; Hangul doors decompose syllables to jamo entire (no
    syllable can be silent — the door's hinge prices initial ㅇ at
    0 by law, which is a price, not a silence), so Hangul forms are
    returned as their own breakdown's alphabet and never compared.
    """
    if seat_name == "greek":
        return form.lower()
    if seat_name in ("armenian", "cyrillic"):
        return form.upper()
    return form


def main():
    seats = []
    for term in TERMS:
        for seat_name, forms_key in SEATS:
            if seat_name == "english_ordinal":
                form, door = term, DOORS["latin_ordinal"]
            elif seat_name == "english_agrippa":
                form, door = term, DOORS["agrippa"]
            else:
                door = DOORS[seat_name]
                form = FORMS.get(forms_key, {}).get(term)
            if form is None:
                seats.append({"term": term, "seat": seat_name,
                              "status": "NOT-SEATED",
                              "reason": "no form carried"})
                continue
            try:
                r = door(form)
                bd = [[tok, val] for tok, val in r["breakdown"]]
                if seat_name == "hangul":
                    unpriced = []
                else:
                    from collections import Counter
                    want = Counter(_norm_form(seat_name, form))
                    got = Counter(tok for tok, _ in bd)
                    unpriced = sorted((want - got).elements())
                seats.append({
                    "term": term, "seat": seat_name, "status": "FILLED",
                    "form": form, "value": r["value"],
                    "breakdown": bd,
                    "unpriced": unpriced,
                    "bank_provenance": r["provenance"],
                })
            except Exception as exc:  # the engine refused: record it
                seats.append({"term": term, "seat": seat_name,
                              "status": "NOT-SEATED", "form": form,
                              "reason": "engine refusal: %s" % exc})
    # The ABC apparatus, computed entire (nulls published).
    abc = {term: abc_value(term) for term in TERMS}
    # Tallies per seat.
    tallies = {}
    for seat_name, _ in SEATS:
        rows = [s for s in seats if s["seat"] == seat_name]
        tallies[seat_name] = {
            "filled": sum(1 for s in rows if s["status"] == "FILLED"),
            "not_seated": sum(1 for s in rows
                              if s["status"] == "NOT-SEATED"),
        }
    # Bridges: same term, equal value, two different seats.
    bridges = []
    for term in TERMS:
        filled = [s for s in seats
                  if s["term"] == term and s["status"] == "FILLED"]
        for i in range(len(filled)):
            for j in range(i + 1, len(filled)):
                if filled[i]["value"] == filled[j]["value"]:
                    bridges.append({
                        "term": term, "value": filled[i]["value"],
                        "seat_a": filled[i]["seat"],
                        "form_a": filled[i]["form"],
                        "seat_b": filled[j]["seat"],
                        "form_b": filled[j]["form"],
                    })
    # House-number seats (77 / 93 / 777 / 13 / 31): reported, not
    # forced — the register of seats whose value lands on a number
    # the house already carries.
    house_numbers = [s for s in seats if s["status"] == "FILLED"
                     and s["value"] in (13, 31, 77, 93, 777)]
    out = {"terms": TERMS, "seats": seats, "tallies": tallies,
           "bridges": bridges, "house_number_seats": house_numbers,
           "abc": abc}
    (HERE / "apparatus.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print("seats:", len(seats), "| filled:",
          sum(1 for s in seats if s["status"] == "FILLED"),
          "| not-seated:",
          sum(1 for s in seats if s["status"] == "NOT-SEATED"))
    print("bridges:", len(bridges))
    for b in bridges:
        print("  BRIDGE", b["term"], b["value"], b["seat_a"], "<->",
              b["seat_b"])
    print("house-number seats:")
    for s in house_numbers:
        print("  ", s["term"], s["seat"], s["form"], "=", s["value"])
    for name, t in tallies.items():
        print("tally", name, t)


if __name__ == "__main__":
    main()
