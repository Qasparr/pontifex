#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "Method of Science, Aim of Religion." — the house
# classification line, seated on every Doctrine instrument.
#
# UNIVERSAL_DENUNCIATION.PY — STRIKE 1 OF 4, UNIVERSAL DENUNCIATION
# PROGRAM (founder's order 2026-12-14 11:20 EST: "Everything queued
# fire it or refire it."). Seats each of the 12 core tongues'
# denunciation transform under that tongue's own syllable law — the
# native ludling where attested, a constructed onset-shift marked
# CONSTRUCTED where none is attested — and runs ONE Denunciation
# Calibration instrument over all twelve, then the 66 branches
# (C(12,2)) as comparison seats with hybrid seam rules.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# 2026-12-14 e.v. — no Thelemic date face is struck here: the house
# date mechanism was not importable in the run shell, so no face is
# invented (the Pig Latin strike's precedent, same day).
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================
"""MECHANISM: twelve transforms, one calibration. Every transform is
a pure word->word function seated with its tier and reasoning in
TONGUES below; the calibration (calibrate) is identical code for
every tongue — decodability (unique-output rate), collision and
masquerade ambiguity seats named with examples, initial-letter
change, length inflation, structure loss (1 - LCS/maxlen), and
inverse-rule recovery where an inverse rule is seated. Branches are
comparison seats (Familia law: branch is comparison, not merger):
each of the 66 pairs gets a seam rule by transform family, a hybrid
code-switch calibration on interleaved top-1000 types, and a
composition calibration only where the scripts are compatible
(the Latin-script quintet); elsewhere composition prints NOT-SEATED
with proof and lift.
DOCTRINE: Denunciation Calibration is a calibration standard, never
an audit evidence arm (THE-DENUNCIATION-SYSTEM-REFERENCE.md, naming
entry 2026-12-14). A value without its reasoning is not shippable;
every seat below carries its reasoning inline. Partings printed in
advance and honored: CJK seats on the phonetic face (Japanese kana
morae, Mandarin pinyin syllables), never the graph; sign faces part
entirely (NOT-SEATED, proof in the dossier); unpointed Hebrew and
undiacritized Arabic calibrate on the written face with the vowel
seat named empty."""

import csv
import itertools
import json
import re
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
CORPORA = HERE / "corpora"
TOP_N = 10000          # MECHANISM: types per tongue after filtering.
HYBRID_N = 1000        # MECHANISM: types per tongue in hybrid seams.

# ---------------------------------------------------------------------
# MECHANISM: vowel inventories per tongue, seated orthographically.
# DOCTRINE: each tongue is weighed in its own syllable law; the
# vowel set is that law's nucleus seat, named here, never borrowed.
# ---------------------------------------------------------------------
VOWELS = {
    "en": "aeiou",
    "fr": "aeiouyàâäéèêëîïôöùûüÿæœ",
    "es": "aeiouáéíóúü",
    "de": "aeiouäöü",
    "la": "aeiouy",
    "ru": "аеёиоуыэюя",
    "el": "αεηιουωάέήίόύώϊϋΐΰ",
    "he": "אהוי",        # vowel letters; unpointed face (see dossier)
    "ar": "اويى",        # long-vowel letters; undiacritized face
}

# ---------------------------------------------------------------------
# THE TWELVE TRANSFORMS. Each carries tier + reasoning inline.
# Tier law: ATTESTED = native ludling of record; DERIVED = this
# desk's deterministic orthographic seating of an attested ludling;
# CONSTRUCTED = no native ludling attested, desk-built onset-shift.
# ---------------------------------------------------------------------

def t_english(w):
    # MECHANISM: Pig Latin, seated rules R1-R5 of pig_latin_test.py
    # (maximal onset + -ay; vowel-initial + -way; qu onset; y law).
    # DOCTRINE: ATTESTED ludling; the calibration standard itself.
    if w[0] in VOWELS["en"]:
        return w + "way"
    i = 0
    while i < len(w):
        if w[i] in VOWELS["en"] or (w[i] == "y" and i > 0):
            break
        if w[i] == "q" and i + 1 < len(w) and w[i + 1] == "u":
            i += 2
            continue
        i += 1
    if i >= len(w):
        return w + "ay"
    return w[i:] + w[:i] + "ay"


