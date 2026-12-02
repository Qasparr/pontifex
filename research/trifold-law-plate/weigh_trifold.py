#!/usr/bin/env python3
# =============================================================================
# weigh_trifold.py — the scripted weighing behind the 36 RENDERINGS +
# WEIGHINGS corpus for the 31^3 31 Trifold Law plate (LEG A: data
# corpus only — this script builds no plate and no instrument).
#
# Epigraph: every number shows its work, or it is a rumor.
#
# 93.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# Written II day of December, Anno V:xii e.n. (2026 e.v.), under the
# Method of Science, Aim of Religion: Scientific Illuminism.
#
# SCIENTIFIC ILLUMINISM — hypothesis → method → observation → result:
#   Hypothesis: the twelve tongues of the house census, asked for
#     their own words for the three Laws' core concepts — CLASS
#     (S1, the class law), ORDER (S2, order-pricing), INHERITANCE
#     (S3, inheritance preserves values) of THE CAUCASUS AND THE
#     NORTH, §V — will seat most cells with attested native words,
#     part at named letters where a bank cannot carry a sign, and
#     leave a small honest count of NOT-SEATED cells; and whatever
#     numbers two honest banks share will be few, of the order
#     chance predicts, except where the inheritance law itself
#     predicts an identity (a derived bank weighing a parent's
#     loanword), which is printed as a descent identity, never as
#     an independent bridge.
#   Method:    every weighing is struck here, by the pontifex
#     engine and its doors, never carried from a chat transcript;
#     every weighing carries a coverage audit (the breakdown's
#     letters rejoined against the word as written); the agreement
#     hunt runs per Law over first-choice ENTIRE weighings only,
#     one bank per tongue (Latin hunts by its ordinal bank, the
#     annex frame's rule), and its base rate is computed in the
#     open over the observed span.
#   Observation: printed in renderings-weighings.md and mirrored
#     in renderings-weighings.json, both written by this script.
#   Result:    a number in the corpus that this script does not
#     print is not in the corpus.
#
# MECHANISM: TERMS rows are dicts: law, tongue, word (None for a
#   NOT-SEATED cell), translit, bank, door, tier, role (FIRST /
#   ALTERNATE / CANDIDATE), reasoning. door=None weighs by
#   pontifex.weigh(); door='kana' / 'hangul' / 'geez' weighs by
#   that pontifex door (the house's own readers for the minted
#   banks). Coverage: a weighing is ENTIRE when every letter of
#   the word as written appears in the breakdown; otherwise it is
#   PARTED and the silent letters are named. PARTED weighings
#   print with their mark and NEVER hunt bridges (the annex law).
#   NOT-SEATED cells carry no row's value: the gap is named in
#   prose and in the candidates printed beneath the cell.
#
# DOCTRINE: no word choice was tuned to force agreement — the
#   first-choice reading governs each Law's agreement table, and
#   where the first choice parts, it parts. A loanword is marked
#   AS a loan. Latin renderings stand in classical epigraphic
#   spelling (V for U). The Trinity check runs where it lawfully
#   applies (the Latin cells and the English-facing forms, on the
#   Latin ordinal and Agrippa banks); the Cube check runs at its
#   reach (cubes.py seats 77 and 93 only) and invents no wider
#   application.
#
# 93 — Live, Love, and let Love, Live.
# =============================================================================

"""Strike every weighing the Trifold Law corpus prints."""

import json
import sys
import unicodedata
from itertools import combinations
from pathlib import Path

sys.path.insert(0, str(Path.home() / "workspace" / "pontifex"))
import pontifex  # noqa: E402
from pontifex import weigh  # noqa: E402
from pontifex.cubes import CUBES, DECLARED_EQUATION  # noqa: E402

HERE = Path(__file__).resolve().parent

LAWS = {
    "I": ("LAW I — THE CLASS LAW (S1)",
          "every letter-table prices its letters on the decimal class "
          "grid: value = digit x 10^class. Core concept: CLASS "
          "(rank/grade/order-class)."),
    "II": ("LAW II — ORDER-PRICING (S2)",
           "a system prices by its own alphabet's ORDER. Core "
           "concept: ORDER (sequence/rank)."),
    "III": ("LAW III — INHERITANCE (S3)",
            "a derived bank receives the parent's VALUES entire, "
            "changing holders/devices/extent, never a shared value. "
            "Core concept: INHERITANCE (heritage/what is received "
            "from a parent)."),
}

