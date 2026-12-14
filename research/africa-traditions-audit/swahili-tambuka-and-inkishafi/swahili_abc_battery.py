#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Maybe thats the problem ABC their OWN Tongue?
# Perhaps the Notations hit differently?" -- founder, 2026-12-08.
# SWAHILI_ABC_BATTERY.PY -- Africa Source 7 native-tongue ABC:
# ORDER-24 (CH one letter) and VALUE (Agrippa-on-Swahili,
# DERIVED, w unseated) over the Stigand 1915 Inkishafi
# recensions, Latin-filter a-g of record and ordinal-24 witness
# beside them, arms never merged. MECHANISM identical in form
# to the house precedent: distribution TVD floor 0.10 against
# pooled sibling units, key (modal stable >=2/3 segments,
# share >=20%, modal+fifth >=50% of positive excess), phrase
# survivors (repeated 12-note cores, shuffle controls seed 777)
# accounted by word-core; BUILT requires all three legs in one
# unit. Streams published: RAW == RECONSTRUCTED.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 22 deg 41' Sagittarius, Luna in 23 deg 51' Aquarius,
# dies Lunae, Moon 10 / Day 18, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism -- Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
# =====================================================================
import collections, json, os, random, re

HERE = os.path.dirname(os.path.abspath(__file__))
CORPUS = os.path.join(HERE, "data", "corpus")
STREAMS = os.path.join(HERE, "data", "streams")
os.makedirs(STREAMS, exist_ok=True)
SEATS = "ABCDEFG"

# DOCTRINE: the 24-letter order is the tongue's own recitation
# (C only inside CH; Q, X foreign chairs). Reasoning per seat
# stands in TABVLA.md; here the map entire, nothing hidden.
ORDER24 = ["a", "b", "ch", "d", "e", "f", "g", "h", "i", "j",
           "k", "l", "m", "n", "o", "p", "r", "s", "t", "u",
           "v", "w", "y", "z"]
AGRIPPA = dict(a=1, b=2, c=3, d=4, e=5, f=6, g=7, h=8, i=9, j=9,
               k=10, l=20, m=30, n=40, o=50, p=60, q=70, r=80,
               s=90, t=100, u=200, v=200, x=300, y=400, z=500)
# CH = C+H = 11 (digraph-sum law, ae/ß precedent); W unseated:
# Agrippa has no W and Swahili w is native entire -- the empty
# chair is counted in the note difference, never invented away.
VALUE = {ch: AGRIPPA[ch] for ch in ORDER24 if ch in AGRIPPA}
VALUE["ch"] = AGRIPPA["c"] + AGRIPPA["h"]

def tokens(text):
    """Swahili letters of the 24-order; CH one token, case
    folded, apostrophe a joint, foreign letters counted apart."""
    text = text.lower()
    out, foreign, i = [], collections.Counter(), 0
    while i < len(text):
        if text.startswith("ch", i):
            out.append("ch"); i += 2; continue
        c = text[i]
        if c in ORDER24:
            out.append(c)
        elif c.isalpha():
            foreign[c] += 1
        i += 1
    return out, foreign

def notes(toks, arm):
    if arm == "order":
        return "".join(SEATS[ORDER24.index(t) % 7] for t in toks)
    if arm == "ordinal":  # one map with ORDER by construction
        return "".join(SEATS[ORDER24.index(t) % 7] for t in toks)
    if arm == "value":
        return "".join(SEATS[(VALUE[t] - 1) % 7]
                       for t in toks if t in VALUE)
    if arm == "filter":  # Latin a-g door of record
        return "".join(t.upper() for t in toks
                       if len(t) == 1 and t in "abcdefg")
    raise ValueError(arm)

def dist(s):
    c = collections.Counter(s)
    return [c.get(k, 0) / len(s) if s else 0 for k in SEATS]

def tvd(a, b):
    return 0.5 * sum(abs(x - y) for x, y in zip(a, b))

