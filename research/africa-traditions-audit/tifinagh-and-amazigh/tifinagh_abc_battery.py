#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Maybe thats the problem ABC their OWN Tongue? Perhaps
# the Notations hit differently?" — the founder, 2026-12-08 17:35 EST.
# TIFINAGH_ABC_BATTERY.PY — Africa Source 3: the native-tongue
# notation test over the seated zgh corpus (IRCAM Tifinagh dress).
# MECHANISM, identical in form to the house precedent: ARM 1 ORDER
# (IRCAM 33-letter order dealt cyclically, seat (n-1) mod 7);
# ARM 2 VALUE (Agrippa Latin bank through the standard's Latin
# transliteration seats, tier DERIVED — no attested Tifinagh value
# bank exists; the empty chair prints); ordinal-33 convergence
# witness; Latin-filter a-g form of record. Courts: distribution
# (TVD vs split-half tongue frequency, floor 0.10), key (modal
# stable >=2/3 of 10 segments, share >=20%, modal+fifth excess),
# phrase (repeated note 12-grams, shuffle control seed 777,
# survivors accounted by reading). BUILT requires the conjunction.
# DOCTRINE: arms never merged; RAW == RECONSTRUCTED (streams
# published); a survivor is not a tune until its occurrences read.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 22° 41' Sagittarius, Luna in 23° 47' Aquarius,
# dies Lunae, Moon 10 / Day 18, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================
import collections
import json
import os
import random

HERE = os.path.dirname(os.path.abspath(__file__))

# IRCAM 33 chairs in order: (glyph, transliteration, name).
# Reasoning per chair rides in TABVLA.md; here the mechanism only.
CHAIRS = [
    ("ⴰ", "a", "ya"), ("ⴱ", "b", "yab"), ("ⴳ", "g", "yag"),
    ("ⴳⵯ", "gʷ", "yagʷ"), ("ⴷ", "d", "yad"), ("ⴹ", "ḍ", "yaḍ"),
    ("ⴻ", "e", "yey"), ("ⴼ", "f", "yaf"), ("ⴽ", "k", "yak"),
    ("ⴽⵯ", "kʷ", "yakʷ"), ("ⵀ", "h", "yah"), ("ⵃ", "ḥ", "yaḥ"),
    ("ⵄ", "ɛ", "yaɛ"), ("ⵅ", "x", "yax"), ("ⵇ", "q", "yaq"),
    ("ⵉ", "i", "yi"), ("ⵊ", "j", "yaj"), ("ⵍ", "l", "yal"),
    ("ⵎ", "m", "yam"), ("ⵏ", "n", "yan"), ("ⵓ", "u", "yu"),
    ("ⵔ", "r", "yar"), ("ⵕ", "ṛ", "yaṛ"), ("ⵖ", "ɣ", "yaɣ"),
    ("ⵙ", "s", "yas"), ("ⵚ", "ṣ", "yaṣ"), ("ⵛ", "c", "yac"),
    ("ⵜ", "t", "yat"), ("ⵟ", "ṭ", "yaṭ"), ("ⵡ", "w", "yaw"),
    ("ⵢ", "y", "yay"), ("ⵣ", "z", "yaz"), ("ⵥ", "ẓ", "yaẓ"),
]
GLYPH2CHAIR = {g: i for i, (g, _, _) in enumerate(CHAIRS)}
# Extended seat reached in corpus: ⵒ (p) — outside the IRCAM 33,
# counted and printed, seated by transliteration in VALUE only.
EXTENDED = {"ⵒ": "p"}

# Agrippa Latin bank (ATTESTED bank, DERIVED application).
AGRIPPA = dict(zip("abcdefghiklmnopqrstuxyz",
                   [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 20, 30, 40,
                    50, 60, 70, 80, 90, 100, 200, 300, 400, 500]))
# Transliteration seat -> Agrippa letter (diacritic law etc.,
# reasoning frozen in CLAIMS-FROZEN.md). w unseated in Agrippa;
# j seats at i (house bank, Andersen precedent).
VALUE_LETTER = {"a": "a", "b": "b", "g": "g", "gʷ": "g", "d": "d",
                "ḍ": "d", "e": "e", "f": "f", "k": "k", "kʷ": "k",
                "h": "h", "ḥ": "h", "ɛ": "e", "x": "x", "q": "q",
                "i": "i", "j": "i", "l": "l", "m": "m", "n": "n",
                "u": "u", "r": "r", "ṛ": "r", "ɣ": "g", "s": "s",
                "ṣ": "s", "c": "c", "t": "t", "ṭ": "t", "w": None,
                "y": "y", "z": "z", "ẓ": "z", "p": "p"}


def chairs_of(text):
    """MECHANISM: text -> chair indices; labial modifier merges
    into gʷ/kʷ chairs; extended ⵒ marked -1 with its letter kept
    in a parallel list; non-Tifinagh dropped, count returned."""
    out, ext, dropped = [], [], 0
    i = 0
    while i < len(text):
        two = text[i:i + 2]
        if two in GLYPH2CHAIR:
            out.append(GLYPH2CHAIR[two]); ext.append(None); i += 2
        elif text[i] in GLYPH2CHAIR:
            out.append(GLYPH2CHAIR[text[i]]); ext.append(None); i += 1
        elif text[i] in EXTENDED:
            out.append(-1); ext.append(EXTENDED[text[i]]); i += 1
        else:
            if text[i].isalpha():
                dropped += 1
            i += 1
    return out, ext, dropped


def seat_order(chair):
    return None if chair < 0 else chair % 7