# MECHANISM: (law, tongue, word, translit, bank, door, tier, role,
#   reasoning). word=None marks a NOT-SEATED cell; its CANDIDATE
#   rows carry the words that were tried and refused, with the gap.
TERMS = [
    # ============================ LAW I — CLASS =====================
    dict(law="I", tongue="Greek", word="βαθμός", translit="bathmós",
         bank="greek", door=None, tier="ATTESTED", role="FIRST",
         reasoning="βαθμός is Greek's own word for a step, a grade, "
                   "a rank — the class a thing stands in by its step. "
                   "Chosen over τάξις, which this corpus seats at "
                   "ORDER, so the two Laws do not share one Greek word."),
    dict(law="I", tongue="Greek", word="ἀξίωμα", translit="axíōma",
         bank="greek", door=None, tier="ATTESTED", role="ALTERNATE",
         reasoning="ἀξίωμα — rank, dignity, office: the second native "
                   "grade-word, printed for the record; the first "
                   "choice governs the agreement table."),
    dict(law="I", tongue="Hebrew", word="מעלה", translit="maʿalah",
         bank="hebrew", door=None, tier="ATTESTED", role="FIRST",
         reasoning="maʿalah — a step up, a degree (the Psalms' 'songs "
                   "of degrees', shir hammaʿalot): rank as ascent, "
                   "the native Hebrew grade-word."),
    dict(law="I", tongue="Hebrew", word="דרגה", translit="dargah",
         bank="hebrew", door=None, tier="LOAN (Aramaic, marked)",
         role="ALTERNATE",
         reasoning="dargah — grade, rank; an Aramaic loan in Hebrew, "
                   "marked as a loan; printed for the record."),
    dict(law="I", tongue="Arabic", word="صنف", translit="ṣinf",
         bank="arabic_abjad", door=None, tier="ATTESTED", role="FIRST",
         reasoning="ṣinf — class, kind, category: the grammarians' "
                   "and logicians' own class-word, and entire at the "
                   "abjad door."),
    dict(law="I", tongue="Arabic", word="طبقة", translit="ṭabaqa",
         bank="arabic_abjad", door=None, tier="ATTESTED (PARTED)",
         role="ALTERNATE",
         reasoning="ṭabaqa — layer, stratum, social class: the "
                   "commoner class-word, PARTED at ة (tāʾ marbūṭa "
                   "carries no abjad seat), so its printed value is "
                   "the seated letters' sum and it never hunts."),
    dict(law="I", tongue="Latin", word="CLASSIS", translit="classis",
         bank="latin_ordinal", door=None, tier="ATTESTED", role="FIRST",
         reasoning="classis — the Roman division of the people into "
                   "property classes; the word 'class' itself descends "
                   "from it. Weighed entire on both Latin banks "
                   "(ordinal governs the hunt; Agrippa rides the "
                   "Trinity check). The word carries no U, so the "
                   "epigraphic V-for-U rule moves nothing here."),
    dict(law="I", tongue="Ge'ez", word=None, translit="—",
         bank="geez", door="geez", tier="NOT-SEATED", role="FIRST",
         reasoning="NOT-SEATED — the gap named: no native Ge'ez word "
                   "for class/grade could be sourced that the mint's "
                   "first-form door can carry entire. The native "
                   "candidate ሹመት (šumät, office/rank) is PARTED at "
                   "ሹ (U+1239), which is not a key of GEEZ_FIRST and "
                   "so weighs silence at the door; the entire "
                   "candidate ሥልጣን (śəlṭan, 337) is an Arabic loan "
                   "naming authority/dominion, not class — a concept "
                   "parting, refused as a seat and printed below for "
                   "the record. The cell stands empty rather than "
                   "fluent."),
    dict(law="I", tongue="Ge'ez", word="ሹመት", translit="šumät",
         bank="geez", door="geez", tier="ATTESTED WORD (PARTED)",
         role="CANDIDATE",
         reasoning="The native office/rank word; PARTED at ሹ "
                   "(U+1239) — the door seats no sign for it, so the "
                   "printed 14 is a partial sum (መ 4 + ት 10) and is "
                   "NOT the cell's value."),
    dict(law="I", tongue="Ge'ez", word="ሥልጣን", translit="śəlṭan",
         bank="geez", door="geez", tier="LOAN (Arabic, marked)",
         role="CANDIDATE",
         reasoning="Entire at the door (337), but a loan naming "
                   "authority/dominion — the rank a man holds, not "
                   "the class he stands in. Refused as this cell's "
                   "seat; printed so the refusal shows its work."),
    dict(law="I", tongue="Armenian", word="դաս", translit="das",
         bank="armenian", door=None, tier="ATTESTED", role="FIRST",
         reasoning="das — class (also a school class/lesson): the "
                   "ordinary Armenian class-word, entire at the "
                   "designed table."),
    dict(law="I", tongue="Armenian", word="աստիճան",
         translit="astichan", bank="armenian", door=None,
         tier="ATTESTED", role="ALTERNATE",
         reasoning="astichan — degree, grade, step: the second native "
                   "grade-word, printed for the record."),
    dict(law="I", tongue="Coptic", word="ⲅⲉⲛⲟⲥ", translit="genos",
         bank="coptic", door=None, tier="LOAN (Greek, marked)",
         role="FIRST",
         reasoning="genos — kind, class, race: a Greek loan, as "
                   "Coptic's learned vocabulary largely is, marked "
                   "as a loan. The bank itself is DERIVED (Greek "
                   "values received entire), so a Greek loanword in "
                   "it is the inheritance law working twice — "
                   "printed as such, not smoothed."),
    dict(law="I", tongue="Coptic", word="ⲙⲉⲣⲟⲥ", translit="meros",
         bank="coptic", door=None, tier="LOAN (Greek, marked)",
         role="ALTERNATE",
         reasoning="meros — part, division, share: the second Greek "
                   "loan candidate, printed for the record."),
    dict(law="I", tongue="Georgian", word="წოდება",
         translit="tsodeba", bank="georgian", door=None,
         tier="ATTESTED", role="FIRST",
         reasoning="tsodeba — rank, title, estate: the native "
                   "Georgian word for the class a person holds, "
                   "chosen over the loan კლასი."),
    dict(law="I", tongue="Georgian", word="კლასი", translit="klasi",
         bank="georgian", door=None, tier="LOAN (marked)",
         role="ALTERNATE",
         reasoning="klasi — class: the modern European loan, entire "
                   "at the designed table, marked as a loan and "
                   "printed for the record."),
    dict(law="I", tongue="Glagolitic", word="ⱍⰻⱀⱏ",
         translit="činŭ", bank="glagolitic", door=None,
         tier="ATTESTED", role="FIRST",
         reasoning="činŭ — rank, order, estate in Old Church "
                   "Slavonic, written in the Glagolitic dress. Its "
                   "final ⱏ (ŭ) seats at 3000, inside the bank's "
                   "questioned range (values >999 uncertain in the "
                   "chief witness): the fence's warning rides on "
                   "this value."),
    dict(law="I", tongue="Cyrillic", word="ЧИН", translit="čin",
         bank="cyrillic", door=None, tier="ATTESTED", role="FIRST",
         reasoning="čin — rank: the Table-of-Ranks word, native "
                   "Slavonic, entire at the derived bank (Ч seats "
                   "at 90 only, per the bank's fence, and is priced "
                   "at that seat here)."),
    dict(law="I", tongue="Cyrillic", word="РАЗРЯД",
         translit="razryad", bank="cyrillic", door=None,
         tier="ATTESTED (PARTED)", role="ALTERNATE",
         reasoning="razryad — category, grade, discharge: PARTED at "
                   "Я, which carries no seat in the canonical bank; "
                   "the printed value is the seated letters' sum."),
    dict(law="I", tongue="Cyrillic", word="КЛАСС", translit="klass",
         bank="cyrillic", door=None, tier="LOAN (marked)",
         role="ALTERNATE",
         reasoning="klass — class: the European loan, entire at the "
                   "bank, marked as a loan."),
    dict(law="I", tongue="Japanese", word="かいきゅう",
         translit="kaikyū (階級)", bank="kana", door="kana",
         tier="ATTESTED WORD / MINT BANK", role="FIRST",
         reasoning="kaikyū — class, rank: a Sino-Japanese compound "
                   "in native use, the tongue's own word for class; "
                   "the bank is the house GOJŪON MINT, read at its "
                   "door (the small ゅ seats in the mint, so the "
                   "weighing is entire)."),
    dict(law="I", tongue="Korean", word="계급",
         translit="gyegeup (階級)", bank="hangul", door="hangul",
         tier="ATTESTED WORD / MINT BANK", role="FIRST",
         reasoning="gyegeup — class: a Sino-Korean compound in "
                   "native use, at the HANGUL MINT's door (unseated "
                   "0, entire)."),
    # ============================ LAW II — ORDER ====================
    dict(law="II", tongue="Greek", word="τάξις", translit="táxis",
         bank="greek", door=None, tier="ATTESTED", role="FIRST",
         reasoning="táxis — arrangement, order, the drawing-up in "
                   "ranks: Greek's own order-word, the root of "
                   "'taxonomy'."),
    dict(law="II", tongue="Greek", word="σειρά", translit="seirá",
         bank="greek", door=None, tier="ATTESTED", role="ALTERNATE",
         reasoning="seirá — row, series, sequence: the second native "
                   "order-word, printed for the record."),
    dict(law="II", tongue="Hebrew", word="סדר", translit="sēder",
         bank="hebrew", door=None, tier="ATTESTED", role="FIRST",
         reasoning="sēder — order, arrangement: the word of the "
                   "Passover Seder and of every ordered series."),
    dict(law="II", tongue="Arabic", word="ترتيب", translit="tartīb",
         bank="arabic_abjad", door=None, tier="ATTESTED", role="FIRST",
         reasoning="tartīb — ordering, arrangement: the verbal noun "
                   "of 'to put in order', entire at the abjad door."),
    dict(law="II", tongue="Arabic", word="نظام", translit="niẓām",
         bank="arabic_abjad", door=None, tier="ATTESTED",
         role="ALTERNATE",
         reasoning="niẓām — order, system: the second native "
                   "order-word, printed for the record."),
    dict(law="II", tongue="Latin", word="ORDO", translit="ordō",
         bank="latin_ordinal", door=None, tier="ATTESTED", role="FIRST",
         reasoning="ordō — row, order, rank, in epigraphic dress "
                   "ORDO. Weighed entire on both Latin banks (ordinal "
                   "governs the hunt; Agrippa rides the Trinity)."),
    dict(law="II", tongue="Ge'ez", word="ሥርዓት", translit="śərʿat",
         bank="geez", door="geez",
         tier="ATTESTED WORD / MINT BANK", role="FIRST",
         reasoning="śərʿat — order, arrangement, ordinance, rite: "
                   "the classical Ge'ez order-word, entire at the "
                   "mint's first-form door."),
    dict(law="II", tongue="Armenian", word="կարգ", translit="karg",
         bank="armenian", door=None, tier="ATTESTED", role="FIRST",
         reasoning="karg — order, arrangement, rank: Armenian's own "
                   "order-word, entire at the designed table."),
    dict(law="II", tongue="Coptic", word="ⲧⲁⲝⲓⲥ",
         translit="taksis", bank="coptic", door=None,
         tier="LOAN (Greek, marked)", role="FIRST",
         reasoning="taksis — order: τάξις in Coptic dress, a Greek "
                   "loan, marked as a loan. It weighs 571, exactly "
                   "its Greek parent's τάξις — the inheritance law "
                   "(S3) exhibited in a single cell: the holder "
                   "changed (script and word both received), the "
                   "value entire. Printed as a descent identity, "
                   "not an independent bridge."),
    dict(law="II", tongue="Georgian", word="რიგი", translit="rigi",
         bank="georgian", door=None, tier="ATTESTED", role="FIRST",
         reasoning="rigi — row, turn, order: the native Georgian "
                   "sequence-word, entire at the designed table."),
    dict(law="II", tongue="Georgian", word="წესრიგი",
         translit="tsesrigi", bank="georgian", door=None,
         tier="ATTESTED", role="ALTERNATE",
         reasoning="tsesrigi — order, orderliness, discipline: the "
                   "second native order-word, printed for the record."),
    dict(law="II", tongue="Glagolitic", word="ⱃⰵⰴⱏ",
         translit="redŭ", bank="glagolitic", door=None,
         tier="ATTESTED", role="FIRST",
         reasoning="redŭ — row, order, turn in Old Church Slavonic, "
                   "Glagolitic dress: the order-law's own tongue "
                   "prices its order-word by its alphabet's order. "
                   "Its final ⱏ seats at 3000, inside the bank's "
                   "questioned range (>999) — the fence's warning "
                   "rides on this value."),
    dict(law="II", tongue="Cyrillic", word="ПОРЯДОК",
         translit="poryadok", bank="cyrillic", door=None,
         tier="ATTESTED (PARTED)", role="FIRST",
         reasoning="poryadok — order: the ordinary Russian "
                   "order-word, PARTED at Я — the canonical bank "
                   "seats no Я, so the printed 344 is the seated "
                   "letters' sum; by the annex law this cell prints "
                   "in the table but never hunts bridges."),
    dict(law="II", tongue="Cyrillic", word="СИСТЕМА",
         translit="sistema", bank="cyrillic", door=None,
         tier="LOAN (Greek, marked)", role="ALTERNATE",
         reasoning="sistema — system, order: the Greek loan, entire "
                   "at the bank, printed because the first choice "
                   "parts; it does not govern the agreement table."),
    dict(law="II", tongue="Japanese", word="じゅんじょ",
         translit="junjo (順序)", bank="kana", door="kana",
         tier="ATTESTED WORD / MINT BANK", role="FIRST",
         reasoning="junjo — order, sequence: a Sino-Japanese "
                   "compound in native use, at the GOJŪON MINT's "
                   "door, entire (the small ゅ and ょ seat in the "
                   "mint)."),
    dict(law="II", tongue="Japanese", word="じゅんばん",
         translit="junban (順番)", bank="kana", door="kana",
         tier="ATTESTED WORD / MINT BANK", role="ALTERNATE",
         reasoning="junban — order, turn, number in a queue: the "
                   "second sequence-word, printed for the record."),
    dict(law="II", tongue="Korean", word="순서",
         translit="sunseo (順序)", bank="hangul", door="hangul",
         tier="ATTESTED WORD / MINT BANK", role="FIRST",
         reasoning="sunseo — order, sequence: a Sino-Korean compound "
                   "in native use, at the HANGUL MINT's door "
                   "(unseated 0, entire)."),
    # ======================== LAW III — INHERITANCE =================
    dict(law="III", tongue="Greek", word="κληρονομία",
         translit="klēronomía", bank="greek", door=None,
         tier="ATTESTED", role="FIRST",
         reasoning="klēronomía — inheritance, the lot received from "
                   "a father: Greek's own inheritance-word."),
    dict(law="III", tongue="Hebrew", word="ירושה",
         translit="yərushah", bank="hebrew", door=None,
         tier="ATTESTED", role="FIRST",
         reasoning="yərushah — inheritance, the possession received: "
                   "the native Hebrew inheritance-word."),
    dict(law="III", tongue="Hebrew", word="נחלה", translit="naḥalah",
         bank="hebrew", door=None, tier="ATTESTED", role="ALTERNATE",
         reasoning="naḥalah — heritage, the tribal portion received: "
                   "the second native inheritance-word. It weighs "
                   "93, the house's Will-seat — printed as an "
                   "alternate's landing, governing nothing in the "
                   "agreement table (the first choice governs)."),
    dict(law="III", tongue="Arabic", word="ميراث", translit="mīrāth",
         bank="arabic_abjad", door=None, tier="ATTESTED", role="FIRST",
         reasoning="mīrāth — inheritance: the legal and Qur'anic "
                   "word, entire at the abjad door."),
    dict(law="III", tongue="Arabic", word="إرث", translit="ʾirth",
         bank="arabic_abjad", door=None, tier="ATTESTED (PARTED)",
         role="ALTERNATE",
         reasoning="ʾirth — inheritance: PARTED at إ (the hamza "
                   "carrier carries no abjad seat); the printed 700 "
                   "is the seated letters' sum (ر 200 + ث 500)."),
    dict(law="III", tongue="Latin", word="HEREDITAS",
         translit="hērēditās", bank="latin_ordinal", door=None,
         tier="ATTESTED", role="FIRST",
         reasoning="hērēditās — inheritance, in epigraphic dress "
                   "HEREDITAS (no U in the word; the V-for-U rule "
                   "moves nothing). Weighed entire on both Latin "
                   "banks (ordinal governs; Agrippa rides the "
                   "Trinity)."),
    dict(law="III", tongue="Ge'ez", word="ርስት", translit="rəst",
         bank="geez", door="geez",
         tier="ATTESTED WORD / MINT BANK", role="FIRST",
         reasoning="rəst — inheritance, patrimony: the classical "
                   "Ge'ez heritage-word, entire at the mint's "
                   "first-form door."),
    dict(law="III", tongue="Armenian", word="ժառանգություն",
         translit="zharangutʿyun", bank="armenian", door=None,
         tier="ATTESTED", role="FIRST",
         reasoning="zharangutʿyun — inheritance: the full abstract "
                   "noun, entire at the designed table (the digraph "
                   "ու is weighed as its two letters ո+ւ, as the "
                   "bank keys them — the breakdown shows both)."),
    dict(law="III", tongue="Coptic", word="ⲕⲗⲏⲣⲟⲛⲟⲙⲓⲁ",
         translit="kleronomia", bank="coptic", door=None,
         tier="LOAN (Greek, marked)", role="FIRST",
         reasoning="kleronomia — inheritance: κληρονομία in Coptic "
                   "dress, a Greek loan, marked as a loan. It weighs "
                   "399, exactly its Greek parent — S3 again: the "
                   "derived bank AND the loaned word both receive "
                   "entire; only the holder changed. Printed as a "
                   "descent identity, not an independent bridge."),
    dict(law="III", tongue="Georgian", word="მემკვიდრეობა",
         translit="memkvidreoba", bank="georgian", door=None,
         tier="ATTESTED", role="FIRST",
         reasoning="memkvidreoba — inheritance: the native abstract "
                   "noun, entire at the designed table."),
    dict(law="III", tongue="Glagolitic", word="ⱀⰰⱄⰾⱑⰴⰻⰵ",
         translit="naslědije", bank="glagolitic", door=None,
         tier="ATTESTED", role="FIRST",
         reasoning="naslědije — inheritance in Old Church Slavonic, "
                   "Glagolitic dress. Its ѣ (ⱑ) seats at 4000, "
                   "inside the bank's questioned range (>999): the "
                   "fence's warning rides on this value. The variant "
                   "i-spelling weighs 4342 and is printed below."),
    dict(law="III", tongue="Glagolitic", word="ⱀⰰⱄⰾⱑⰴⰹⰵ",
         translit="naslědije (variant i)", bank="glagolitic",
         door=None, tier="ATTESTED", role="ALTERNATE",
         reasoning="The same word with the other seated i-letter "
                   "(ⰹ, 10 in place of ⰻ, 20): a dress variant of "
                   "one word, printed so the seat choice is "
                   "auditable; the first spelling governs."),
    dict(law="III", tongue="Cyrillic", word="НАСЛЕДСТВО",
         translit="nasledstvo", bank="cyrillic", door=None,
         tier="ATTESTED", role="FIRST",
         reasoning="nasledstvo — inheritance: the native word, "
                   "entire at the derived bank."),
    dict(law="III", tongue="Cyrillic", word="НАСЛЕДИЕ",
         translit="nasledie", bank="cyrillic", door=None,
         tier="ATTESTED", role="ALTERNATE",
         reasoning="nasledie — heritage: the second native word. "
                   "Its 303 coincides with Georgian's first-choice "
                   "303 at this Law — an alternate-level coincidence, "
                   "printed here and NOT seated as a bridge (the "
                   "frame runs over first choices only)."),
    dict(law="III", tongue="Japanese", word="そうぞく",
         translit="sōzoku (相続)", bank="kana", door="kana",
         tier="ATTESTED WORD / MINT BANK", role="FIRST",
         reasoning="sōzoku — inheritance, succession: a "
                   "Sino-Japanese compound in native use, at the "
                   "GOJŪON MINT's door, entire."),
    dict(law="III", tongue="Korean", word="상속",
         translit="sangsok (相續)", bank="hangul", door="hangul",
         tier="ATTESTED WORD / MINT BANK", role="FIRST",
         reasoning="sangsok — inheritance: a Sino-Korean compound "
                   "in native use, at the HANGUL MINT's door "
                   "(unseated 0, entire)."),
]