def key_test(s, ref):
    if len(s) < 30:
        return False, None, 0.0
    d = dist(s)
    modal = max(range(7), key=lambda i: d[i])
    segs = [s[i * len(s) // 3:(i + 1) * len(s) // 3]
            for i in range(3)]
    stable = sum(1 for g in segs
                 if collections.Counter(g).most_common(1)
                 and collections.Counter(g).most_common(1)[0][0]
                 == SEATS[modal])
    excess = [max(0.0, d[i] - ref[i]) for i in range(7)]
    fifth = (modal + 4) % 7
    share = ((excess[modal] + excess[fifth]) / sum(excess)
             if sum(excess) > 0 else 0.0)
    return (stable >= 2 and d[modal] >= 0.20 and share >= 0.50,
            SEATS[modal], round(d[modal], 4))

def survivors(s, words, arm):
    """Repeated 12-note cores; shuffle control seed 777 x10;
    a core surviving above control is accounted by its words."""
    L = 12
    if len(s) < 2 * L:
        return []
    cores = collections.Counter(s[i:i + L]
                                for i in range(len(s) - L + 1))
    rep = {c: n for c, n in cores.items() if n >= 2}
    if not rep:
        return []
    rng = random.Random(777)
    ctrl = 0
    for _ in range(10):
        sh = list(s); rng.shuffle(sh); sh = "".join(sh)
        cc = collections.Counter(sh[i:i + L]
                                 for i in range(len(sh) - L + 1))
        ctrl = max(ctrl, sum(1 for n in cc.values() if n >= 2))
    out = []
    for core, n in sorted(rep.items(), key=lambda kv: -kv[1])[:20]:
        idx = [m.start() for m in re.finditer(
            "(?=" + re.escape(core) + ")", s)][:4]
        out.append({"core": core, "count": n, "at": idx,
                    "above_control": len(rep) > ctrl})
    return out

def units():
    """Units: southern recension in stanza blocks of ten,
    northern likewise, Tambuka opening stanza descriptive.
    Reasoning: stanza is the poem's own joint; blocks keep
    the Frequency Court pooled within one recension."""
    out = []
    for fname, tag in (("inkishafi-south-mombasa.txt", "south"),
                       ("inkishafi-north-lamu.txt", "north")):
        text = open(os.path.join(CORPUS, fname),
                    encoding="utf-8").read()
        # split at stanza numbers, keep blocks of ~10 stanzas
        parts = re.split(r"(?m)^(?=\[?\d+\]\.?\s|^\d+\.\s)", text)
        parts = [p for p in parts if p.strip()]
        block = []
        for i, p in enumerate(parts):
            block.append(p)
            if len(block) == 10 or i == len(parts) - 1:
                out.append((f"{tag}-{len(out)}", tag,
                            "\n".join(block)))
                block = []
    tamb = open(os.path.join(
        CORPUS, "tambuka-opening-stanza-exhibit.txt"),
        encoding="utf-8").read()
    out.append(("tambuka-opening", "tambuka", tamb))
    return out

def main():
    us = units()
    print("units", [(u[0], len(u[2].split())) for u in us])
    results = {}
    for arm in ("filter", "order", "value", "ordinal"):
        rows = []
        streams = {}
        for name, tag, text in us:
            toks, foreign = tokens(text)
            s = notes(toks, arm)
            streams[name] = s
            open(os.path.join(STREAMS, f"{arm}-{name}.txt"),
                 "w").write(s + "\n")
        for name, tag, text in us:
            s = streams[name]
            sib = "".join(streams[n] for n, t, _ in us
                          if t == tag and n != name)
            ref = dist(sib) if sib else dist(s)
            d = dist(s)
            key, modal, share = key_test(s, ref)
            words = re.findall(r"[a-z']+", text.lower())
            surv = survivors(s, words, arm)
            rows.append({
                "unit": name, "notes": len(s),
                "tvd": round(tvd(d, ref), 4),
                "not_frequency": tvd(d, ref) >= 0.10,
                "key": key, "modal": modal, "modal_share": share,
                "survivors": len(surv),
                "survivor_cores": surv[:5],
                "built": bool(tvd(d, ref) >= 0.10 and key
                              and surv)})
        built = [r for r in rows if r["built"]]
        results[arm] = {
            "notes": sum(r["notes"] for r in rows),
            "max_tvd": max(r["tvd"] for r in rows),
            "keys": sum(r["key"] for r in rows),
            "not_frequency": sum(r["not_frequency"] for r in rows),
            "survivors": sum(r["survivors"] for r in rows),
            "built_units": [r["unit"] for r in built],
            "verdict": "BUILT" if built else "UNBUILT",
            "rows": rows}
        print(arm, results[arm]["notes"], "maxTVD",
              results[arm]["max_tvd"], "keys",
              results[arm]["keys"], "notfreq",
              results[arm]["not_frequency"], "surv",
              results[arm]["survivors"], results[arm]["verdict"])
    # letter census entire, the w-chair counted in the open
    allt = ""
    for _, _, text in us:
        allt += text
    toks, foreign = tokens(allt)
    census = collections.Counter(toks)
    results["census"] = dict(census)
    results["foreign"] = dict(foreign)
    results["vowels"] = {v: census.get(v, 0) for v in "aeiou"}
    print("census", dict(census), "foreign", dict(foreign))
    json.dump(results, open(os.path.join(
        HERE, "abc_results.json"), "w"), indent=1)
    print("streams", len(os.listdir(STREAMS)))

if __name__ == "__main__":
    main()
# 93 -- Live, Love, and let Love, Live.
