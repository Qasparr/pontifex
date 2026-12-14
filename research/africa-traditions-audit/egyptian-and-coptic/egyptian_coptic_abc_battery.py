#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Method of Science, Aim of Religion."
# EGYPTIAN_COPTIC_ABC_BATTERY.PY — Africa Source 1 native-tongue ABC,
# both arms ORDER + VALUE, per THE-NATIVE-TONGUE-NOTATION-TEST.
# MECHANISM: Coptic Thomas (witness of record, Nag Hammadi seat)
# ORDER 31 / VALUE Milesian vs UD Scriptorium baseline; Egyptian
# TLA Earlier Egyptian hieroglyph stream ORDER by Gardiner shelf
# (DERIVED) + uniliteral witness (CONSTRUCTED); VALUE NOT-SEATED
# (no letter-value bank — proof in ABC-ANALYSIS). Courts: TVD vs
# tongue frequency (floor 0.10), key (modal >=20%, stable >=2/3
# segments, modal+fifth >=50% positive excess), phrase (repeated
# 12-note phrases vs 10 shuffles seed 777). BUILT = all three.
# DOCTRINE: every letter/sign sounds; arms never merged; a filter
# is a claim; counts printed, nothing dropped silently.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.) — Scientific Illuminism
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================
import collections, hashlib, json, math, os, random, re, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
TLA = "/tmp/egypt/train.jsonl"  # fetched CC BY-SA 4.0, hashed, not republished
THOMAS = os.path.expanduser(
    "~/workspace/pontifex/research/arabic-scriptures-audit/"
    "nag-hammadi/corpus/thomas_coptic_raw.txt")
BASELINE = os.path.expanduser(
    "~/workspace/pontifex/research/arabic-scriptures-audit/"
    "native-tongue-abc/coptic_baseline_counts.json")
SEATS = "ABCDEFG"

# Coptic ORDER (31) and VALUE (Milesian; Demotic-derived unseated).
COPTIC_ORDER = list("ⲁⲃⲅⲇⲉⲍⲏⲑⲓⲕⲗⲙⲛⲝⲟⲡⲣⲥⲧⲩⲫⲭⲯⲱϣϥϩϧϫϭϯ")
COPTIC_VALUE = dict(zip("ⲁⲃⲅⲇⲉⲍⲏⲑⲓⲕⲗⲙⲛⲝⲟⲡⲣⲥⲧⲩⲫⲭⲯⲱ",
                        [1,2,3,4,5,7,8,9,10,20,30,40,50,60,70,80,100,
                         200,300,400,500,600,700,800]))
# Uniliteral witness: conventional Egyptologists' order (CONSTRUCTED arm).
UNILITERALS = [  # (transliteration, Gardiner, unicode sign)
    ("ꜣ","G1","𓄿"),("j","M17","𓇋"),("y","M17A","𓇌"),("ꜥ","D36","𓂝"),
    ("w","G43","𓅱"),("b","D58","𓃀"),("p","Q3","𓊪"),("f","I9","𓆑"),
    ("m","G17","𓅓"),("n","N35","𓈖"),("r","D21","𓂋"),("h","O4","𓉔"),
    ("ḥ","V28","𓎛"),("ḫ","Aa1","𓐍"),("ẖ","F32","𓄡"),("s","S29","𓋴"),
    ("š","N37","𓈙"),("q","N29","𓈎"),("k","V31","𓎡"),("g","W11","𓎼"),
    ("t","X1","𓏏"),("ṯ","V13","𓍿"),("d","D46","𓂧"),("ḏ","I10","𓆓"),
]
UNI_INDEX = {sign: i for i, (_, _, sign) in enumerate(UNILITERALS)}


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def tvd(counts, ref):
    """Total variation distance between seat distributions."""
    n, m = sum(counts.values()), sum(ref.values())
    return 0.5 * sum(abs(counts.get(s, 0) / n - ref.get(s, 0) / m)
                     for s in SEATS)