def _syllables_fr(w):
    # MECHANISM: French open-syllable preference — between two vowel
    # nuclei, the last consonant opens the next syllable; earlier
    # consonants close the prior one. Orthographic approximation of
    # spoken verlan; silent final -e rides its syllable.
    nuclei = [m.span() for m in re.finditer(
        r"[aeiouyàâäéèêëîïôöùûüÿæœ]+", w)]
    if not nuclei:
        return [w]
    bounds = [0]
    for (s1, e1), (s2, e2) in zip(nuclei, nuclei[1:]):
        cons = s2 - e1
        bounds.append(e1 + max(0, cons - 1))
    bounds.append(len(w))
    return [w[a:b] for a, b in zip(bounds, bounds[1:]) if a < b]


def t_french(w):
    # MECHANISM: verlan — invert syllable order; monosyllable moves
    # its onset to the end (femme -> emmef seat; spoken meuf carries
    # truncation + vowel change, NOT seated here because truncation
    # destroys decodability by design — parting printed).
    # DOCTRINE: ATTESTED ludling (l'envers -> verlan), DERIVED
    # orthographic seating without truncation.
    syl = _syllables_fr(w)
    if len(syl) == 1:
        m = re.match(r"^([^aeiouyàâäéèêëîïôöùûüÿæœ]+)(.*)$", w)
        return (m.group(2) + m.group(1)) if m else w
    return "".join(reversed(syl))


def _insert_after_vowel(w, vowels, make_insert, diphthongs=()):
    # MECHANISM: the Double-Talk family engine — after each vowel
    # (or seated diphthong) insert the tongue's code syllable.
    # DOCTRINE: one engine, many tongues; the insert is each
    # tongue's own attested consonant, never a borrowed one.
    out, i = [], 0
    while i < len(w):
        two = w[i:i + 2]
        if two in diphthongs:
            out.append(two + make_insert(two))
            i += 2
        elif w[i] in vowels:
            out.append(w[i] + make_insert(w[i]))
            i += 1
        else:
            out.append(w[i])
            i += 1
    return "".join(out)


def t_spanish(w):
    # Jeringonza (jerigonza): vowel reduplicated with inserted p.
    # No->Nopo, sabe->sapabepe, nada->napadapa (attested examples).
    return _insert_after_vowel(w, VOWELS["es"], lambda v: "p" + v)


def t_german(w):
    # Löffelsprache: vowel/diphthong reduplicated with leading
    # "lew" (seated variant of lef/lew/lev): Hallo->Halewallolewo.
    return _insert_after_vowel(w, VOWELS["de"], lambda v: "lew" + v,
                               diphthongs=("ie", "ei", "au", "eu", "äu"))


def t_russian(w):
    # Kirpichny yazyk (brick language): after each vowel add к and
    # repeat the vowel: дурак -> дукуракак. (Solyony variant seats
    # с; к is seated primary, parting printed.)
    return _insert_after_vowel(w, VOWELS["ru"], lambda v: "к" + v)


def t_greek(w):
    # Korakistika: insert κ + the syllable's vowel after each
    # syllable (Kalimera -> Kaka liki meke raka). Orthographic
    # seating inserts after each vowel; a coda consonant then
    # follows the insert — parting printed in the dossier.
    return _insert_after_vowel(w, VOWELS["el"], lambda v: "κ" + v)


def t_hebrew(w):
    # Bet-language: vowels duplicated with ב between (A-Ba-Ni-Bi).
    # Unpointed orthography seats the rule on vowel letters only;
    # the spoken vowels the script omits are the named empty seat.
    return _insert_after_vowel(w, VOWELS["he"], lambda v: "ב" + v)


def t_arabic(w):
    # Misf / -rb- language (attested in several dialects, Mecca
    # vogue 1930s-60s): insert رب at the stressed syllable seat.
    # DERIVED seating: after the first long-vowel letter, else
    # after the first letter; stress is not written, so the seat
    # is approximated and the approximation is printed.
    for i, ch in enumerate(w):
        if ch in VOWELS["ar"] and i > 0:
            return w[:i + 1] + "رب" + w[i + 1:]
    return w[:1] + "رب" + w[1:]


