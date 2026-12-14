#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — house gematria doctrine, 2026-10-07.
# HAUSA_IGBO_ABC_BATTERY.PY — Africa Source 6 native-tongue ABC:
# Hausa Boko ORDER-28 and Igbo Onwu ORDER-36, VALUE Agrippa-derived,
# Latin filter of record. MECHANISM: digraphs tokenised as single
# chairs (reasoning in CLAIMS-FROZEN); TVD vs pooled-other-units
# frequency court (floor 0.10); key = modal stable >=2/3 segments,
# share>=20%, modal+fifth >=50% positive excess; phrase = repeated
# word-cores >=3 words, shuffle controls seed 777 x10; BUILT needs
# NOT-frequency + key + musical phrase in one unit. Streams written
# RAW == RECONSTRUCTED. DOCTRINE: tier CONSTRUCTED as method.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.) — Scientific Illuminism
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================
import collections, hashlib, json, os, random, re, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
CORPUS = os.path.join(HERE, "data", "corpus")
STREAMS = os.path.join(HERE, "data", "streams")
os.makedirs(STREAMS, exist_ok=True)

# ORDER chairs, reasoning frozen in CLAIMS-FROZEN.md
HAUSA = "a b ɓ c d ɗ e f g h i j k ƙ l m n o r s sh t ts u w y ƴ z".split()
IGBO = ("a b ch d e f g gb gh gw h i ị j k kp kw l m n nw ny "
        "o ọ p r s sh t u ụ v w y z").split()
AGRIPPA = dict(zip("abcdefghijklmnopqrstuvwxyz",
                   [1,2,3,4,5,6,7,8,9,10,20,30,40,50,60,70,80,90,
                    100,200,300,400,500,600,700,800,900]))
BASE = {"ɓ":"b","ɗ":"d","ƙ":"k","ƴ":"y","ị":"i","ọ":"o","ụ":"u","ṅ":"n"}

def fold(text):
    # MECHANISM: case folded; tone marks stripped (dress, not chairs);
    # dotted/hooked letters kept entire (they ARE chairs).
    text = unicodedata.normalize("NFC", text.lower())
    out = []
    for ch in unicodedata.normalize("NFD", text):
        if unicodedata.category(ch) == "Mn" and ch != "\u0323":
            continue  # tone/diacritic dress
        out.append(ch)
    return unicodedata.normalize("NFC", "".join(out))

def tokens(text, chairs):
    # digraph chairs first (longest match), then single letters
    dig = sorted([c for c in chairs if len(c) == 2], key=len, reverse=True)
    single = set(c for c in chairs if len(c) == 1)
    words, cur = [], []
    i, t = 0, fold(text)
    t = t.replace("'y", "ƴ").replace("ʼy", "ƴ")
    while i < len(t):
        two = t[i:i+2]
        if two in dig:
            cur.append(two); i += 2
        elif t[i] in single or t[i] == "ṅ":
            cur.append("n" if t[i] == "ṅ" else t[i]); i += 1
        else:
            if cur: words.append(cur); cur = []
            i += 1
    if cur: words.append(cur)
    return words

def seat_order(tok, chairs):
    return chairs.index(tok) % 7

def seat_value(tok):
    v = sum(AGRIPPA.get(BASE.get(c, c), 0) for c in tok)
    return (v - 1) % 7 if v else None

def seat_filter(tok):
    return ord(tok) - 97 if len(tok) == 1 and "a" <= tok <= "g" else None

READINGS = {"order": None, "value": None, "latin_filter": None}

def stream(words, chairs, reading):
    notes, word_notes = [], []
    for w in words:
        wn = []
        for tok in w:
            s = (seat_order(tok, chairs) if reading == "order"
                 else seat_value(tok) if reading == "value"
                 else seat_filter(tok))
            if s is not None:
                wn.append(s); notes.append(s)
        word_notes.append(wn)
    return notes, word_notes

def tvd(a, b):
    return 0.5 * sum(abs(a[i] - b[i]) for i in range(7))

def dist(notes):
    c = collections.Counter(notes); n = max(len(notes), 1)
    return [c.get(i, 0) / n for i in range(7)]

def key_test(notes, ref):
    if len(notes) < 70: return False, None, 0.0
    d = dist(notes); modal = max(range(7), key=lambda i: d[i])
    segs = [notes[i::3] for i in range(3)]
    stable = sum(1 for s in segs
                 if s and collections.Counter(s).most_common(1)[0][0] == modal)
    excess = [max(d[i] - ref[i], 0) for i in range(7)]
    fifth = (modal + 4) % 7
    share_excess = ((excess[modal] + excess[fifth]) / sum(excess)
                    if sum(excess) > 0 else 0)
    return (stable >= 2 and d[modal] >= 0.20 and share_excess >= 0.50,
            modal, d[modal])