def key_test(notes, ref):
    """Modal seat >=20%, stable in >=2/3 of 6 segments, modal+fifth
    carry >=50% of positive excess over reference."""
    counts = collections.Counter(notes)
    n = len(notes)
    modal, mc = counts.most_common(1)[0]
    fifth = SEATS[(SEATS.index(modal) + 4) % 7]
    mref = sum(ref.values())
    excess = {s: counts.get(s, 0) / n - ref.get(s, 0) / mref for s in SEATS}
    pos = sum(v for v in excess.values() if v > 0)
    carry = (max(excess[modal], 0) + max(excess[fifth], 0)) / pos if pos else 0
    segs = [notes[i * n // 6:(i + 1) * n // 6] for i in range(6)]
    stable = sum(1 for s in segs
                 if collections.Counter(s).most_common(1)[0][0] == modal)
    return {"modal": modal, "modal_share": round(mc / n, 4),
            "fifth": fifth, "excess_carry": round(carry, 4),
            "stable_segments": f"{stable}/6",
            "holds": bool(mc / n >= 0.20 and stable >= 4 and carry >= 0.50)}


def phrase_test(notes, k=12):
    """Distinct repeated k-note phrases, vs 10 shuffles (seed 777)."""
    def repeats(seq):
        c = collections.Counter(tuple(seq[i:i + k])
                                for i in range(len(seq) - k + 1))
        return sum(1 for v in c.values() if v >= 2), max(c.values())
    obs, mx = repeats(notes)
    rng = random.Random(777)
    shuf = []
    for _ in range(10):
        s = list(notes); rng.shuffle(s); shuf.append(repeats(s)[0])
    return {"k": k, "repeated_phrases": obs, "max_multiplicity": mx,
            "shuffle_mean": round(sum(shuf) / len(shuf), 2),
            "shuffle_max": max(shuf),
            "above_baseline": bool(obs > max(shuf))}


def verdict(dist_ok, key, phrase):
    built = bool(dist_ok and key["holds"] and phrase["above_baseline"])
    return "BUILT" if built else "UNBUILT"


def coptic_stream(text):
    text = unicodedata.normalize("NFC", text.lower())
    text = "".join(c for c in text if unicodedata.category(c) != "Mn")
    return [c for c in text if c in COPTIC_ORDER]


def main():
    out = {"hashes": {"tla_train_jsonl": sha256(TLA),
                      "thomas_coptic_raw": sha256(THOMAS),
                      "coptic_baseline": sha256(BASELINE)}}
    # ---- Coptic arm ----
    letters = coptic_stream(open(THOMAS, encoding="utf-8").read())
    base = json.load(open(BASELINE, encoding="utf-8"))["counts"]
    out["coptic_letters"] = len(letters)
    out["coptic_letter_counts"] = dict(collections.Counter(letters))
    for arm in ("order", "value"):
        if arm == "order":
            seat = {c: SEATS[i % 7] for i, c in enumerate(COPTIC_ORDER)}
            notes = [seat[c] for c in letters]
            ref = collections.Counter()
            for c, v in base.items():
                if c in seat: ref[seat[c]] += v
            dropped = 0
        else:
            seat = {c: SEATS[(v - 1) % 7] for c, v in COPTIC_VALUE.items()}
            notes = [seat[c] for c in letters if c in seat]
            dropped = len(letters) - len(notes)
            ref = collections.Counter()
            for c, v in base.items():
                if c in seat: ref[seat[c]] += v
        counts = collections.Counter(notes)
        d = tvd(counts, ref)
        out[f"coptic_{arm}"] = {
            "notes": len(notes), "dropped_unseated": dropped,
            "seat_counts": dict(sorted(counts.items())),
            "tvd_vs_ud_baseline": round(d, 4),
            "distribution": "NOT-FREQUENCY" if d >= 0.10 else "COPTIC FREQUENCY",
            "key": key_test(notes, ref), "phrase": phrase_test(notes)}
        out[f"coptic_{arm}"]["verdict"] = verdict(
            d >= 0.10, out[f"coptic_{arm}"]["key"],
            out[f"coptic_{arm}"]["phrase"])
        with open(os.path.join(HERE, f"stream_coptic_{arm}.txt"), "w") as f:
            f.write("".join(notes))
    # ---- Egyptian hieroglyphic arm ----
    rows = [json.loads(l) for l in open(TLA, encoding="utf-8")]
    out["tla_sentences"] = len(rows)
    signs, dates = [], []
    jsesh = 0
    for r in rows:
        h = r["hieroglyphs"]
        jsesh += h.count("<g>")
        h = re.sub(r"<g>[^<]*</g>", "", h)
        s = [c for c in h if 0x13000 <= ord(c) <= 0x1342F]
        signs.extend(s)
        dates.extend([r["dateNotBefore"]] * len(s))
    out["egyptian_signs"] = len(signs)
    out["egyptian_distinct_signs"] = len(set(signs))
    out["jsesh_nonunicode_glyphs_dropped"] = jsesh
    out["egyptian_top_signs"] = collections.Counter(signs).most_common(15)
    # Gardiner shelf order is not recoverable from Unicode codepoints
    # alone sign-by-sign without the full Gardiner table; the Unicode
    # block itself is ordered by Gardiner category (A..Aa), so
    # codepoint rank among attested signs is the DERIVED shelf proxy,
    # printed as such. Reasoning in ABC-ANALYSIS.
    shelf = {s: i for i, s in enumerate(sorted(set(signs)))}
    notes = [SEATS[shelf[s] % 7] for s in signs]
    # Reference: the corpus's own sign frequency through same arm;
    # units split by date stratum for the distribution court.
    ref = collections.Counter(notes)
    counts = collections.Counter(notes)
    strata = {}
    for label, lo, hi in (("old_-2600_-2000", -2600, -2000),
                          ("middle_-2000_-1350", -2000, -1350)):
        sub = [notes[i] for i, d in enumerate(dates)
               if d.lstrip("-").isdigit() and lo <= int(d) < hi]
        if sub:
            strata[label] = {"notes": len(sub),
                             "tvd_vs_corpus": round(
                                 tvd(collections.Counter(sub), ref), 4)}
    d = tvd(counts, ref)
    out["egyptian_order_gardiner_shelf"] = {
        "notes": len(notes), "seat_counts": dict(sorted(counts.items())),
        "tvd_vs_own_frequency": round(d, 4), "strata": strata,
        "distribution": "EGYPTIAN SIGN FREQUENCY (own-corpus reference)",
        "key": key_test(notes, ref), "phrase": phrase_test(notes),
        "verdict": "UNBUILT"}
    with open(os.path.join(HERE, "stream_egyptian_order.txt"), "w") as f:
        f.write("".join(notes))
    # Uniliteral witness arm (CONSTRUCTED).
    uni = [s for s in signs if s in UNI_INDEX]
    unotes = [SEATS[UNI_INDEX[s] % 7] for s in uni]
    uref = collections.Counter(unotes)
    out["egyptian_uniliteral_witness"] = {
        "notes": len(unotes),
        "share_of_sign_stream": round(len(unotes) / len(signs), 4),
        "seat_counts": dict(sorted(collections.Counter(unotes).items())),
        "key": key_test(unotes, uref), "phrase": phrase_test(unotes),
        "verdict": "UNBUILT"}
    with open(os.path.join(HERE, "stream_egyptian_uniliteral.txt"), "w") as f:
        f.write("".join(unotes))
    out["egyptian_value"] = {
        "verdict": "NOT-SEATED",
        "reason": "No attested Egyptian letter-value bank: numerals are "
                  "separate signs, not values of letters/signs."}
    # Vowel-course census: Coptic vowel letters share.
    vowels = set("ⲁⲉⲏⲓⲟⲱⲩ")
    out["coptic_vowel_letter_share"] = round(
        sum(1 for c in letters if c in vowels) / len(letters), 4)
    out["egyptian_vowel_sign_share"] = 0.0  # no vowel signs in inventory
    with open(os.path.join(HERE, "abc_results.json"), "w") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    print(json.dumps(out, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