def t_latin(w):
    # MECHANISM: CONSTRUCTED onset-shift under Latin syllable law:
    # maximal onset (qu whole) moves to the end + -us; vowel-initial
    # takes -vus. DOCTRINE: no native Latin ludling is attested in
    # the ludling record (Macaronic Latin is Romance vocabulary in
    # Latin dress, not a Latin word-game); the suffix wears Latin
    # inflectional dress, never English -ay. Founder's pen may
    # re-seat; the tier CONSTRUCTED stands until then.
    if w[0] in VOWELS["la"]:
        return w + "vus"
    i = 0
    while i < len(w) and w[i] not in VOWELS["la"]:
        if w[i] == "q" and i + 1 < len(w) and w[i + 1] == "u":
            i += 2
            continue
        i += 1
    if i >= len(w):
        return w + "us"
    return w[i:] + w[:i] + "us"


# Japanese babigo seats on the kana mora face (parting honored:
# phonetic face, not the graph). Mora -> b+vowel kana of its row.
_KANA_ROWS = {
    "a": "あかさたなはまやらわがざだばぱぁゃゎアカサタナハマヤラワガザダバパァャヮ",
    "i": "いきしちにひみりゐぎじぢびぴぃイキシチニヒミリヰギジヂビピィ",
    "u": "うくすつぬふむゆるぐずづぶぷぅゅウクスツヌフムユルグズヅブプゥュヴ",
    "e": "えけせてねへめれゑげぜでべぺぇエケセテネヘメレヱゲゼデベペェ",
    "o": "おこそとのほもよろをごぞどぼぽぉょオコソトノホモヨロヲゴゾドボポォョ",
}
_KANA_VOWEL = {ch: v for v, row in _KANA_ROWS.items() for ch in row}
_B_KANA = {"a": "ば", "i": "び", "u": "ぶ", "e": "べ", "o": "ぼ"}


def t_japanese(w):
    # Babigo: b+vowel mora after each mora (watashi -> waba taba
    # shibi). Small ゃゅょ ride the prior mora (one mora seat);
    # っ and ん take no insert (no vowel nucleus — named seat).
    out, i = [], 0
    while i < len(w):
        mora = w[i]
        if i + 1 < len(w) and w[i + 1] in "ゃゅょャュョ":
            mora = w[i:i + 2]
            i += 1
        out.append(mora)
        v = _KANA_VOWEL.get(mora[-1]) or _KANA_VOWEL.get(mora[0])
        if v and mora not in "っッんンー":
            out.append(_B_KANA[v])
        i += 1
    return "".join(out)


# Korean dokkaebi-mal seats on the hangul syllable block, which is
# itself the phonetic face: syllable -> (onset+vowel) + (ㅅ+vowel+coda).
# 야->야사, 너->너서, 잘->자살, 너무->너서무수 (attested examples).
def _hangul_parts(ch):
    n = ord(ch) - 0xAC00
    return n // 588, (n % 588) // 28, n % 28


def _hangul_join(onset, vowel, coda):
    return chr(0xAC00 + onset * 588 + vowel * 28 + coda)


_SIOT = 9  # ㅅ onset index in hangul syllable composition


def t_korean(w):
    out = []
    for ch in w:
        if not ("가" <= ch <= "힣"):
            out.append(ch)
            continue
        onset, vowel, coda = _hangul_parts(ch)
        out.append(_hangul_join(onset, vowel, 0))
        out.append(_hangul_join(_SIOT, vowel, coda))
    return "".join(out)


# Mandarin huizongyu/qiekou seats on the pinyin face (parting
# honored): each syllable splits fanqie-wise into onset-syllable +
# final-syllable. DERIVED seating: onset + "ai", then "l" + final
# (ni -> nai li, attested variant; hao -> hai lao seat beside the
# attested hai gao — the carrier consonant varies by dialect and
# the variance is printed). Tones are not carried: tone loss is a
# named destruction seat, measured in the dossier.
_PINYIN = {}
_PINYIN_POLY = Counter()