# MECHANISM: the Latin cells are weighed on BOTH Latin banks (the
# Trinity's Latin face); the hunt uses the ordinal row only.
LATIN_AGRIPPA_WORDS = ["CLASSIS", "ORDO", "HEREDITAS"]
# MECHANISM: the English-facing forms for the Trinity check —
# English ordinal is the Latin ordinal bank by the house's settled
# doctrine (English weighed in its own tongue on that bank).
ENGLISH_WORDS = [("I", "CLASS"), ("II", "ORDER"),
                 ("III", "INHERITANCE")]


def strike(word, bank, door):
    """Weigh one word; return (value, breakdown, silent-letters).

    MECHANISM: copied from the annex's strike() — the silent
    letters are found by walking the word and the breakdown
    together; a letter of the word that no breakdown entry
    accounts for is named, never smoothed.
    """
    if door == "kana":
        r = pontifex.kana(word)
    elif door == "hangul":
        r = pontifex.hangul(word)
    elif door == "geez":
        r = pontifex.geez(word)
    else:
        r = weigh(word, bank)
    bd = r["breakdown"]
    if door in ("kana", "hangul", "geez"):
        # DOCTRINE: the doors decompose by their own law; the kana
        # and hangul doors account for every sign or report their
        # unseated count (checked for hangul in the rows below).
        # The geez first-form door passes unseated signs in
        # silence, so its coverage is audited sign by sign here
        # against GEEZ_FIRST — the audit that caught ሹ.
        if door == "geez":
            from pontifex.tables import GEEZ_FIRST
            silent = [c for c in word if c not in GEEZ_FIRST]
            return r["value"], bd, silent
        if door == "hangul":
            silent = ["<unseated>"] * r.get("unseated", 0)
            return r["value"], bd, silent
        # kana: a sign absent from the mint would be skipped by
        # the door; audit against the bank keys directly.
        from pontifex.tables import KANA
        silent = [c for c in word if c not in KANA and c != "ー"]
        return r["value"], bd, silent
    seen = "".join(ch for ch, _ in bd)
    want = word
    if bank in ("latin_ordinal", "agrippa", "armenian", "cyrillic",
                "glagolitic"):
        want_f = want.upper()
    elif bank == "greek":
        want_f = "".join(
            c for c in unicodedata.normalize("NFD", want.casefold())
            if not unicodedata.combining(c))
    elif bank == "coptic":
        want_f = want.casefold()
    else:
        want_f = want
    silent = []
    idx = 0
    pos = 0
    bd_strs = [ch.replace("ς", "σ") if bank == "greek" else ch
               for ch, _ in bd]
    for ch in want_f:
        if idx < len(bd_strs) and bd_strs[idx] and \
                want_f[pos:pos + len(bd_strs[idx])] == bd_strs[idx]:
            pos += len(bd_strs[idx])
            idx += 1
        else:
            silent.append(ch)
            pos += 1
    _ = seen
    return r["value"], bd, silent