def seat_value(chair, ext_letter):
    tr = ext_letter if chair < 0 else CHAIRS[chair][1]
    letter = VALUE_LETTER[tr]
    if letter is None:
        return None  # the empty chair: w in Agrippa
    return (AGRIPPA[letter] - 1) % 7


def seat_filter(chair, ext_letter):
    tr = ext_letter if chair < 0 else CHAIRS[chair][1]
    base = VALUE_LETTER[tr]
    if base is None or base not in "abcdefg":
        return None
    return "abcdefg".index(base)


def stream(chairs, exts, fn):
    notes = []
    for c, e in zip(chairs, exts):
        s = fn(c) if fn is seat_order else fn(c, e)
        if s is not None:
            notes.append(s)
    return notes


def tvd(p, q):
    return 0.5 * sum(abs(p[i] - q[i]) for i in range(7))


def dist(notes):
    n = len(notes)
    c = collections.Counter(notes)
    return [c.get(i, 0) / n for i in range(7)]


def key_test(notes, reference):
    """House key court: modal stable, share, modal+fifth excess."""
    d = dist(notes)
    modal = max(range(7), key=lambda i: d[i])
    segs = [notes[i * len(notes) // 10:(i + 1) * len(notes) // 10]
            for i in range(10)]
    stable = sum(1 for s in segs
                 if collections.Counter(s).most_common(1)[0][0]
                 == modal)
    fifth = (modal + 4) % 7
    excess = [max(0.0, d[i] - reference[i]) for i in range(7)]
    tot = sum(excess) or 1e-9
    mf = (excess[modal] + excess[fifth]) / tot
    holds = stable >= 7 and d[modal] >= 0.20 and mf >= 0.50
    return {"modal_seat": "ABCDEFG"[modal], "modal_share":
            round(d[modal], 4), "stable_segments": f"{stable}/10",
            "modal_fifth_excess": round(mf, 4), "key_holds": holds}


def phrase_test(notes, n=12):
    """Repeated note n-grams vs letter-shuffle control (seed 777,
    ten shuffles). Survivors = distinct n-grams occurring >=3
    beyond control expectation; accounted by reading in analysis."""
    def reps(seq):
        c = collections.Counter(
            tuple(seq[i:i + n]) for i in range(len(seq) - n + 1))
        return {k: v for k, v in c.items() if v >= 3}
    real = reps(notes)
    rng = random.Random(777)
    controls = []
    for _ in range(10):
        s = notes[:]
        rng.shuffle(s)
        controls.append(len(reps(s)))
    return {"distinct_repeated_12grams": len(real),
            "control_mean": round(sum(controls) / 10, 1),
            "control_max": max(controls),
            "top": [( "".join("ABCDEFG"[x] for x in k), v)
                    for k, v in collections.Counter(real)
                    .most_common(10)]}


def main():
    data = json.load(open(os.path.join(
        HERE, "data", "zgh_corpus.json"), encoding="utf-8"))
    arts = data["articles"]
    half = len(arts) // 2
    results = {"corpus_sha256": data["corpus_sha256"],
               "articles": len(arts)}
    arms = {"arm1_order": seat_order, "arm2_value": seat_value,
            "latin_filter": seat_filter}
    # Ordinal-33 witness: seat (chair) mod 7 == ORDER by
    # construction; measured identity, not asserted.
    all_chairs, all_exts, dropped = [], [], 0
    per_article = []
    for a in arts:
        c, e, dr = chairs_of(a["text"])
        per_article.append((c, e))
        all_chairs += c; all_exts += e; dropped += dr
    results["letters"] = len(all_chairs)
    results["extended_p_count"] = sum(1 for c in all_chairs if c < 0)
    results["non_tifinagh_alpha_dropped"] = dropped
    results["chair_counts"] = {
        CHAIRS[i][1]: all_chairs.count(i) for i in range(33)}
    for name, fn in arms.items():
        notes = stream(all_chairs, all_exts, fn)
        # Split-half baseline: second half's frequency judges the
        # first; pooled TVD printed beside it.
        first = stream([c for c, _ in per_article[:half]
                        for c in c],
                       [e for _, es in per_article[:half] for e in es],
                       fn)
        second = stream([c for c, _ in per_article[half:]
                         for c in c],
                        [e for _, es in per_article[half:]
                         for e in es], fn)
        ref = dist(second)
        r = {"notes": len(notes),
             "distribution": [round(x, 4) for x in dist(notes)],
             "tvd_first_vs_second_half": round(tvd(dist(first), ref), 4),
             "tvd_pooled_vs_second_half": round(tvd(dist(notes), ref), 4),
             "key": key_test(notes, ref),
             "phrase": phrase_test(notes)}
        r["built"] = bool(r["tvd_first_vs_second_half"] > 0.10
                          and r["key"]["key_holds"]
                          and r["phrase"]["distinct_repeated_12grams"]
                          > r["phrase"]["control_max"])
        results[name] = r
        with open(os.path.join(HERE, "streams",
                               f"{name}.txt"), "w") as f:
            f.write("".join("ABCDEFG"[x] for x in notes))
        print(name, json.dumps(r, ensure_ascii=False))
    # Ordinal identity measured.
    ord_notes = [c % 7 for c in all_chairs if c >= 0]
    results["ordinal33_identical_to_order"] = (
        ord_notes == stream(all_chairs, all_exts, seat_order))
    print("ordinal identical:", results["ordinal33_identical_to_order"])
    print("letters:", results["letters"], "dropped:", dropped,
          "extended p:", results["extended_p_count"])
    with open(os.path.join(HERE, "abc_results.json"), "w",
              encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