def load_pinyin():
    # MECHANISM: pinyin-data (mozillazg) char->readings; first
    # reading seated, polyphony counted, never hidden.
    for line in (CORPORA / "pinyin.txt").read_text(
            encoding="utf-8").splitlines():
        m = re.match(r"U\+([0-9A-F]+):\s*([^#]+)#", line)
        if not m:
            continue
        readings = [r.strip() for r in m.group(2).split(",")]
        ch = chr(int(m.group(1), 16))
        _PINYIN[ch] = readings[0]
        if len(readings) > 1:
            _PINYIN_POLY[ch] = len(readings)


def _strip_tones(s):
    return "".join(c for c in unicodedata.normalize("NFD", s)
                   if unicodedata.category(c) != "Mn").replace("ü", "v")


_ONSETS_ZH = ("zh", "ch", "sh", "b", "p", "m", "f", "d", "t", "n",
              "l", "g", "k", "h", "j", "q", "x", "r", "z", "c", "s",
              "y", "w")


def pinyin_of(word):
    syls = []
    for ch in word:
        if ch not in _PINYIN:
            return None
        syls.append(_strip_tones(_PINYIN[ch]))
    return syls


def t_mandarin_syllables(syls):
    out = []
    for syl in syls:
        onset = next((o for o in _ONSETS_ZH if syl.startswith(o)), "")
        final = syl[len(onset):]
        out.append((onset or "y") + "ai")
        out.append("l" + final)
    return "".join(out)


# ---------------------------------------------------------------------
# INVERSE RULES (seated where the ludling carries one).
# MECHANISM: insertion ludlings invert by stripping the insert;
# verlan inverts by re-inversion; onset-shifts and fanqie have no
# unique rule-inverse (the boundary is undetermined) — their
# decodability is the unique-output rate, exactly as Black's seat.
# ---------------------------------------------------------------------
def inv_spanish(w):
    return re.sub(r"p([aeiouáéíóúü])", r"\1", w) if False else \
        re.sub(r"([aeiouáéíóúü])p\1", r"\1", w)


def inv_german(w):
    return re.sub(r"(ie|ei|au|eu|äu|[aeiouäöü])lew\1", r"\1", w)


def inv_russian(w):
    return re.sub(r"([аеёиоуыэюя])к\1", r"\1", w)


def inv_greek(w):
    return re.sub(r"([αεηιουωάέήίόύώϊϋΐΰ])κ\1", r"\1", w)


def inv_hebrew(w):
    return re.sub(r"([אהוי])ב\1", r"\1", w)


def inv_arabic(w):
    return w.replace("رب", "", 1)


def inv_japanese(w):
    return re.sub(r"[ばびぶべぼ]", "", w)


def inv_korean(w):
    # MECHANISM: read syllable pairs; original = first syllable's
    # onset+vowel with the second syllable's coda restored.
    out = []
    syls = [c for c in w if "가" <= c <= "힣"]
    for a, b in zip(syls[::2], syls[1::2]):
        oa, va, _ = _hangul_parts(a)
        _, _, cb = _hangul_parts(b)
        out.append(_hangul_join(oa, va, cb))
    return "".join(out)