def phrase_survivors(word_notes, words):
    # repeated word-core sequences >=3 words; controls shuffle words
    def repeats(wn):
        seen = collections.Counter()
        for n in (3, 4, 5):
            for i in range(len(wn) - n + 1):
                key = tuple(tuple(x) for x in wn[i:i+n])
                if all(key): seen[key] += 1
        return {k: v for k, v in seen.items() if v >= 2}
    real = repeats(word_notes)
    rng = random.Random(777); ctrl_max = 0
    for _ in range(10):
        sh = word_notes[:]; rng.shuffle(sh)
        ctrl_max = max(ctrl_max, len(repeats(sh)))
    # musical: survivor whose word-core is not one repeated word entire
    musical = [k for k in real if len(set(k)) > 1]
    return len(real), len(musical), ctrl_max

def run(tongue, chairs, files):
    units = []
    for fn in files:
        text = open(os.path.join(CORPUS, fn), encoding="utf-8").read()
        units.append((fn, tokens(text, chairs)))
    results = {}
    for reading in READINGS:
        streams = {fn: stream(w, chairs, reading) for fn, w in units}
        pooled = {fn: [n for f2, (ns, _) in streams.items() if f2 != fn
                       for n in ns] for fn, _ in units}
        rows, total, max_tvd, keys, notfreq, musical_units, surv = [], 0, 0, 0, 0, 0, 0
        for fn, w in units:
            notes, wn = streams[fn]
            ref = dist(pooled[fn]); d = dist(notes); t = tvd(d, ref)
            is_key, modal, share = key_test(notes, ref)
            s, mus, ctrl = phrase_survivors(wn, w)
            built = t > 0.10 and is_key and mus > 0 and s > ctrl
            total += len(notes); max_tvd = max(max_tvd, t)
            keys += is_key; notfreq += t > 0.10
            musical_units += mus > 0; surv += s
            rows.append(dict(unit=fn, notes=len(notes), tvd=round(t, 4),
                             key=bool(is_key), modal=modal,
                             modal_share=round(share, 4), survivors=s,
                             musical=mus, control_max=ctrl, built=bool(built)))
            with open(os.path.join(STREAMS,
                      f"{tongue}-{reading}-{fn}.notes"), "w") as fh:
                fh.write("".join("ABCDEFG"[n] for n in notes))
        results[reading] = dict(notes=total, max_tvd=round(max_tvd, 4),
            keys=keys, not_frequency=notfreq, musical_units=musical_units,
            survivors=surv, built_units=sum(r["built"] for r in rows),
            verdict="BUILT" if any(r["built"] for r in rows) else "UNBUILT",
            units=rows)
    return results

def census(tongue, chairs, files):
    c = collections.Counter(); words_n = 0
    for fn in files:
        w = tokens(open(os.path.join(CORPUS, fn), encoding="utf-8").read(), chairs)
        words_n += len(w)
        for word in w: c.update(word)
    return dict(words=words_n, letters=sum(c.values()),
                chairs={k: c.get(k, 0) for k in chairs})

if __name__ == "__main__":
    ha_files = sorted(f for f in os.listdir(CORPUS) if f.startswith("hawiki-"))
    ig_files = sorted(f for f in os.listdir(CORPUS) if f.startswith("igwiki-"))
    out = {}
    for tongue, chairs, files in (("hausa", HAUSA, ha_files),
                                  ("igbo", IGBO, ig_files)):
        out[tongue] = dict(census=census(tongue, chairs, files),
                           readings=run(tongue, chairs, files))
        print(tongue, out[tongue]["census"]["words"], "words",
              out[tongue]["census"]["letters"], "letters")
        for r, v in out[tongue]["readings"].items():
            print(" ", r, v["notes"], "notes maxTVD", v["max_tvd"],
                  "keys", v["keys"], "NOTfreq", v["not_frequency"],
                  "musical", v["musical_units"], "surv", v["survivors"],
                  v["verdict"])
    hashes = {f: hashlib.sha256(open(os.path.join(CORPUS, f), "rb").read()).hexdigest()
              for f in sorted(os.listdir(CORPUS))}
    out["corpus_sha256"] = hashes
    json.dump(out, open(os.path.join(HERE, "abc_results.json"), "w"),
              ensure_ascii=False, indent=1)
    print("streams:", len(os.listdir(STREAMS)))

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
