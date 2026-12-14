#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Maybe thats the problem ABC their OWN Tongue?
# Perhaps the Notations hit differently?" -- founder, 2026-12-08.
# ABC_BATTERY.PY -- Oceania Source 3/8 native-tongue ABC, both
# tongues, both arms, never merged. MECHANISM identical in form
# to the house precedent (Africa Source 7): distribution TVD
# floor 0.10 against pooled sibling units of the same tongue,
# key (modal stable >=2/3 segments, share >=20%, modal+fifth
# >=50% of positive excess), phrase survivors (repeated 12-note
# cores, shuffle controls seed 777); BUILT requires all three
# legs in one unit, and a BUILT catch fires the Deep Dive
# unasked. Samoan units: the 1887 Tusi Paia native-token stream
# in 8 sequential blocks. Tongan units: Gifford 1924 Tongan
# paragraphs in 6 sequential blocks. Arms per tongue: ORDER
# (the tongue's own recitation), VALUE (Agrippa-on-the-tongue,
# DERIVED; the break/fakau'a unseated in the Latin bank and
# counted in the note difference), Latin-filter a-g of record,
# ordinal witness (= ORDER by construction, printed).
# DOCTRINE: Samoan ORDER is Pratt's vowels-first 14 + break;
# Tongan ORDER is the Churchward 17 with ng one letter and
# fakau'a last. Reasoning per seat stands in TABVLA.md.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism -- Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
# =====================================================================
import collections, json, os, random, re
from courts import samoan_stream, tongan_stream

HERE = os.path.dirname(os.path.abspath(__file__))
STREAMS = os.path.join(HERE, "data", "streams")
os.makedirs(STREAMS, exist_ok=True)
SEATS = "ABCDEFG"
AGRIPPA = dict(a=1, b=2, c=3, d=4, e=5, f=6, g=7, h=8, i=9, j=9,
               k=10, l=20, m=30, n=40, o=50, p=60, q=70, r=80,
               s=90, t=100, u=200, v=200, x=300, y=400, z=500)

SAM_ORDER = list("aeioufglmnpstv") + ["'"]          # 15 seats
TON_ORDER = ["a", "e", "f", "h", "i", "k", "l", "m", "n", "ng",
             "o", "p", "s", "t", "u", "v", "'"]     # 17 seats

def sam_tokens(words):
    return [c for w in words for c in w if c in SAM_ORDER]

def ton_tokens(words):
    out = []
    for w in words:
        i = 0
        while i < len(w):
            if w.startswith("ng", i):
                out.append("ng"); i += 2
            elif w[i] in TON_ORDER:
                out.append(w[i]); i += 1
            else:
                i += 1  # lone g and OCR strays: dropped, counted in courts
    return out

def notes(toks, order, arm):
    if arm in ("order", "ordinal"):
        return "".join(SEATS[order.index(t) % 7] for t in toks)
    if arm == "value":
        vals = []
        for t in toks:
            if t == "ng":
                vals.append(AGRIPPA["n"] + AGRIPPA["g"])  # digraph-sum law
            elif t in AGRIPPA:
                vals.append(AGRIPPA[t])
            # "'" unseated in Agrippa: dropped and counted by difference
        return "".join(SEATS[(v - 1) % 7] for v in vals)
    if arm == "filter":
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
    segs = [s[i * len(s) // 3:(i + 1) * len(s) // 3] for i in range(3)]
    stable = sum(1 for g in segs
                 if collections.Counter(g).most_common(1)
                 and collections.Counter(g).most_common(1)[0][0] == SEATS[modal])
    excess = [max(0.0, d[i] - ref[i]) for i in range(7)]
    fifth = (modal + 4) % 7
    share = ((excess[modal] + excess[fifth]) / sum(excess)
             if sum(excess) > 0 else 0.0)
    return (stable >= 2 and d[modal] >= 0.20 and share >= 0.50,
            SEATS[modal], round(d[modal], 4))

def survivors(s):
    L = 12
    if len(s) < 2 * L:
        return []
    cores = collections.Counter(s[i:i + L] for i in range(len(s) - L + 1))
    rep = {c: n for c, n in cores.items() if n >= 2}
    if not rep:
        return []
    rng = random.Random(777)
    ctrl = 0
    for _ in range(10):
        sh = list(s); rng.shuffle(sh); sh = "".join(sh)
        cc = collections.Counter(sh[i:i + L] for i in range(len(sh) - L + 1))
        ctrl = max(ctrl, sum(1 for n in cc.values() if n >= 2))
    return [{"core": c, "count": n, "above_control": len(rep) > ctrl}
            for c, n in sorted(rep.items(), key=lambda kv: -kv[1])[:20]]

def blocks(toks, nblocks, tag):
    per = len(toks) // nblocks
    return [(f"{tag}-{i+1}", toks[i * per:(i + 1) * per if i < nblocks - 1 else None])
            for i in range(nblocks)]

def run(tongue, toks, order, nblocks):
    us = blocks(toks, nblocks, tongue)
    results = {}
    for arm in ("filter", "order", "value", "ordinal"):
        streams = {}
        for name, utoks in us:
            s = notes(utoks, order, arm)
            streams[name] = s
            open(os.path.join(STREAMS, f"{tongue}-{arm}-{name}.txt"), "w").write(s + "\n")
        rows = []
        for name, utoks in us:
            s = streams[name]
            sib = "".join(streams[n] for n, _ in us if n != name)
            ref = dist(sib) if sib else dist(s)
            d = dist(s)
            key, modal, share = key_test(s, ref)
            surv = survivors(s)
            rows.append({"unit": name, "notes": len(s),
                         "tvd": round(tvd(d, ref), 4),
                         "not_frequency": tvd(d, ref) >= 0.10,
                         "key": key, "modal": modal, "modal_share": share,
                         "survivors": len(surv), "survivor_cores": surv[:5],
                         "built": bool(tvd(d, ref) >= 0.10 and key and surv)})
        built = [r for r in rows if r["built"]]
        results[arm] = {"notes": sum(r["notes"] for r in rows),
                        "max_tvd": max(r["tvd"] for r in rows),
                        "keys": sum(r["key"] for r in rows),
                        "not_frequency": sum(r["not_frequency"] for r in rows),
                        "survivors": sum(r["survivors"] for r in rows),
                        "built_units": [r["unit"] for r in built],
                        "verdict": "BUILT" if built else "UNBUILT",
                        "rows": rows}
        print(tongue, arm, results[arm]["notes"], "maxTVD",
              results[arm]["max_tvd"], "keys", results[arm]["keys"],
              "notfreq", results[arm]["not_frequency"], "surv",
              results[arm]["survivors"], results[arm]["verdict"])
    return results

def main():
    _, sam_keep, _ = samoan_stream()
    _, _, _, ton_keep = tongan_stream()
    sam_toks = sam_tokens(sam_keep)
    ton_toks = ton_tokens(ton_keep)
    print("samoan letter-tokens", len(sam_toks),
          "tongan letter-tokens", len(ton_toks))
    results = {"samoan": run("samoan", sam_toks, SAM_ORDER, 8),
               "tongan": run("tongan", ton_toks, TON_ORDER, 6)}
    json.dump(results, open(os.path.join(HERE, "abc_results.json"), "w"), indent=1)
    print("streams", len(os.listdir(STREAMS)))

if __name__ == "__main__":
    main()
# 93 -- Live, Love, and let Love, Live.