# ---------------------------------------------------------------------
# TONGUE REGISTER — the 12 core of the Lex Stellarrvm Familia new
# roster (familia-coverage-deep-dive, Court VII: Greek, Hebrew,
# Arabic, Latin, Japanese, Korean carried over; English, Spanish,
# French, German, Russian, Mandarin new seats). Reasoning inline.
# ---------------------------------------------------------------------
TONGUES = {
    "en": dict(name="English", ludling="Pig Latin", tier="ATTESTED",
               family="onset-shift", script="Latin",
               transform=t_english, inverse=None,
               reasoning="The calibration standard itself; seated "
               "rules R1-R5 of the Pig Latin strike, unchanged."),
    "fr": dict(name="French", ludling="Verlan", tier="ATTESTED "
               "(DERIVED seating)", family="syllable-inversion",
               script="Latin", transform=t_french,
               inverse=t_french,
               reasoning="Native ludling of record (l'envers -> "
               "verlan); truncation not seated — it destroys "
               "decodability by design, parting printed."),
    "es": dict(name="Spanish", ludling="Jeringonza", tier="ATTESTED",
               family="vowel-insertion (p)", script="Latin",
               transform=t_spanish, inverse=inv_spanish,
               reasoning="Native ludling; p-insert after each vowel, "
               "attested examples seat the rule."),
    "de": dict(name="German", ludling="Löffelsprache",
               tier="ATTESTED", family="vowel-insertion (lew)",
               script="Latin", transform=t_german, inverse=inv_german,
               reasoning="Native spoon-language; lew variant seated "
               "of lef/lew/lev, diphthongs seated as units."),
    "ru": dict(name="Russian", ludling="Kirpichny yazyk",
               tier="ATTESTED", family="vowel-insertion (к)",
               script="Cyrillic", transform=t_russian,
               inverse=inv_russian,
               reasoning="Native brick-language; к seated primary, "
               "solyony с variant printed beside it."),
    "el": dict(name="Greek", ludling="Korakistika", tier="ATTESTED",
               family="syllable-insertion (κ)", script="Greek",
               transform=t_greek, inverse=inv_greek,
               reasoning="Native crow-language; κ+vowel after each "
               "syllable, orthographic seat after each vowel."),
    "he": dict(name="Hebrew", ludling="Bet-language",
               tier="ATTESTED", family="vowel-insertion (ב)",
               script="Hebrew", transform=t_hebrew,
               inverse=inv_hebrew,
               reasoning="Native bet-language (A-Ba-Ni-Bi); unpointed "
               "script omits most vowels — the empty vowel seat is "
               "named, the written face calibrated."),
    "ar": dict(name="Arabic", ludling="Misf (-rb- language)",
               tier="ATTESTED (DERIVED seating)",
               family="syllable-insertion (رب)", script="Arabic",
               transform=t_arabic, inverse=inv_arabic,
               reasoning="Attested -rb- game of several dialects; "
               "stress seat approximated at first long vowel "
               "because stress is unwritten — printed, not hidden."),
    "ja": dict(name="Japanese", ludling="Babigo", tier="ATTESTED",
               family="mora-insertion (b)", script="Kana (phonetic "
               "face)", transform=t_japanese, inverse=inv_japanese,
               reasoning="Native babigo on the kana mora face; "
               "kanji graph parted per the CJK parting."),
    "ko": dict(name="Korean", ludling="Dokkaebi-mal / Gwisin-mal",
               tier="ATTESTED", family="syllable-insertion (ㅅ)",
               script="Hangul (phonetic face)", transform=t_korean,
               inverse=inv_korean,
               reasoning="Native ogre/ghost language; hangul block "
               "is the phonetic face, coda rides the insert."),
    "zh": dict(name="Mandarin", ludling="Huizongyu / Qiekou "
               "(fanqie split)", tier="ATTESTED (DERIVED seating)",
               family="fanqie-split", script="Pinyin (phonetic "
               "face)", transform=None, inverse=None,
               reasoning="Attested fanqie-derived split on the "
               "pinyin face; hanzi graph parted, tones not carried "
               "— tone loss named as destruction seat."),
    "la": dict(name="Latin", ludling="Onset-shift (desk-built)",
               tier="CONSTRUCTED", family="onset-shift",
               script="Latin", transform=t_latin, inverse=None,
               reasoning="No native Latin ludling attested in the "
               "record; constructed onset-shift in Latin dress "
               "(-us/-vus), marked CONSTRUCTED, founder's pen."),
}

# Corpus filters: script-true alphabetic types, length >= 2.
FILTERS = {
    "en": r"[a-z]+", "fr": r"[a-zàâäéèêëîïôöùûüÿæœç]+",
    "es": r"[a-záéíóúüñ]+", "de": r"[a-zäöüß]+", "la": r"[a-z]+",
    "ru": r"[а-яё]+", "el": r"[α-ωάέήίόύώϊϋΐΰ]+",
    "he": r"[א-ת]+", "ar": r"[ء-ي]+",
    "ja": r"[ぁ-んァ-ヶー]+", "ko": r"[가-힣]+",
    "zh": r"[一-鿿]+",
}


def load_corpus(code):
    # MECHANISM: frequency-ordered types from corpora/<code>.txt
    # (snapshot of record; provenance in corpora/SOURCE.md),
    # filtered script-true, deduplicated, capped at TOP_N.
    words, seen = [], set()
    pat = re.compile(r"^" + FILTERS[code] + r"$")
    for line in (CORPORA / f"{code}.txt").read_text(
            encoding="utf-8").splitlines():
        w = line.split()[0].lower() if line.split() else ""
        if len(w) >= 2 and pat.match(w) and w not in seen:
            seen.add(w)
            words.append(w)
        if len(words) >= TOP_N:
            break
    return words