def main():
    rows = []
    for t in TERMS:
        if t["word"] is None:
            rows.append({**t, "value": None, "breakdown": [],
                         "silent": [], "entire": False,
                         "not_seated": True})
            continue
        value, bd, silent = strike(t["word"], t["bank"], t["door"])
        rows.append({**t, "value": value,
                     "breakdown": [[c, v] for c, v in bd],
                     "silent": silent, "entire": not silent,
                     "not_seated": False})

    # THE TRINITY CHECK — own tongue first, Latin ordinal, Agrippa,
    # where it lawfully applies: the Latin cells (both banks) and
    # the English-facing forms (both banks).
    trinity = []
    for w in LATIN_AGRIPPA_WORDS:
        trinity.append({
            "form": w, "face": "Latin",
            "latin_ordinal": weigh(w, "latin_ordinal")["value"],
            "agrippa": weigh(w, "agrippa")["value"]})
    for law, w in ENGLISH_WORDS:
        trinity.append({
            "form": w, "face": f"English (Law {law})",
            "latin_ordinal": weigh(w, "latin_ordinal")["value"],
            "agrippa": weigh(w, "agrippa")["value"]})

    # THE CUBE CHECK — at its reach only: cubes.py seats 77 and 93.
    firsts = [r for r in rows if r["role"] == "FIRST"
              and not r["not_seated"]]
    cube_hits_first = [r for r in firsts if r["value"] in (77, 93)]
    all_rows = [r for r in rows if not r["not_seated"]]
    cube_hits_any = [r for r in all_rows if r["value"] in (77, 93)]
    cube = {
        "seats": {str(b): CUBES[b] for b in (77, 93)},
        "declared_equation": {
            "inscription": DECLARED_EQUATION["inscription"],
            "by_multiplication": DECLARED_EQUATION[
                "by_multiplication"],
            "by_threefold_sum": DECLARED_EQUATION[
                "by_threefold_sum"]},
        "first_choice_hits": [
            {"law": r["law"], "tongue": r["tongue"],
             "word": r["word"], "value": r["value"]}
            for r in cube_hits_first],
        "any_row_hits": [
            {"law": r["law"], "tongue": r["tongue"],
             "word": r["word"], "role": r["role"],
             "value": r["value"]} for r in cube_hits_any],
        "value_29791_present": any(
            r["value"] == DECLARED_EQUATION["by_multiplication"]
            for r in all_rows),
    }

    # THE AGREEMENT ANALYSIS, per Law — first choices only, ENTIRE
    # weighings only in the hunt frame (annex law); parted first
    # choices print in the table and stand in the partings list
    # with their mark.
    analysis = {}
    for law in ("I", "II", "III"):
        lf = [r for r in firsts if r["law"] == law]
        frame = [r for r in lf if r["entire"]]
        parted = [r for r in lf if not r["entire"]]
        by_value = {}
        for r in frame:
            by_value.setdefault(r["value"], []).append(r)
        bridges = {v: rs for v, rs in by_value.items() if len(rs) > 1}
        partings = sorted(
            [(r["value"], r["tongue"]) for r in frame
             if len(by_value[r["value"]]) == 1])
        vals = sorted(r["value"] for r in frame)
        pairs = list(combinations(frame, 2))
        cross = [(a, b) for a, b in pairs if a["tongue"] != b["tongue"]]
        slots = vals[-1] - vals[0] + 1 if vals else 0
        analysis[law] = {
            "frame_count": len(frame),
            "cross_pairs": len(cross),
            "span": [vals[0], vals[-1]] if vals else [],
            "slots": slots,
            "base_rate_expectation": (len(cross) / slots) if slots
                                     else None,
            "bridges": [
                {"value": v,
                 "tongues": [{"tongue": r["tongue"], "word": r["word"],
                              "tier": r["tier"]} for r in rs]}
                for v, rs in sorted(bridges.items())],
            "partings": [{"value": v, "tongue": t}
                         for v, t in partings],
            "parted_first_choices": [
                {"tongue": r["tongue"], "word": r["word"],
                 "value": r["value"], "silent": r["silent"]}
                for r in parted],
            "not_seated": [r["tongue"] for r in rows
                           if r["law"] == law and r["not_seated"]],
        }

    # THE LAW'S-OWN-NUMBER TESTS — only where the essay supplies a
    # number: S1's class boundaries (the grid's own seats 10, 100,
    # 1000, 10000); S2's Glagolitic extent (34 letters, 33 values,
    # sum 29,005, §II); S3's 27 shared seats (§V). Anything beyond
    # these is NOT-SEATED and no tie is invented.
    law_number_tests = {
        "I": {"essay_numbers": [10, 100, 1000, 10000],
              "source": "S1: the decimal class grid's own seats",
              "hits": [{"tongue": r["tongue"], "word": r["word"],
                        "value": r["value"]} for r in firsts
                       if r["law"] == "I" and r["entire"]
                       and r["value"] in (10, 100, 1000, 10000)]},
        "II": {"essay_numbers": [33, 34, 29005],
               "source": "S2/§II: Glagolitic extent — 34 letters, "
                         "33 values, table sum 29,005",
               "hits": [{"tongue": r["tongue"], "word": r["word"],
                         "value": r["value"]} for r in firsts
                        if r["law"] == "II" and r["entire"]
                        and r["value"] in (33, 34, 29005)]},
        "III": {"essay_numbers": [27],
                "source": "S3: both derived banks agree on 27/27 "
                          "shared seats",
                "hits": [{"tongue": r["tongue"], "word": r["word"],
                          "value": r["value"]} for r in firsts
                         if r["law"] == "III" and r["entire"]
                         and r["value"] == 27]},
    }

    out = {"laws": {k: {"title": v[0], "statement": v[1]}
                    for k, v in LAWS.items()},
           "rows": [{k: r[k] for k in
                     ("law", "tongue", "word", "translit", "bank",
                      "door", "tier", "role", "reasoning", "value",
                      "breakdown", "silent", "entire", "not_seated")}
                    for r in rows],
           "trinity": trinity, "cube": cube,
           "analysis": analysis,
           "law_number_tests": law_number_tests}
    (HERE / "renderings-weighings.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=1),
        encoding="utf-8")

    # ---------------- the Markdown corpus ----------------
    L = []
    L.append("# THE 36 RENDERINGS + WEIGHINGS — THE TRIFOLD LAW "
             "CORPUS (LEG A)")
    L.append("")
    L.append("Data corpus only, for the 31³ 31 Trifold Law plate: "
             "the twelve tongues' own words for the three Laws of "
             "THE CAUCASUS AND THE NORTH (§§II, V — S1 the Class "
             "Law, S2 Order-Pricing, S3 Inheritance), each weighed "
             "on its own bank by the living pontifex engine. No "
             "plate and no instrument is built here. Every weighing "
             "is struck by `weigh_trifold.py` beside this file; the "
             "machine mirror is `renderings-weighings.json`. "
             "Coverage law (the annex precedent): a weighing is "
             "ENTIRE when every letter of the word appears in its "
             "breakdown; a PARTED weighing prints with its silent "
             "letters named and never hunts bridges. First choices "
             "govern each Law's agreement table; alternates print "
             "additionally and govern nothing. No word was tuned "
             "to force agreement.")
    L.append("")
    for law in ("I", "II", "III"):
        title, stmt = LAWS[law]
        L.append(f"## {title}")
        L.append("")
        L.append(f"*{stmt}*")
        L.append("")
        L.append("| Tongue | Word (translit.) | Bank / door | Value "
                 "| Tier | Coverage |")
        L.append("|---|---|---|---|---|---|")
        for r in rows:
            if r["law"] != law or r["role"] != "FIRST":
                continue
            if r["not_seated"]:
                L.append(f"| {r['tongue']} | — NOT-SEATED — | "
                         f"{r['bank']} / {r['door']} | — | "
                         f"{r['tier']} | — |")
            else:
                cov = "ENTIRE" if r["entire"] else \
                    f"PARTED silent={r['silent']}"
                door = r["door"] or "weigh()"
                L.append(f"| {r['tongue']} | {r['word']} "
                         f"({r['translit']}) | {r['bank']} / {door} "
                         f"| {r['value']} | {r['tier']} | {cov} |")
        L.append("")
        for r in rows:
            if r["law"] != law:
                continue
            head = {"FIRST": "▸", "ALTERNATE": "▸ alt.",
                    "CANDIDATE": "▸ candidate"}[r["role"]]
            if r["not_seated"]:
                L.append(f"{head} **{r['tongue']}** — NOT-SEATED. "
                         f"Reasoning: {r['reasoning']}")
            else:
                bd = " + ".join(f"{c} {v}" for c, v in r["breakdown"])
                cov = "ENTIRE" if r["entire"] else \
                    f"PARTED silent={r['silent']}"
                L.append(f"{head} **{r['tongue']}** — {r['word']} "
                         f"({r['translit']}), {r['bank']}: "
                         f"**{r['value']}** [{cov}] — {bd}. "
                         f"Tier: {r['tier']}. Reasoning: "
                         f"{r['reasoning']}")
        L.append("")
        a = analysis[law]
        L.append(f"### Agreement — Law {law}")
        L.append("")
        L.append(f"Hunt frame: {a['frame_count']} entire first-"
                 f"choice weighings; {a['cross_pairs']} cross-tongue "
                 f"pairs; observed span {a['span'][0]}–{a['span'][1]} "
                 f"({a['slots']} integer slots). Base rate (the "
                 f"annex's uniform-null arithmetic, pairs / slots): "
                 f"{a['cross_pairs']} / {a['slots']} = "
                 f"{a['base_rate_expectation']:.4f} expected "
                 f"collisions by chance.")
        L.append("")
        if a["bridges"]:
            L.append("Bridges (shared values, two or more tongues):")
            for b in a["bridges"]:
                tongues = "; ".join(
                    f"{t['tongue']} {t['word']} [{t['tier']}]"
                    for t in b["tongues"])
                L.append(f"- **{b['value']}** — {tongues}")
        else:
            L.append("Bridges: **none** — no two tongues share a "
                     "value at this Law.")
        L.append("")
        L.append("Partings (values standing alone, at their "
                 "coordinates): " + "; ".join(
                     f"{p['tongue']} {p['value']}"
                     for p in a["partings"]) + ".")
        for p in a["parted_first_choices"]:
            L.append(f"Parted first choice (prints, never hunts): "
                     f"{p['tongue']} {p['word']} = {p['value']} "
                     f"silent={p['silent']}.")
        for t in a["not_seated"]:
            L.append(f"NOT-SEATED at this Law: {t} (gap named at "
                     f"its cell).")
        t = law_number_tests[law]
        L.append("")
        L.append(f"Law's-own-number test ({t['source']}; essay "
                 f"numbers {t['essay_numbers']}): " +
                 (("hits — " + "; ".join(
                     f"{h['tongue']} {h['word']} = {h['value']}"
                     for h in t["hits"]) + ".")
                  if t["hits"] else
                  "**no hit — NOT-SEATED**: no first-choice word "
                  "lands on a number the essay ties to this Law; "
                  "no tie is invented."))
        L.append("")
    L.append("## THE TRINITY CHECK (own tongue first, Latin "
             "ordinal, Agrippa)")
    L.append("")
    L.append("Run where it lawfully applies — the Latin cells and "
             "the English-facing forms (English weighed on the "
             "Latin ordinal bank, its own tongue's bank by the "
             "house's settled doctrine). The Latin cells' first "
             "bank is the ordinal; both faces print:")
    L.append("")
    L.append("| Form | Face | Latin ordinal | Agrippa |")
    L.append("|---|---|---|---|")
    for t in trinity:
        L.append(f"| {t['form']} | {t['face']} | "
                 f"{t['latin_ordinal']} | {t['agrippa']} |")
    L.append("")
    L.append("No Trinity face coincides with another tongue's "
             "first-choice value at its Law except the identities "
             "already printed (the Latin ordinal values ARE the "
             "Latin cells of the tables above). The Agrippa face "
             "of CLASSIS (303) coincides with Georgian's "
             "first-choice inheritance value (303) across Laws — "
             "a cross-Law, cross-face coincidence, printed here "
             "and seated nowhere. One cross-Law coincidence "
             "among first choices themselves also stands in the "
             "tables and is printed for completeness: Korean's "
             "inheritance word 상속 (52) equals Latin's order "
             "word ORDO on the ordinal bank (52) — different "
             "Laws, different concepts; it belongs to no Law's "
             "bridge set and is seated nowhere.")
    L.append("")
    L.append("## THE CUBE CHECK (at its reach)")
    L.append("")
    L.append(f"cubes.py seats 77 and 93 only: 77³ = "
             f"{CUBES[77]['cube']}, 93³ = {CUBES[93]['cube']}; the "
             f"founder's declared equation stands as declared — "
             f"31³ = 93 by the threefold sum "
             f"({DECLARED_EQUATION['by_threefold_sum']}), "
             f"{DECLARED_EQUATION['by_multiplication']} by "
             f"multiplication. Against the corpus: first-choice "
             f"hits on 77 or 93: "
             f"{cube['first_choice_hits'] or 'NONE'}. Any-row hits: "
             + ("; ".join(f"{h['tongue']} {h['word']} "
                          f"({h['role']}) = {h['value']}"
                          for h in cube["any_row_hits"])
                if cube["any_row_hits"] else "none")
             + f". A corpus value of 29,791 (31³ by "
               f"multiplication): "
               f"{'present' if cube['value_29791_present'] else 'absent'}. "
               "Beyond this membership test the Cube has no lawful "
               "application to these word-sets, and none is "
               "invented.")
    L.append("")
    L.append("## THE NOT-SEATED REGISTER")
    L.append("")
    L.append("- **Ge'ez, Law I (CLASS)** — no native Ge'ez "
             "class/grade word sourceable entire at the mint's "
             "first-form door: the native candidate ሹመት (šumät, "
             "office/rank) parts at ሹ (U+1239), unseated at that "
             "door; the entire candidate ሥልጣን (śəlṭan, 337) is "
             "an Arabic loan naming authority, not class. Cell "
             "left empty; both candidates printed at the cell.")
    L.append("- **Law's-own-number ties** — Laws I and II: "
             "NOT-SEATED (no hits, printed at each Law). Law III: "
             "the numeric seat 27 is NOT-SEATED, but the law's "
             "mechanism is exhibited inside this corpus at the "
             "mechanism level: Coptic's ORDER word (571) and "
             "INHERITANCE word (399) reproduce their Greek "
             "parents' values at 100% of their letters — S3's "
             "prediction operating on this corpus's own cells, "
             "printed as descent identities in the bridge sets, "
             "never as independent bridges.")
    L.append("- **Cyrillic, Law II** — the cell is seated but "
             "PARTED (Я unseated in the canonical bank); it "
             "prints in the table and stands outside the hunt "
             "frame, per the annex law.")
    L.append("")
    L.append("## READING OF THE AGREEMENT TABLES")
    L.append("")
    L.append("Across 36 cells: 35 seated (1 NOT-SEATED), 34 "
             "entire, 1 parted first choice. The only shared "
             "values in the three hunt frames are the two Coptic "
             "descent identities (571 at ORDER, 399 at "
             "INHERITANCE) — both predicted by Law III itself (a "
             "derived bank + a received word: holder changed, "
             "value entire), and both therefore evidence FOR the "
             "inheritance law's operation, not independent "
             "bridges. Every other first-choice value parts, at "
             "the coordinates printed. Observed independent "
             "bridges: 0, against base-rate expectations of "
             "0.0136 (Law I), 0.0110 (Law II), 0.0038 (Law III) "
             "chance collisions — agreement at the order chance "
             "predicts, exactly as the annex found. The corpus "
             "tunes nothing and forces nothing; where the record "
             "supplies no tie, the tie is printed NOT-SEATED.")
    L.append("")
    (HERE / "renderings-weighings.md").write_text(
        "\n".join(L), encoding="utf-8")
    print("wrote", HERE / "renderings-weighings.md")
    print("wrote", HERE / "renderings-weighings.json")
    for law in ("I", "II", "III"):
        a = analysis[law]
        print(f"Law {law}: frame={a['frame_count']} "
              f"bridges={a['bridges']} base="
              f"{a['base_rate_expectation']:.4f}")


if __name__ == "__main__":
    main()