def _lcs(a, b):
    # MECHANISM: longest common subsequence, the structure that
    # survives in order; structure loss = 1 - LCS/max(len).
    dp = [0] * (len(b) + 1)
    for ca in a:
        prev = 0
        for j, cb in enumerate(b, 1):
            cur = dp[j]
            dp[j] = prev + 1 if ca == cb else max(dp[j], dp[j - 1])
            prev = cur
    return dp[-1]


def calibrate(code, words):
    """MECHANISM: the one calibration instrument, identical for all
    twelve tongues. DOCTRINE: comparable across tongues because the
    instrument is one; corpus partings print beside the numbers."""
    t = TONGUES[code]
    pairs = []          # (original-face, transformed)
    for w in words:
        if code == "zh":
            syls = pinyin_of(w)
            if syls is None:
                continue
            pairs.append(("".join(syls), t_mandarin_syllables(syls), w))
        else:
            pairs.append((w, t["transform"](w), w))
    n = len(pairs)
    out_counts = Counter(o for _, o, _d in pairs)
    vocab = {w for w, _, _d in pairs}
    collision = [(d, o) for w, o, d in pairs if out_counts[o] > 1]
    masquerade = [(d, o) for w, o, d in pairs if o in vocab and o != w]
    ambiguous = {w for w, _ in collision} | {w for w, _ in masquerade}
    groups = defaultdict(list)
    for w, o in collision:
        groups[o].append(w)
    inv = t["inverse"]
    recovery = None
    if inv is not None:
        recovery = sum(1 for w, o, _d in pairs if inv(o) == w) / n
    return {
        "code": code, "tongue": t["name"], "ludling": t["ludling"],
        "tier": t["tier"], "family": t["family"],
        "script": t["script"], "reasoning": t["reasoning"],
        "n_types": n,
        "unique_decodable_rate": 1 - len(ambiguous) / n,
        "collision_rows": len(collision),
        "collision_groups": len(groups),
        "masquerade_rows": len(masquerade),
        "initial_change_rate": sum(
            1 for w, o, _d in pairs if o[0] != w[0]) / n,
        "length_inflation": sum(len(o) / len(w) for w, o, _d in pairs) / n,
        "structure_loss": sum(
            1 - _lcs(w, o) / max(len(w), len(o)) for w, o, _d in pairs) / n,
        "inverse_recovery_rate": recovery,
        "ambiguity_seats": [
            {"output": o, "inputs": sorted(ws)[:4]}
            for o, ws in sorted(groups.items(),
                                key=lambda kv: -len(kv[1]))[:3]],
        "masquerade_examples": [
            {"input": w, "output": o} for w, o in masquerade[:3]],
        "examples": [{"input": d, "output": o}
                     for w, o, d in pairs[:6]],
        "_pairs": pairs,
    }


def seam_rule(a, b):
    # MECHANISM: seam rule by family pair — where two tongues'
    # transforms meet in a hybrid, the word's own tongue governs
    # its transform; the seam is marked by script where scripts
    # differ, and by the insert/onset signature where they share
    # the Latin script. DOCTRINE: branch is comparison, not merger.
    ta, tb = TONGUES[a], TONGUES[b]
    if ta["script"] != tb["script"]:
        return (f"script-marked seam ({ta['script']} | "
                f"{tb['script']}): each word denunciates under its "
                f"own tongue; the script change is the seam mark")
    return (f"shared-script seam ({ta['script']}): signature-marked "
            f"— {ta['name']} {ta['family']} vs {tb['name']} "
            f"{tb['family']}; a form carrying neither signature "
            f"prints UNSEATED at the seam, never guessed")


def main():
    load_pinyin()
    results, corpora = {}, {}
    for code in TONGUES:
        corpora[code] = load_corpus(code)
        results[code] = calibrate(code, corpora[code])
        r = results[code]
        print(f"{code} {r['tongue']:9s} n={r['n_types']:6d} "
              f"unique={r['unique_decodable_rate']:.4f} "
              f"initΔ={r['initial_change_rate']:.3f} "
              f"infl={r['length_inflation']:.2f} "
              f"structloss={r['structure_loss']:.3f} "
              f"inv={r['inverse_recovery_rate']}")

    # ---- 66 branches: comparison seats + hybrid seams ----
    branches = []
    for a, b in itertools.combinations(sorted(TONGUES), 2):
        pa = results[a]["_pairs"][:HYBRID_N]
        pb = results[b]["_pairs"][:HYBRID_N]
        out_a = {o for _, o, _d in results[a]["_pairs"]}
        out_b = {o for _, o, _d in results[b]["_pairs"]}
        # MECHANISM: seam ambiguity = share of hybrid outputs that
        # also stand as outputs of the OTHER tongue's transform —
        # a form at the seam that could be read either way.
        seam_amb = (sum(1 for _, o, _d in pa if o in out_b)
                    + sum(1 for _, o, _d in pb if o in out_a)) \
            / (len(pa) + len(pb))
        latin_pair = (TONGUES[a]["script"] == "Latin"
                      and TONGUES[b]["script"] == "Latin")
        composition = None
        if latin_pair:
            # MECHANISM: composition A∘B on A's top-1000 types —
            # measurable only where B's transform can read A's
            # output script. DOCTRINE: where it cannot, composition
            # prints NOT-SEATED with proof, never transliterated
            # into existence.
            words = [w for w, _, _d in pa]
            comp = [TONGUES[b]["transform"](TONGUES[a]["transform"](w))
                    for w in words]
            cnt = Counter(comp)
            composition = {
                "order": f"{a} then {b}",
                "unique_decodable_rate":
                    sum(1 for c in comp if cnt[c] == 1) / len(comp),
            }
        branches.append({
            "branch": f"{a}-{b}",
            "tongues": [TONGUES[a]["name"], TONGUES[b]["name"]],
            "seam_rule": seam_rule(a, b),
            "hybrid_seam_ambiguity": seam_amb,
            "comparison_decodability_product":
                results[a]["unique_decodable_rate"]
                * results[b]["unique_decodable_rate"],
            "composition": composition,
            "composition_standing": "SEATED" if latin_pair else
                "NOT-SEATED — script parting: neither transform "
                "reads the other's output script; lift: a seated "
                "transliteration face for the pair, founder's pen",
        })
    seated_comp = sum(1 for x in branches if x["composition"])
    print(f"branches={len(branches)} composition seated="
          f"{seated_comp} not-seated={len(branches)-seated_comp}")

    for r in results.values():
        r.pop("_pairs")
    payload = {
        "strike": "STRIKE 1 OF 4 — UNIVERSAL DENUNCIATION PROGRAM",
        "date": "2026-12-14",
        "core_tongues": results,
        "branches": branches,
        "branch_counts": {"total": len(branches),
                          "comparison_seated": len(branches),
                          "composition_seated": seated_comp,
                          "composition_not_seated":
                              len(branches) - seated_comp},
        "triads": {"total": 220,
                   "standing": "seat rule extends by composition of "
                   "pair seams; calibration NOT-SEATED this strike "
                   "— proof: no triad corpus seated in-house; "
                   "lift: founder orders the triad calibration"},
        "sign_faces": {"standing": "NOT-SEATED — sign faces part "
                       "entirely; proof: familia coverage census "
                       "SignWriting 0.0% in every built face, no "
                       "sign corpus in-house; lift: a seated sign "
                       "corpus + HamNoSys/SignWriting face"},
    }
    (HERE / "calibration.json").write_text(
        json.dumps(payload, ensure_ascii=False, indent=1),
        encoding="utf-8")
    with open(HERE / "branches.csv", "w", newline="",
              encoding="utf-8") as f:
        wtr = csv.writer(f)
        wtr.writerow(["branch", "tongue_a", "tongue_b",
                      "hybrid_seam_ambiguity",
                      "comparison_decodability_product",
                      "composition_standing", "seam_rule"])
        for x in branches:
            wtr.writerow([x["branch"], *x["tongues"],
                          f"{x['hybrid_seam_ambiguity']:.4f}",
                          f"{x['comparison_decodability_product']:.4f}",
                          x["composition_standing"], x["seam_rule"]])
    print("wrote calibration.json, branches.csv")


if __name__ == "__main__":
    main()
